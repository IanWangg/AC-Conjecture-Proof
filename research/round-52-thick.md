# Round 52 — track `thick`: doubly minimal orbits at m = 29, 30 with an automated certification chain, a forced-loop lemma (Lemma T) extending Corollary US′, and the S³ members of the D_OK orbits

**No disproof is claimed.** Nothing in this report removes a candidate, not even as a stable counterexample.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**. Reproduction: §7 and `experiments/round52_thick_runs.sh`.
Notation as in Rounds 47–51: lower case = generator, upper case = inverse; *m* = Whitehead-minimal total length of an
Aut(F₃)-orbit; reading R = β-curves read in the α-discs (|r_j| = |β_j ∩ α|), dual reading R^∨ = α-curves read in the
β-discs; S′ = Σ cut along β (holes J_j^±); DM = doubly minimal (R and R^∨ Whitehead-minimal, no wave); D_FAIL orbit =
every diagram of every minimal representative is DM (the only possible counterexample to D3, Round 50 Theorem F);
CAND / PRE_D_OK = `--dmfilter` verdicts (every / not every level-set member is a DM reading).

## 0. Results at a glance

| # | result | label |
|---|---|---|
| 1 | **m = 29, complete:** 1,261 skeleta, 264,732,821 traces, 38,062,364 three-curve arc systems, 1,435,577 with det ±1; **4,853 DM diagrams (= 4,853 DM readings) in 2,792 orbits**; filter 1,415 CAND + 1,377 PRE_D_OK; `--dtest`: **all 1,415 CAND orbits are D_FAIL** | computed; second check `round51_thick_dmcheck.py` re-traces all 4,853 witnesses: 4,853 DM |
| 2 | **m = 30, complete:** 1,261 skeleta, 378,055,428 traces, 54,383,248 three-curve arc systems, 1,171,603 with det ±1; **4,281 DM diagrams in 2,437 orbits**; filter 1,478 CAND + 959 PRE_D_OK; **all 1,478 CAND orbits are D_FAIL** | computed; second check `round51_thick_dmcheck.py`: 4,281 DM |
| 3 | **Certification:** 2,880 of the 2,893 D_FAIL orbits (m = 29: 1,411 of 1,415; m = 30: 1,469 of 1,478) have certified non-trivial groups (PSL(2,p) images up to p = 569, low-index actions, M3 transport); **13 remain open** (no image found; no sign of a trivial group: Tietze stuck, Todd–Coxeter > 3·10⁵ cosets) | computed; every certificate accepted by `round48_thick_permcheck.py` |
| 4 | **D3 holds at every non-separable genus-3 S³ orbit with m ≤ 30 except possibly at the 13 listed D_FAIL orbits** (§2.6); if those 13 groups are non-trivial, D3 and M3 hold for every genus-3 S³ orbit with m ≤ 30 | proved modulo Rounds 47–51 + computed (rows 1–3) |
| 5 | **Lemma T (forced loop):** if a generator g occurs in a relator r_j with both exponents and at most once outside r_j, every diagram with that (cyclically reduced) reading has a β-wave. **Corollary US″:** in a D_FAIL orbit with det ±1 every minimal representative has (1) relators of length ≥ 2 and generators occurring ≥ 3 times (Round 51), (2) no generator with both exponents in one relator and ≤ 1 occurrence elsewhere, (3) every generator occurring exactly 3 times occurs once in each relator, or twice with the same exponent in one relator and once in another | proved; combinatorial core **Lean** `Round52.ThickLoop.forced_loop`, `three_dvd_of_column` |
| 6 | Data for US″: **0** of the 21 (m ≤ 16) + 895 (Round 50 list, m = 25, 26) + 1,645 (m = 27, 28) + 1,415 (m = 29) + 1,478 (m = 30) D_FAIL orbits has a level-set member with a forced loop, a one-letter relator or a twice-occurring generator; the forced loop occurs in 922 of the 1,188 D_OK orbits with m ≤ 16 (in 47 of them without a U/S member); diagram level: all 1,500 diagrams with a forced-loop reading in 400 such orbits have waves | computed (own Whitehead level sets; U/S re-checked by Round 51's `round51_thick_lemmas.py`; waves by `--dtest --list`) |
| 7 | **S³ members of the 1,551 PRE_D_OK orbits at m = 27, 28 (Q3):** 1,051 have PSL(2,p) images with p ≤ 13 (not S³); of the other 500, **17 are S³** (all at m = 27; Tietze elimination, second check GAP Todd–Coxeter: index 1); 369 more have PSL(2,p) images with 11 ≤ p ≤ 31; **114 (m = 27: 49, m = 28: 65) are undecided** (no PSL(2,p) image p ≤ 31, Tietze stuck, Todd–Coxeter > 2·10⁵ cosets) | computed |
| 8 | **Their knots:** in the listed DM diagram of each of the 17 S³ orbits one knot K_k is non-trivial (two in one orbit): torus knots T(3,16), T(5,7) (twice, once with a trefoil), T(5,8), T(5,16), T(11,12) (= R₁₂ of Round 51), and in **11 orbits a knot that is not a torus knot**, one of them **not fibred** (Δ = 2 − 3t + t² + t³ + t⁴ − 3t⁵ + 2t⁶); Alexander-polynomial matches with P(−2,3,11) (three orbits), T(4,9; 2,−1), T(4,11; 2,1) | Δ computed (Fox calculus); "not torus" / "not fibred" proved from Δ; matches heuristic |
| 9 | **An S³ orbit with a DM diagram that escapes Lemmas U, S and T:** S₁₇ = (xY, xY⁵Z, x⁴yXzx⁴zx⁴zy), m = 27, level set of 36 members, none with a one-letter relator, a twice-occurring generator or a forced loop (every generator occurs ≥ 4 times in every member); D3 holds there only because 31 of its 32 diagrams have waves (one is DM). The DM diagram carries a knot with Δ = Φ₆ · (irreducible, degree 42) | computed (`--dtest`; U/S re-checked by `round51_thick_lemmas.py`; triviality by Tietze + GAP) |
| 10 | Tools: resumable `--dmenum` segments + `--dmmerge`; `round52_thick_certify.py` (automated chain with two new passes: Nielsen substitution and SL(2,ℂ) character variety → candidate primes); plus a torus-relation PSL(2,q) search (q ≤ 1,200 in seconds); together they re-derive all of Round 51's hand certificates except t21 (GAP) automatically: t15, t16, t18 (substitution), t1, t12, t13, t14 (torus search: PSL(2,419), PSL(2,433)) | computed; `permcheck` |

## 1. Answers to the decisive questions

1. **m = 29, 30 (Q1).** Both lengths were enumerated completely (one segment each, 959 s and 2,029 s): m = 29 has
   1,415 D_FAIL orbits, m = 30 has 1,478; every CAND orbit is D_FAIL again. The automated chain plus a new
   torus-relation search certified 2,880 of the 2,893 (m = 29: 1,411, m = 30: 1,469); **13 orbits remain
   uncertified** (m = 29: 4, m = 30: 9): six "tight" ones (no generator occurs once) and seven others. None
   shows any sign of a trivial group (Tietze elimination stuck, Todd–Coxeter beyond 3·10⁵ cosets, GAP quotient search
   negative only within 50 s each). So no counterexample was found, but D3 at m = 29, 30 is proved only outside these
   13 orbits. The chain is automatic: Round 51's hand certificates (triangle groups, braid with a fifth root, GAP
   on tight orbits) are re-derived by the substitution pass and the torus-relation search, except t21 (GAP, as in
   Round 51); the character-variety pass finds the right primes but its single-prime `pslq` is too slow at q ≈ 400.
