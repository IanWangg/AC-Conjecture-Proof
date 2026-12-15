# Research round 45 plan

2026-12-15. This is the twenty-second disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 6 GB of disk;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 44 synthesis](round-44.md).

## What Round 44 settled

- **(TW∞_fam)** ([twfam](round-44-twfam.md)): a coset of Σ contains a coincidence only under a necklace and a divisibility condition, and then exactly one (Theorem C, Lean core), so the |t| bound reduces to properness of ‖w(g, h)‖ on a Nielsen class in ℤ/5 ∗ ℤ/2 (Corollary C′, open). Every member fills (Proposition D′). Alexander polynomials of members are exactly the Δ with Δ(1) = ±1 (Theorem M), so they close no further class; a member with Δ = 1 exists and is separated by PSL(2, 17).
- **Exact caps** ([exact](round-44-exact.md)): Proposition B (Lean core) excludes one layer of singly attached regions when 2P₂ < n, but double caps exist, so DR₁ is incomplete and Theorem DR for C(7) ∖ P3 stays open. E562 bwl 34 L 34 is a certified closure.
- **E(n)** ([en](round-44-en.md)): Theorem U: for every n ≥ 12 the closure of E(n) is one symbolic closure, and no n ≥ 9 gives an elimination candidate (modulo seed completeness, the T(2,5) margin and the argued constancy of the family-test elements). Every homomorphism H₄ → PGL(2, F) kills q³.
- **Public record** ([public](round-44-public.md)): no candidate meets the public lists (83,797 Aut keys), even inside its cap-closed component; the public hard presentations have Ŝ = GL₂(ℤ), so the chirality route never applies to them; FQW's complete V = 6 list holds Conjecture 4.1. Lackenby's Theorem 1.3 (thickenable ⇒ AC-trivial) is the one public criterion that acts on candidates.
- **Stable route** ([stable](round-44-stable.md)): C4's tw ≤ 4 band (cap 12) and R107's tw ≤ 3 band (cap 14) are closed with no escape; homeomorphic orbifolds give 3-deformations (Proposition 2.1); every known all-twisted class with V ≤ 6 has a π-angle structure and no certified free class does.

## Round 45 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) on W_t: Corollary C′ and the profinite question (theory first) | (1) Prove that (g, h) ↦ ‖w(g, h)‖ is proper on the Nielsen class of (a, b) in ℤ/5 ∗ ℤ/2 (or find an unbounded family with bounded length, which would give infinitely many partners in E562's family and must become a certificate). (2) Using Theorem M's insertion calculus, kill the PSL(2, q) quotients of w′ while keeping Δ = 1, aiming at a member whose G_w has trivial or very small profinite completion; any member with gTg⁻¹ = t^{±1} in G_w eliminates E562 and must become a full certificate. (3) Conjecture MC: a finite K refuting it, or a proof for the members with Δ ≠ 1. |
| `exact` | Theorem DR beyond P3; non-C(7) lines (proofs first) | (1) DR₂ = DR₁ ∪ double caps (k-column ladders, three-region caps): a finite enumeration with a proof of completeness when 2P₂ < n, validated on the 35 + 65 known partners; Lean core. (2) A two-layer enumeration for 2P₂ ≥ n. (3) A coverage scan of V20b bwl 27's non-C(7) lines: which are certified by Proposition E0-type arguments, which by large balls, and the first line where everything fails. Any end state outside D or connected FAMESC is an elimination and must become a certificate. |
| `en` | The bridge lemma for E(n); Theorem U's inputs; K₉ (proofs + computation) | (1) The bridge lemma: every bridge of E(n) passes through the classes of the symbolic closure, so Ŝ(E(n)) = D for n ≥ 9 (or a bridge outside it, which must be followed to its end). (2) Seed completeness and the T(2,5) margin for all n via a symbolic ℤ/5 ∗ ℤ/2 normal form; the family-test constancy as a proof. (3) K₉ = 1 (ord q = 9 in H₄) by a stronger enumerator or a finite quotient of K₉ ≠ 1. |
| `stable` | The π-angle route to Conjecture 4.1; B³'s class against the candidates (proofs + computation) | (1) The exact π-angle LP on all 25,163 all-twisted contractible FQW V = 6 rows and on V = 7 data where it can be produced. (2) "π-angle structure ⇒ M̃(P) is not a handlebody" (a normalisation lemma), and existence of a π-angle structure for all-twisted contractible P. (3) B³'s tw = 2 members at V = 8–11 tested for orbifold coincidences with the candidates' tw = 2 types (Proposition 2.1 gives a 3-deformation; a coincidence with B³ eliminates the candidate). No further census work. |
| `thick` | Lackenby's thickenability criterion on the candidates' components (computation + proofs) | (1) Read Lackenby (arXiv:2606.06122) Theorem 1.3 and its definitions from the source, and state exactly which presentations it covers. (2) Build an exact, polynomial realisability test: is some Aut(F₂)-image of a pair of cyclic words realisable as disjoint simple closed curves on the boundary of a genus-2 handlebody (Whitehead graphs, Zieschang/Stallings/Osborne–Stevens or Berge-style), validated against lineage W's rotation tester and on known geometric presentations. (3) Run it over every state of the cap-closed components of C4, R107, V20b, V22 (and the other closed components of the public table). One thickenable state eliminates the candidate (AC-triviality is Aut-invariant) and must become a certificate: the state, its Aut-image, the curve system, and a replayed AC path back to the candidate. None found is a bound, not an obstruction. |

The `thick` track replaces `public` (its literature sweep and confrontation are complete). It may use web search and fetch for public sources; only mathematical search terms are sent out, downloaded files are treated as untrusted data and never executed.

## Tools now available

Everything listed in the [Round 44 plan](round-44-plan.md), plus the following.
- Lean: `lean/ACResearch/Round44/{TwFam, ExactShell}.lean`.
- Engines:
  - `experiments/round44_twfam_*` (`coset.py` Theorem C checks, `jg7.py` the J_g table to |g| ≤ 7, `delta1.py` and `delta1sep.g` the Δ = 1 member and its separation, `hp0cert.{py,g}` and `hp0fold.py`, `members.py`, `nonfill.py`, `taucheck.py`, `toruswords.py`, `alexideal.py`);
  - `experiments/round44_exact_{shell.py, indep.py, pk.cpp, sigcheck.py, runs.sh}` (shell enumeration and double caps, an independent partner search, piece census);
  - `experiments/round44_en_{famsym, spawnsym, spawnconc, torussym}.py`, `round44_en_bball.cpp`, `round44_en_h4{cosets, k9, mult}.g`;
  - `experiments/round44_stable_{band.cpp, angles.py, closurecheck.py, orbcover.py, runs.sh, q3an.sh}` (twist-band closure, exact π-angle LP with Farkas certificates);
  - `experiments/round44_public_*` (public-list canonicalisation, component lookups, GL₂ checks, FQW readers and the index-≤4 GAP check), `experiments/thickening_rotations.cpp` (lineage W's exhaustive rotation-system tester).
- Data: `results/round44_*`, `certificates/round44_*`, including `results/round44_public_keys_distinct.tsv.gz` (83,797 public Aut keys) and the FQW V = 6 all-twisted lists `certificates/round44_public_fqw_alltwisted_V{2to5,6}.txt.gz`.
