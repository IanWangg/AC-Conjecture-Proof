# Research round 44 plan

2026-12-15. This is the twenty-first disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 6 GB of disk;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 43 synthesis](round-43.md).

## What Round 43 settled

- **(TW∞_fam)** ([twfam](round-43-twfam.md)): μ(Σ) = Γ for odd P ≥ 3, so Claim 7′ holds in full; no member of W_t is primitive; a fibration criterion excludes gTg⁻¹ = t in G_w for 400 of the 469 conjugator classes with |g| ≤ 5 (69 open); the three known members are separated.
- **Exact closures** ([exact](round-43-exact.md)): V20b bwl 27 L 27 is a certified closure (resumable BFS, cap 28 for the two P3 classes, phase 2 unchanged). Under P3, E\* = 2m for every class (Theorem 3′). Proposition A bounds reduced C(7) annular diagrams by their shells; Theorem DR for C(7) ∖ P3 is open.
- **Collapse** ([kfree](round-43-kfree.md)): every collapse question of Rounds 38–42 is separated for every K ≥ 2, and the K-free grids are replayed by an independent checker. This line of questions is closed; the track is replaced this round.
- **E(n), C1, H₄** ([en](round-43-en.md)): every homomorphism C1 → PGL(4, F) is trivial, over every field (Theorem 1.4, computed). The B_n families pass the family test at cap 2n + 26 for every n ≥ 8. In H₄, q has translation length 0 in every isometric action; ord q is open.
- **Stable route** ([stable](round-43-stable.md)): no meeting between C4/R107 and B³'s matching types within caps 12/14 (exact depth bounds); C4's tw ≤ 3 band is closed at cap 12, so every cap-12 route to B³ passes through tw ≥ 4; Proposition 3.1 (descent for Conjecture 4.1); 1,443 all-twisted V = 6 classes are known, all non-free.

## Round 44 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) on W_t: the open conjugator classes, the \|t\| bound outside Σ, profinite versus genuine primitivity (theory first) | (1) The 69 open conjugator classes with \|g\| ≤ 5 (monodromy and Nielsen classes in F_m ⋊ ℤ for the fibred-open ones; BNS invariants or Δ_w = 1 for the non-fibred ones), then \|g\| ≤ 7. A member w with gTg⁻¹ = t^{±1} in G_w eliminates E562 and must become a full certificate. (2) Finiteness of the coincidences per coset of Γ in GL₂(ℤ) (the rest of the \|t\| bound). (3) Conjecture MC against genuine members, with non-profinite tools if needed. |
| `exact` | Exact partner caps beyond P3; the next certified closure (proofs first) | (1) Theorem DR for C(7) ∖ P3: bound shell peeling (Proposition A), get a finite multi-layer enumeration and a cap, validate on the 142 lines with a 3-site and against large balls, certify the C(7) ∖ P3 lines of the existing closures; Lean core. (2) The non-C(7) lines: count them, test a Proposition-E0-type argument, report the first line where every argument fails. (3) V20b bwl 28 L 28 or E562 bwl 34 in checkpointed segments with 2m caps and automatic `--capcls`. Any end state outside D or connected FAMESC is an elimination and must become a certificate. |
| `en` | E(n) σ-stability for all n; H₄; Theorem 1.4 consolidated (computation + proofs) | (1) Extend the two-parameter engine to every frozen class of the E(n) closure (family test at L + 4) and prove the closure's shape for all n ≥ N0; a torus word with a frame outside D is an elimination candidate and must become a certificate. (2) H₄: finiteness of q by an automatic structure or a word-problem solution of one's own, or BS(1, 2) = ⟨q, p²⟩ exhibited directly. (3) Lower priority: Theorem 1.4 without tr h = 0 and with exact part-1 checks. |
| `stable` | The candidates C4, R107 against B³'s class; Conjecture 4.1 (census + invariants + proofs) | (1) The tw ≤ 4 and tw ≤ 5 bands around C4's closed tw ≤ 3 band, and best-first searches ordered by (V, tw, T-invariant fingerprint) for C4 (cap 12) and R107 (cap 14) with the escape test; a meeting or an escape removes the candidate (certificate: a replayable path). (2) A quantity invariant under T, L̃ and N with flips, tested on B³'s class and the candidates. (3) The V = 6 census (resumable) and a descent for all-twisted classes without N⁻¹ moves. |
| `public` | Public results: literature map, confrontation with our candidates, import of invariants and candidates (literature + computation + checks) | (1) A sourced table of public results (above all 2015–2026) on potential counterexamples (AK(n), Miller–Schupp, Myasnikov, Burns–Macedonska, Havas–Ramsay), search and machine-learning trivialisations (e.g. Shehper et al. 2024 and later), stable AC, invariants and claimed (dis)proofs; for each candidate of this programme, whether a public trivialisation, equivalence or obstruction exists; any public trivialisation of one of our candidates is replayed with `round24_coordinator_acverify.py`. (2) Implement any genuine public AC or 3-deformation invariant and evaluate it on our candidates; compute basic chirality data for any public presentation that is a stronger candidate than ours. (3) The programme's literature map in research/round-44-public.md. |

The `public` track replaces `kfree` (its collapse questions are all closed). It may use web search and fetch for public sources; only mathematical search terms are sent out, downloaded files are treated as untrusted data and never executed.

## Tools now available

Everything listed in the [Round 43 plan](round-43-plan.md), plus the following.
- Lean: `lean/ACResearch/Round43/{TwFam, ExactBrick, ExactC7, KFreePM, KFreeWI, KFreeChain, KFreeBritton, KFreeTorus}.lean`.
- Engines:
  - `experiments/round43_twfam_*` (`sigma.py` Γ-reduction and checks, `jg.py` the J_g table with Brown's criterion and Alexander polynomials, `jgcheck.g`);
  - `experiments/round43_exact_{open.cpp, runs.sh, brick.py, c7.py}` (checkpoint/resume `--ckptfile/--ckpttime/--resume/--ckptend`, re-exploration `--capcls`);
  - `experiments/round43_kfree_ballcheck.py` (independent grid checker, mpmath intervals) and the Round 42 SU(3) K-free pipeline;
  - `experiments/round43_en_{c1chart, c1lift7, c1verify, c1scan, chartcover, bnsym2}.py` (chart certificates over ℚ(ζ₇₇), two-stage certificates, independent verifier; the two-parameter B_n engine), `experiments/round43_en_h4pq.g`;
  - `experiments/round43_stable_{meet.cpp, pathcheck.py, kappacheck.py, passages.py, census.sh, runs.sh}` (bidirectional meeting search with exact bounds, `--twset`, `--residtw`, lifts, descent; Python path replay; resumable V = 6 census driver).
- Data: `results/round43_*`, `certificates/round43_*`. Round 43's bwl 27 end checkpoint (1.2 GB) and final signature stay in the coordinator's scratch (`exact43/runs/`), read only.