2. **A stronger criterion (Q2).** Lemma T (§3) adds a third local obstruction to Corollary US′: a generator with both
   exponents in one relator and at most one occurrence elsewhere forces a β-wave in *every* diagram of that reading
   (this is exactly the case in which no cyclic order of the points of α_g avoids a loop; checked on all 1,709 label
   multisets with ≤ 7 points). Consequently a generator occurring exactly three times in a D_FAIL orbit has one of only
   two shapes (Corollary T3). The data agree: no D_FAIL orbit at any m has a level-set member with a forced loop, while
   922 of the 1,188 D_OK orbits with m ≤ 16 do. The criterion is **not complete**: 128 D_OK orbits with m ≤ 16 have no
   U/S/T member, and at m = 27 the S³ orbit S₁₇ (row 9, §4.3) has a DM diagram and no U/S/T member — its D3 is decided
   only by the enumeration (31 of its 32 diagrams have waves that the occurrence pattern does not force). A two-slide
   Lemma S for generators occurring three times cannot exist as a reading-only statement in the remaining shapes
   (1+1+1, or a same-exponent pair + 1): both shapes occur in D_FAIL orbits (5 + 14 orbits at m = 29, 8 + 27 at
   m = 27, 28). No exponent-matrix criterion was found: the D_FAIL orbits have det ±1 like the S³ orbits.
3. **S³ members of D_OK orbits (Q3).** Among the 1,551 orbits with DM diagrams at m = 27, 28 that the filter declares
   D_OK, 17 are S³ (all at m = 27; one is R₁₂). Their DM diagrams carry torus knots *and* non-torus knots: the Alexander
   polynomial of P(−2,3,11) in three orbits, matches with the twisted torus knots T(4,9; 2,−1) and T(4,11; 2,1), five
   knots matching no reference family (one non-fibred), and S₁₇'s knot of degree 44. So non-torus knots do have DM
   S³ diagrams (diagram level: **yes**), and one S³ orbit (S₁₇) has DM diagrams and escapes Lemmas U, S and T; D3 still
   holds at all 17 (16 by Corollary US, S₁₇ by waves in other members' diagrams), consistent with D3∞.

## 2. Doubly minimal orbits at m = 29, 30 (Q1)

### 2.1 Engine changes (`experiments/round52_thick_dm.cpp`)

Round 51's engine (`round51_thick_dm.cpp`, method in Round 51 §2.1) with two additions; `--enum`, `--dmfilter` and
`--dtest` are unchanged.

* `--dmenum LMIN LMAX OUT [--from S] [--timelimit SEC]`: the outer loop runs over the 1,261 two-connected skeleta in
  a fixed order; `--from S` starts at skeleton S, `--timelimit` stops after the skeleton during which the limit
  passes. The summary `OUT.dmsum.txt` ends with `NEXT S` (resume point) or `COMPLETE from S to N`. Progress lines go
  to stderr every 50 skeleta (the DM list is flushed with them).
* `--dmmerge OUT IN1.dm.tsv IN2.dm.tsv …`: merges segment outputs (deduplicated by the full key of the diagram and
  of its dual) and recomputes the orbits. *Check (computed):* m ≤ 16 split into segments 0–757 and 757–1261 (forced
  by `--timelimit 1`) and merged gives the same 123 DM diagrams in 49 orbits as one run, as in Round 51.

### 2.2 m = 29 (computed)

`dm52 --dmenum 29 29 L29s1 --timelimit 5000` (one segment, 959 s): 1,261 skeleta, 264,732,821 traces; 38,062,364
three-curve arc systems, 1,435,577 with exponent determinant ±1; dual classes: loop 1,195,218, cut vertex 52,843,
disconnected 0, reducing cut 173,564, **DM 13,952 traces = 4,853 distinct DM diagrams** (= 4,853 DM readings),
HOT-wave test on every DM diagram: 0 waves; **2,792 orbits**. `--dmfilter` (7 s): **1,415 CAND, 1,377 PRE_D_OK**, 0
level-set overflows. `--dtest --list` on the 1,415 CAND orbits (≈ 5 min): **1,415 D_FAIL**, 0 D_OK. Second check:
`round51_thick_dmcheck.py --cols 3,4` re-traces every stored witness: 4,853 DM. As at m = 27, 28, every CAND orbit is
D_FAIL.

### 2.3 m = 30 (computed)

`dm52 --dmenum 30 30 L30s1 --timelimit 5000` (one segment, 2,029 s): 1,261 skeleta, 378,055,428 traces; 54,383,248
three-curve arc systems, 1,171,603 with det ±1; dual classes: loop 971,902, cut vertex 36,219, disconnected 0,
reducing cut 150,983, **DM 12,499 traces = 4,281 distinct DM diagrams** (= 4,281 DM readings), HOT-wave test: 0
waves; **2,437 orbits**. Second check: `round51_thick_dmcheck.py --cols 3,4` re-traces all 4,281 witnesses: 4,281 DM.
`--dmfilter` (8 s): **1,478 CAND, 959 PRE_D_OK**, 0 overflows. `--dtest --list` on the 1,478 CAND orbits (≈ 4 min):
**1,478 D_FAIL**, 0 D_OK.

The cost per length grows by a factor ≈ 2.1 (m = 29: 959 s, m = 30: 2,029 s on the shared machine). DM diagrams /
orbits with DM diagrams / D_FAIL orbits by length: m = 27: 3,606 / 1,751 / 829; m = 28: 2,478 / 1,445 / 816 (Round 51);
m = 29: 4,853 / 2,792 / 1,415; m = 30: 4,281 / 2,437 / 1,478 — larger at odd m, and not thinning out.

### 2.4 The certification chain (`experiments/round52_thick_certify.py`)

Input: orbit keys with m; output `cert.json` in the format of `round48_thick_permcheck.py` (permutation images, right
action, one per orbit), `source.tsv` (the pass that certified each orbit), `missing.tsv`, `summary.txt`. Resumable
(reads its own `cert.json`). Passes, in the order used (`--passes 15324867`), each under `nice -n 10` and
`ulimit -v 3000000`, with a per-pass time limit and a global deadline:

1. `round48_thick_pslq 61 11 --trace` (PSL(2,p), p ≤ 61; complete for eliminable rows).
5. **Nielsen substitution (new):** up to two transvections g → g h^k or h^k g (|k| ≤ 5) that make some generator
   occur once (shortest results first, ≤ 3 per orbit), then `pslq 61`; an image ρ′ of φ(R) is pulled back to
   ρ = ρ′ ∘ φ (right action), so the certificate is for the original key and is checked as such.
3. `round49_thick_m3s --steps` into the Round 50 table (m ≤ 26) and the Round 51 D_FAIL list (m = 27, 28), then
   `round49_thick_transport.py` (a ≤ 2-conjugate step into a certified non-trivial orbit transports the certificate).
2. `round48_thick_lowidx 8` (transitive actions on ≤ 8 points).
4. `pslq 211 13 --trace --pmin 62`.
8. **Character variety (new, `experiments/round52_thick_charvar.py`):** reduce to two generators (a generator
   occurring once), write the SL(2,ℂ) character variety of ⟨a, b | s, s′⟩ in trace coordinates (X, Y, Z) =
   (tr a, tr b, tr ab) through the normal form A = [[X, 1], [−1, 0]], B = [[Y − u, 1], [(Y − u)u − 1, u]] (tr B = Y,
   det B = 1, tr AB = Z when u² + (X − Y)u + Z + 2 − XY = 0) and the conditions tr(ρ(s)M) = e·tr M for M ∈ {I, A, B,
   AB} (they span M₂ for an irreducible pair), saturate by κ = X² + Y² + Z² − XYZ − 4, eliminate to Z and factor
   (Singular, `modStd`); primes q for which a factor of a zero-dimensional component has a root mod q are
   *candidates* only — the certificate is then searched by `pslq` at q alone and checked by `permcheck`. One sign
   choice e suffices: sign changes of ρ(a), ρ(b) act on the relator signs through the exponent matrix, which is
   invertible mod 2 (det odd).
6. `m3s` again with the chain's own certificates as an additional table.
7. GAP `GQuotients` onto Round 51's list of simple groups with `ExcludedOrders` off (`round51_thick_gapone.py`),
   one GAP process per orbit with a timeout.

*Validation on Round 51's eight hardest orbits (computed):* the substitution pass certifies t16 (PSL(2,59)) and t15,
t18 (PSL(2,17)) in 2 s each, `permcheck` OK (Round 51 needed a hand reduction to a braid relation with a fifth root
for t16 and GAP for t15, t18). The character-variety pass gives for t13 a zero-dimensional variety of degree 45 with
candidate primes 419, 571, 683, for t12 and t14 the candidates 433, 743 (≈ 2 s each): exactly the primes of Round 51's
hand-derived triangle-group certificates PSL(2,419), PSL(2,433). For t1 `modStd` needs 67 s (degree 45; its primes were not
extracted). For t21 the substitution pass finds no transvection that makes a generator occur once; it needs GAP
(pass 7), as in Round 51. **The torus-relation search (§2.5) re-derives all four triangle-group certificates of Round 51 automatically:**
after one transvection it finds PSL(2,419) for t1 and t13 and PSL(2,433) for t12 and t14 in seconds (`permcheck`: 4 of 4 OK).

### 2.5 Certification of the m = 29, 30 D_FAIL orbits (computed)

`round52_thick_certify.py` on the 2,893 D_FAIL orbits (m = 29: 1,415, m = 30: 1,478), in two invocations (the
second resumed from `cert.json` with the order 6, 4, 8, so that transport through the chain's own certificates ran
before the expensive passes; pass 4 and pass 8 were stopped early because they were slow and unproductive), then a
new **torus-relation search** (`experiments/round52_thick_torusq.py`, `round52_thick_torusq_subst.py`, written when
the residue turned out to consist of torus-knot-like groups), then GAP on the last 17:

| pass | input | certified | time |
|---|---|---|---|
| 1 `pslq 61 11 --trace` | 2,893 | **2,653** (m = 29: 1,308, m = 30: 1,345) | 495 s |
| 5 Nielsen substitution + `pslq 61` | 240 (325 transformed presentations) | **82** | 136 s |
| 3 `m3s` + transport (Round 50 table, Round 51 D_FAIL list) | 158 | **39** | 410 s |
| 2 `lowidx 8` (budget 2·10⁶) | 119 | **55** | 299 s |
| 6 `m3s` + transport (also into this chain's certificates) | 64 | **1** | 229 s |
| 4 `pslq 211 13 --trace --pmin 62` (stopped after 9 rows, ≈ 40 s per row) | 63 | **2** (PSL(2,101)) | 331 s |
| 8 character variety (6 orbits: Singular timed out at 60 s for 4, candidates 419, 461, 659, 769 for 2, `pslq` at q = 419 timed out) | 6 | 0 | ≈ 5 min |
| torus-relation search, identity substitution | 61 | **12** | 3 s |
| torus-relation search after one transvection | 49 | **24** | 2 s |
| torus-relation search after two transvections | 25 | **8** | 8 s |
| 7 GAP `GQuotients` (timeout 50 s per orbit) | 17 | **4** (PSL(2,17), PSL(2,19)) | ≈ 14 min |

**The torus-relation search (new).** After eliminating a generator that occurs once, many residue presentations are
⟨a, b | a^p b^r, s′⟩ (a torus-knot group with one more relator). In an irreducible ρ: ⟨a, b⟩ → SL(2, F_q),
ρ(a)^p = ρ(b)^(−r) commutes with ρ(a) and ρ(b), so it is ±I; hence tr ρ(a), tr ρ(b) lie in the small sets
{X : [[X,1],[−1,0]]^p = ±I}, and for each such pair all Z = tr ρ(ab) ∈ F_q are tested at once (vectorised), in the
normal form of pass 8 (and with b replaced by b⁻¹ when the discriminant is a non-square). This is a q·(#X)(#Y) search
instead of q³, so q ≤ 1,200 costs seconds. When no eliminated form has a torus relator, one or two Nielsen
transvections are applied first (shortest candidates first) and the image is pulled back. It certified 44 of the 61
orbits in 13 s with PSL(2,q), q ∈ {71, 79, 83, 101, 131, 139, 167, 179, 223, 419, 431, 569} — PSL(2,419) (7 orbits) is the prime of Round 51's
t1 and t13.

Totals: **2,880 of 2,893 D_FAIL orbits certified** (m = 29: 1,411 of 1,415; m = 30: 1,469 of 1,478). Images:
PSL(2,5) 939, PSL(2,7) 554, PSL(2,13) 320, PSL(2,11) 293, PSL(2,17) 279, PSL(2,19) 70, PSL(2,29) 60, PSL(2,23) 51,
PSL(2,37) 47, PSL(2,31) 45, PSL(2,41) 40, PSL(2,43) 25, transitive actions of degree 6 / 7 / 8: 24 / 14 / 23, PSL(2,79) 21,
PSL(2,59) 17, PSL(2,61) 11, PSL(2,131) 8, PSL(2,419) 7, and 1–5 each of PSL(2,q) for q = 16, 25, 47, 67, 71, 83, 101, 139,
149, 167, 179, 223, 431, 433, 569 (some transported from earlier rounds' certificates). Every certificate is a
permutation image (right action); `round48_thick_permcheck.py` on `certificates/round52_thick_nontrivial_m29_30.json`:
{"certificates": 2880, "certificates_ok": 2880, "bad": []}.

**Uncertified: 13 orbits** (m = 29: 4, m = 30: 9; listed in `results/round52_thick_certification.txt`).
For each: no PSL(2,p) image with p ≤ 61, no transitive action on ≤ 8 points within the budget, no ≤ 2-conjugate
shortening step into a certified orbit, no torus-relation image with q ≤ 1,200 after ≤ 2 transvections, and GAP
`GQuotients` found nothing within 50 s, and `lowidx 10` (budget 4·10⁶) found no action (1 complete search, 12
budget-limited). Six of them are "tight" (no generator occurs once in any relator, as Round 51's
t15–t21). Triviality checks: Tietze elimination (`round52_thick_trivial.py`) gets stuck for all of them, and GAP
Todd–Coxeter with 3·10⁵ cosets collapses none. They are **open**: each is either non-S³ or an S³ orbit at which D3 fails (heuristic expectation: non-S³, since all
have the shapes of Round 51's hardest orbits, which turned out non-trivial). No disproof is claimed.

### 2.6 Consequence

**Theorem (D3 to m = 30 outside 13 listed orbits; proved modulo Rounds 47–51's Lemmas R, A, B, D, W, U, S,
Theorem F, the Round 46 genus-2 theory and Zieschang's theorem; computed input §2.2–§2.5).** Let O be a
non-separable genus-3 S³ orbit with 29 ≤ m ≤ 30 that is not one of the 13 uncertified D_FAIL orbits of §2.5. Then
some minimal representative of O has a diagram with a wave or a Lemma D curve (D3), and O reaches the basis through
S³ orbits of strictly decreasing m by ≤ 2-conjugate steps (M3) provided the descent does not pass through one of the
4 uncertified m = 29 orbits. **If the 13 orbits have non-trivial groups, D3 and M3 hold for every genus-3 S³
orbit with m ≤ 30.**

*Proof.* As in Round 51 §2.1 (a)–(c): every diagram of every minimal representative is traced (Zieschang); an orbit
without DM diagrams or with a non-DM member (PRE_D_OK) satisfies D3 by Round 50 Theorem F; every CAND orbit is D_FAIL
(§2.2, §2.3), and every certified D_FAIL orbit has a non-trivial group, hence is not S³. M3 from D3 by induction on m
(Round 49), with m ≤ 28 from Round 51. ∎

(No reading-only argument can replace the enumeration here: S₁₇, §4.3, is an S³ orbit whose D3 rests on waves that
its occurrence patterns do not force.)

## 3. A forced-loop lemma (Lemma T) and the shape of a D3 counterexample (Q2)

### 3.1 Lemma T (proved; combinatorial core in Lean `Round52.ThickLoop.forced_loop`)

**Lemma T.** Let D be a genus-g Heegaard diagram whose reading R is cyclically reduced (every relator cyclically
reduced). Suppose that some generator g occurs in some relator r_j with both exponents (both g and g⁻¹ occur in r_j)
and that g occurs **at most once outside r_j**. Then D has a β-wave; in particular D is not doubly minimal, and if R is
a Whitehead-minimal non-separable reading, D3 holds at its orbit.

*Proof.* The points of α_g ∩ β are the occurrences of g^{±1} in R; the point of an occurrence in r_j lies on β_j, and
the letter (g or g⁻¹) is the sign of the crossing, so two points of α_g ∩ β_j with different letters are crossed by
α_g in opposite directions. Go once around α_g and record, for each point in its cyclic order, `some s` (on β_j, with
sign s) or `none` (on another β-curve). Both signs occur on β_j and at most one point is `none`, so (Lean
`forced_loop`, a statement about any periodic labelling with these two properties) some two cyclically consecutive
points p, p′ of α_g ∩ β lie on β_j with opposite signs. The sub-arc a of α_g from p to p′ meets β only at its ends; α_g
crosses β_j at p into one side of β_j and crosses back at p′ from the same side, so a is an α-arc of S′ with both
ends on the same hole (J_j^+ or J_j^-): a loop of the dual Whitehead graph. It is essential in S′: otherwise a ∪ (an
arc of ∂J_j^±) bounds a disc E ⊂ S′ without holes; the α-arcs inside E also have both ends on that boundary arc, and
an innermost one bounds with β_j a bigon whose β-side contains no further α-point, so its two ends are consecutive
points of β_j crossed in opposite directions by one α-curve α_h: r_j would contain h^{ε}h^{−ε} cyclically adjacent,
contradicting cyclic reduction. An essential loop is a β-wave (Round 50 Theorem F, proof: a push-off of a into the
adjacent domain); a wave gives a Lemma D curve (Round 49: Lemma W ⊂ Lemma D), so D is not DM (Round 50 Corollary F′).
If R is minimal and non-separable, D is a diagram of a minimal representative of the orbit, so D3 holds there. ∎

The condition is exactly the forced case: an exact search over all cyclic orders of the labelled points
(`forced_loop` in `experiments/round52_thick_shapes.py`, dynamic programming over colour counts) agrees with the
condition "both signs in r_j and at most one occurrence outside r_j" on all 1,709 label multisets with ≤ 7 points over
three relators (computed, `experiments/round52_thick_forcedcheck.py`, which also compares the DP with an exhaustive
search over all cyclic orders: 0 mismatches; the converse direction is not needed below).

**Corollary T3.** If a generator occurs exactly three times in a cyclically reduced reading R, two of them in one
relator with opposite exponents, every diagram with reading R has a β-wave (any two of three points on a circle are
consecutive). If all three occurrences lie in one relator, either they have mixed signs (Corollary T3 applies) or the
same sign, and then the exponent column of g is (±3, 0, 0) up to order, so 3 divides the exponent determinant (Lean
`three_dvd_of_column`), which is impossible for det ±1.

**Corollary US″ (shape of a D3 counterexample; proved, modulo Rounds 47–51 and Zieschang).** Let O be a non-separable
D_FAIL orbit with exponent determinant ±1. Then every minimal representative R of O satisfies:
1. every relator has length ≥ 2 and every generator occurs ≥ 3 times (Round 51 Corollary US′);
2. for every generator g and relator r_j: if g occurs in r_j with both exponents, then g occurs at least twice
   outside r_j (Lemma T);
3. in particular a generator occurring exactly three times occurs either once in each relator, or twice with the same
   exponent in one relator and once in another (Corollary T3).

*Proof.* Every minimal representative of a geometric orbit is geometric (Zieschang), so R has a diagram; if R violated
(2), that diagram would have a β-wave and would not be DM, contradicting D_FAIL. (1) is Round 51. ∎

### 3.2 Data (computed; `results/round52_thick_shapes.txt`)

`experiments/round52_thick_shapes.py --cap 3000` computes the full Whitehead level set of every orbit (own
implementation, no quotient by signed permutations) and records per member: U (one-letter relator), S (generator
exactly twice, in two relators), L (forced loop), the shapes of generators occurring three times, minimum relator
length / occurrence count. Number of orbits with some member having the feature:

| data set | orbits | U | S | L | U or S or L | T: 2+1 (same-exponent pair) | T: 1+1+1 | min occurrence 3 |
|---|---|---|---|---|---|---|---|---|
| m ≤ 16, D_FAIL (Round 51) | 21 | 0 | 0 | 0 | 0 | 4 | 6 | 10 |
| m ≤ 16, D_OK | 1,188 | 1,013 | 53 | 922 | 1,060 | (not tabulated) | 34 | 331 |
| m = 25, 26, D_FAIL (Round 50 list) | 895 | 0 | 0 | 0 | 0 | 15 | 8 | 23 |
| m = 27, 28, D_FAIL | 1,645 | 0 | 0 | 0 | 0 | 27 | 8 | 35 |
| m = 29, D_FAIL | 1,415 | 0 | 0 | 0 | 0 | 14 | 5 | 19 |
| m = 30, D_FAIL | 1,478 | 0 | 0 | 0 | 0 | 16 | 2 | 18 |
| m = 27, 28, PRE_D_OK | 1,551 | 88 | 81 | 14 | 88 | | | |

(The 945 − 895 = 50 m = 25, 26 D_FAIL orbits found only by the coordinator's complete rerun in Round 51 were not
re-scanned.) The forced loop never occurs in a D_FAIL orbit, as Lemma T requires; the mixed-sign shapes "g.G" (2+1)
and "T:3" occur only in D_OK orbits (m ≤ 16: 65 and 94 orbits).

*Diagram-level check of Lemma T (computed).* `dm52 --dtest --list` on 400 D_OK orbits with m ≤ 16 that have a
forced-loop member lists 2,139 diagrams; `experiments/round52_thick_ltcheck.py` finds a forced loop in the readings
of 1,500 of them, and **all 1,500 have a wave** (the other 639: 612 wave, 20 bond, 7 DM). Round 51's list for the five
S³ orbits with DM diagrams (m ≤ 16): 85 forced-loop readings, all with waves; S₁₇: no forced loop (31 wave, 1 DM).

## 4. S³ members of the D_OK orbits at m = 27, 28 and their knots (Q3)

### 4.1 Which of the 1,551 PRE_D_OK orbits are S³ (computed)

* `pslq 13 7 --trace` (9 s): **1,051** have a PSL(2,p) image with p ≤ 13 (460 PSL(2,5), 268 PSL(2,7), 151 PSL(2,11),
  172 PSL(2,13)): not S³. 500 have none.
* `experiments/round52_thick_trivial.py` (Tietze elimination: repeatedly solve a relator for a generator occurring
  once in it and substitute; one or two Nielsen transvections when stuck): **17 of the 500 reduce to the trivial
  group**, all at m = 27. Second, independent check: GAP Todd–Coxeter coset enumeration over the trivial subgroup
  (`CosetTableFromGensAndRels`, at most 2·10⁶ cosets): index 1 for all 17. By Perelman's theorem (external) these
  are S³ orbits; one of them is R₁₂ = (x, yZ, xY¹²z¹¹) of Round 51.
* The other 483 stop at a two- or three-generator presentation without a generator occurring once (typically
  ⟨y, z | y⁷z⁴, …⟩: a torus-knot relation and one more relator). `pslq 31 11 --trace` (80 s) finds PSL(2,p) images
  for **369** of them (PSL(2,17) 200, PSL(2,19) 71, PSL(2,29) 41, PSL(2,23) 29, PSL(2,11) 18, PSL(2,31) 10); GAP
  Todd–Coxeter with at most 2·10⁵ cosets collapses none of the 483. **114 orbits (m = 27: 49, m = 28: 65) remain
  undecided** (`results/round52_thick_q3.txt`, part 5); they are the only possible further S³ orbits with DM diagrams
  at m = 27, 28 (all D_OK, so they cannot affect D3).

### 4.2 The 17 S³ orbits, their level sets and their knots (computed; identifications heuristic)

For each orbit the first DM reading of `results/round51_thick_dmorb_m27_28.tsv.gz` was given to Round 51's
`round51_thick_knots.py` (Fox calculus: K_k = the knot whose exterior has group ⟨x, y, z | r_i, r_j⟩, {i, j, k} =
{1, 2, 3}); the polynomials were factored over ℚ (Φ_n = n-th cyclotomic polynomial) and matched against torus knots,
the pretzels P(−2,3,2n+1) and twisted torus knots T(p,q; 2,s), p ≤ 6, by `experiments/round52_thick_knotid.py`
(reduced Burau representation; P(−2,3,2n+1) is the (n−2)-twisted (3,5)-torus knot with Δ = (t^{2n+5} − t^{2n+3} +
t^{2n+2} + t³ − t² + 1)/(t + 1), external: arXiv:1803.06470, arXiv:2511.10606; the script reproduces T(2,5), T(3,4),
T(3,5) and Lehmer's polynomial for n = 0…3). Level-set features from `round52_thick_shapes.py`.

| | orbit key (m = 27) | level set | DM diagrams | non-trivial knots of the listed DM diagram (Δ) | match | U S L |
|---|---|---|---|---|---|---|
| s1 | x, xY, xZ⁵xZ⁵yz¹¹ | 2,920 | 7 | Φ₆Φ₁₂Φ₂₄Φ₄₈ | T(3,16) | U S L |
| s2 | x, xY, xzXZ²XZ²XzxZxz³xZxz³yZ | 1,658 | 2 | 1 − 2t + t² + t³ − t⁵ + t⁷ + t⁸ − 2t⁹ + t¹⁰ (irreducible) | ? | U S L |
| s3 | x, xY, xzXZ²XzxZxzXZ²XzxZxzYzxZ | 1,152 | 2 | 1 − t − t² − t³ + t⁴ (irreducible) | ? | U S L |
| s4 | x, xY, xzXZxz³xZXzxZxzXZxZYzxZ | 1,152 | 2 | **2 − 3t + t² + t³ + t⁴ − 3t⁵ + 2t⁶** (not monic: not fibred) | ? | U S L |
| s5 | x, xY, xzxZ²Xz²XZ²xzxZ²Xz²XZ²yz | 1,152 | 2 | Φ₁₂ = 1 − t² + t⁴ (not a torus-knot polynomial) | ? | U S L |
| s6 | x, xY, xzxZxzxZxzxZxzxZ²xzyzxZ² | 1,152 | 4 | Φ₁₀ · (irreducible, degree 10) | P(−2,3,11)? | U S L |
| s7 | x, xY, xzxZxzxZyzxZ²xzyzxZ²xzyZ | 49 | 2 | the same polynomial as s6 | P(−2,3,11)? | U L |
| s8 | x, xY, xzyZxz²xZyZxz²xZyzxZyzyZ | 35 | 1 | the same polynomial as s6 | P(−2,3,11)? | U L |
| s9 | x, xY, xz²XZ⁵Xz²xZ²xz²Yz²xZ² | 1,658 | 2 | 1 − t − t² + t³ − t⁴ − t⁵ + t⁶ (irreducible) | ? | U S L |
| s10 | x, xY, xz²xZ³xz²xZ³xz²xZ³yz² | 1,658 | 2 | Φ₃₅ | T(5,7) | U S L |
| s11 | x, xY, xz²yz²xZ³yz²xZ³xz²yZ³ | 116 | 1 | Φ₃₅ and Φ₆ (two knots) | T(5,7) and T(2,3) | U L |
| s12 | x, xY, xz³xZ⁵xz³xZ⁵yz³ | 2,120 | 4 | Φ₁₀Φ₂₀Φ₄₀ | T(5,8) | U S L |
| s13 | x, xY³Z³xz²xz², xYZ³xz²xZxz² | 196 | 2 | irreducible, degree 22 | T(4,9; 2,−1)? | U L |
| s14 | x, yZ, xY¹²z¹¹ (R₁₂) | 552 | 2 | Φ₂₂Φ₃₃Φ₄₄Φ₆₆Φ₁₃₂ | T(11,12) | U S |
| s15 | x, yZ³, xY⁵z¹⁶ | 462 | 2 | Φ₁₀Φ₂₀Φ₄₀Φ₈₀ | T(5,16) | U S |
| s16 | x, yZ³, xY²zY²z³yz³Y²z³yz³ | 462 | 2 | irreducible, degree 32 | T(4,11; 2,1)? | U S L |
| **s17** | **xY, xY⁵Z, x⁴yXzx⁴zx⁴zy** | **36** | **1** | **Φ₆ · (irreducible, degree 42, coefficients −3…2)** | **?** | **none** |

(Level sets: no quotient by signed permutations; DM diagram counts: Round 51 orbit file; in every row the other
knots of the listed diagram have Δ = 1; exact coefficient lists in `results/round52_thick_q3.txt`.) Proved from the
polynomials: a knot with a non-cyclotomic Δ, or with Δ = Φ₁₂ (the only torus knot of genus 2 is T(2,5), Δ = Φ₁₀),
is not a torus knot; a knot with non-monic Δ is not fibred (external: Stallings/Neuwirth — fibred knots have monic Δ),
hence not a torus knot, not a positive braid closure (no T(p,q; 2,s) with s > 0, no P(−2,3,2n+1) with n ≥ 0). So
**11 of the 17 S³ orbits have a DM diagram with a non-torus knot** (s2–s9, s13, s16, s17). Whether the matched knots
*are* P(−2,3,11), T(4,9; 2,−1), T(4,11; 2,1) is heuristic (polynomial match; the Δ of P(−2,3,11) also equals those of
T(3,4; 2,4) and T(3,5; 2,3)). When the reading has a generator occurring once in r_i (i ≠ k), K_k has tunnel number
≤ 1 (β_i and that α-curve meet once, so the genus-3 splitting of the exterior destabilises; proved): this holds for
every listed non-trivial knot.

### 4.3 S₁₇: an S³ orbit whose D3 is not explained by Lemmas U, S or T (computed)

S₁₇ = (xY, xYYYYYZ, xxxxyXzxxxxzxxxxzy), m = 27. Its group is trivial (Tietze: x = y, z = y⁻⁴, then r₃ = y; GAP
Todd–Coxeter: index 1). Its Whitehead level set has 36 members (`round52_thick_shapes.py`, and independently
`round51_thick_lemmas.py`: U 0, S 0); every member has all relators of length ≥ 2 and every generator occurring ≥ 4
times, and no member has a forced loop. `dm52 --dtest --list` (24 s) finds 32 diagrams of the 20 level-set members up
to signed permutation: **31 have waves, one is DM** — reading (Yx, YYYYYZ, xxxyzxxxxxzxxxxxzyx), dual reading
(z¹⁴x, XzY⁵z, zzYz). So D3 holds at S₁₇, but only through diagrams whose waves the occurrence pattern of their
readings does not force: an algebraic (reading-only) proof of D3 at every S³ orbit must handle S₁₇. In the DM diagram
the knot K₃ of the listed reading (xyxxxx, xzzzzxyzzzzzyzzzzzy, xZ; exterior group one-relator after eliminating y)
has Δ = Φ₆ · f, f irreducible of degree 42; it matches no torus knot, no P(−2,3,2n+1) and no T(p,q; 2,s) with p ≤ 6 in
the searched ranges.

### 4.4 What this says about D3∞

Round 51's diagram-level question ("can all three β-curves be family-shortest in an S³ diagram?") has many positive
answers beyond torus knots already at m = 27. At the orbit level all 17 S³ orbits with DM diagrams are D_OK — 16 by
Corollary US (a member with a one-letter relator), S₁₇ only by the enumeration. The D_FAIL / D_OK distinction is
therefore not a function of occurrence patterns; in every S³ case so far *some* member has a diagram with a wave.

## 5. Lean (`lean/ACResearch/Round52/ThickLoop.lean`)

`import Mathlib.Tactic`; no `sorry`, no `native_decide`; `#print axioms` for every theorem at the end of the file.

* `mod_eq`, `run_const` — helper lemmas on periodic sequences.
* **`forced_loop`** — for a labelling c : ℕ → Option Bool of period n > 0 in which `some true` and `some false` occur
  and at most one residue class is `none`, some i has c i = some s and c (i+1) = some (!s): the combinatorial core of
  Lemma T (the points of α_g in cyclic order; `none` = a point on another β-curve).
* **`three_dvd_of_column`** — a 3 × 3 integer matrix with a column (±3, 0, 0) has determinant divisible by 3
  (Corollary T3).

Axioms (`#print axioms`): `forced_loop`, `run_const`: [propext, Classical.choice, Quot.sound]; `mod_eq`: [propext];
`three_dvd_of_column`: [propext, Quot.sound]. Compiled with `lake env lean ACResearch/Round52/ThickLoop.lean`.

## 6. Assessment and leads

* **D3∞ survives two more lengths, but the near-misses do not thin out.** D_FAIL orbits per length: 829, 816 (Round
  51), 1,415, 1,478 (m = 27–30); certified: all of m = 27, 28, 2,880 of the 2,893 at m = 29, 30 (13 open). The enumeration cost roughly doubles per unit of m (959 s → 2,029 s),
  so m = 31, 32 need resumable segments (about 70 and 150 minutes).
* **The algebraic criteria are now sharper but provably incomplete.** Lemma T is a reading-only obstruction valid for
  every diagram; with Lemmas U, S it pins down the shape of a counterexample (Corollary US″). But the D3 mechanism at
  S³ orbits is not reading-local: S₁₇ (§4.3) is S³, has a DM diagram, and no member of its level set is caught by U, S
  or T; its D3 rests on waves that only the diagrams show. A proof of D3∞ therefore needs more than occurrence
  patterns (the diagram, the full reading words, or the 3-manifold); and no occurrence shape that occurs in a D_FAIL
  orbit can serve as a criterion — 1+1+1 and (same-exponent pair)+1 do occur there.
* **Positive evidence.** Every S³ orbit with DM diagrams found so far (5 with m ≤ 16, the family R_k, and the 17 at
  m = 27) has some member none of whose diagrams is DM; the S³ DM diagrams come from tunnel-number-one knots (torus
  knots, Δ-matches with P(−2,3,11) and twisted torus knots, and unidentified knots including a non-fibred one), with
  a shortest meridian among the β-curves.

**Leads for Round 53.**
1. **S³ orbits next to D_FAIL.** Run §4's pipeline (pslq 13 → Tietze → Todd–Coxeter → knots) on the 1,377 (m = 29)
   and 959 (m = 30) PRE_D_OK orbits and on the 114 undecided orbits of m = 27, 28 (pslq 61, character variety); for
   each S³ orbit count its non-DM members. S₁₇ (one DM diagram among 32) is the closest approach so far: study which
   level handle slides carry its DM diagram to the 31 wave diagrams, aiming at a diagram-level Lemma S ("a DM S³
   diagram has a level slide to a diagram with a wave").
2. **The knots.** Identify the unidentified knots (s2, s3, s4, s9, S₁₇; e.g. hyperbolic volume with SnapPy, or the
   bridge number). In all 17 + 5 DM S³ diagrams (and in R_k) the non-trivial knot K_k has tunnel number one for a
   visible reason (another relator contains a generator exactly once, so the splitting of the exterior
   destabilises); whether every DM S³ diagram has this property is open and would tie D3∞ to tunnel-number-one knots
   and their shortest meridians (Round 51 Q2).
3. **Close m = 29, 30 and scale.** Certify the 13 open orbits (`results/round52_thick_certification.txt`): for the
   six tight ones a three-generator version of the torus search (a torus relator such as y²z⁻⁵ occurs in two of
   them, so ρ(y), ρ(z) have restricted traces and only ρ(x) is free) or GAP `GQuotients` with longer timeouts onto
   PSL(2,q), 17 ≤ q ≤ 61; for the others the character-variety pass with a longer Singular timeout. Then m = 31, 32
   (about 70 and 150 minutes of enumeration, in resumable segments).

## 7. Reproduction and files

All commands, with the scratch layout, are in `experiments/round52_thick_runs.sh`. In short:

```
g++ -O2 -std=c++17 -o dm52 experiments/round52_thick_dm.cpp
dm52 --dmenum 29 29 L29s1 --timelimit 5000 ; dm52 --dmenum 30 30 L30s1 --timelimit 5000
dm52 --dmfilter L29s1.dm.tsv L29s1.dmorb.tsv > L29.filter ; dm52 --dtest --list L29.cand.list < L29.cand.keys > L29.cand.dtest
python3 -I -B experiments/round52_thick_certify.py dfail2930.tsv chain --bin BIN --tables T26,T2728 --certs C47,...,C51 \
    --passes 15324867 --gaptimeout 150 --passtimeout 900 --deadline EPOCH
python3 -I -B experiments/round48_thick_permcheck.py round52_thick_nontrivial_m29_30.json
python3 -I -B experiments/round52_thick_shapes.py --cap 3000 < ORBITS.tsv ; python3 -I -B experiments/round52_thick_forcedcheck.py
pslq 13 7 --trace < pre2728.tsv ; python3 -I -B experiments/round52_thick_trivial.py < none.tsv ; GAP Todd-Coxeter
python3 -I -B experiments/round51_thick_knots.py < s3first.tsv > s3first.knots
python3 -I -B experiments/round52_thick_knotid.py --match < s3first.knots
cd lean && lake env lean ACResearch/Round52/ThickLoop.lean
```

Files written this round (track `thick`):

* `research/round-52-thick.md` (this report).
* `experiments/round52_thick_dm.cpp` (Round 51 engine + resumable `--dmenum` segments, `--dmmerge`),
  `experiments/round52_thick_certify.py` (certification chain), `experiments/round52_thick_charvar.py` (character
  variety → candidate primes), `experiments/round52_thick_trivial.py` (Tietze triviality), `experiments/round52_thick_shapes.py`
  (level-set features), `experiments/round52_thick_forcedcheck.py` (forced-loop exactness), `experiments/round52_thick_ltcheck.py`
  (Lemma T against per-diagram verdicts), `experiments/round52_thick_knotid.py` (reference knot polynomials),
  `experiments/round52_thick_torusq.py` and `experiments/round52_thick_torusq_subst.py` (torus-relation PSL(2,q) search),
  `experiments/round52_thick_runs.sh` (reproduction).
* `results/round52_thick_summary.txt`, `results/round52_thick_dm_m29_30.tsv.gz` (all 9,134 DM diagrams with witnesses),
  `results/round52_thick_dmorb_m29_30.tsv.gz` (5,229 orbits with filter / dtest verdicts),
  `results/round52_thick_dfail_m29_30.tsv.gz` (the 2,893 D_FAIL orbits with certificate source and group),
  `results/round52_thick_certification.txt` (chain log), `results/round52_thick_shapes.txt`, `results/round52_thick_q3.txt`.
* `certificates/round52_thick_nontrivial_m29_30.json` (permutation images; `round48_thick_permcheck.py`).
* `lean/ACResearch/Round52/ThickLoop.lean`.
