# Ordinary AK(3) search from the complete distance-four layer

**No ordinary AC trivialization of AK(3) was found.** The main search compared **93,523,982 distinct forward cyclic pairs** with **2,066,830 known-trivial pairs**. No pair agrees even after a simultaneous ambient automorphism, independent row inversion, cyclic conjugacy and row exchange. Of the forward pairs, 91,842,733 have cyclic energy above 33 and 68,408,978 exceed Round 22’s walk cap of 52. Neither coordinate of any indexed forward pair is primitive, and no indexed pair can expose a primitive in one further ordinary product, even with an unrestricted conjugator. These are decisions on a reproducible finite frontier. The beams do not enumerate an energy component. [Coverage, exact histograms and decisions](../results/round23_ak3_search_coverage.json)

A fresh eight-pass continuation added 438,322 distinct forward keys beyond that union. Across both runs, **93,962,304 distinct forward pairs** passed the signed and ambient comparisons and the two independent terminal-product tests. The tables below give the main-run counts, and the reproduction section records the continuation separately.

The arbitrary-tail rank-two test also excluded a join from 1,024 forward witnesses to 2,066,830 reverse pairs. A different strengthening allowed one more ordinary product with an unrestricted conjugator before an ambient meet. It excluded that possibility from 425,200 forward pairs to the 149,481-pair intermediate reverse frontier.

## Literal entries and controls

The ordered start is `(xxxYYYY, xyxYXY)`. Capitals denote inverse generators. A cyclic key independently cyclically reduces each row, minimizes its rotations and inverse rotations, then sorts the two rows. Energy is the sum of the two cyclic lengths. Caps below apply at product boundaries. Strict elementary ledgers record intermediate raw lengths separately.

All nine minimum entries and the five normalized-row witnesses from Round 22 were aligned to their specified starting markings and replayed by the Python and C++ strict interpreters. From minimum 7, two enumerators agree on the full distance-four first layer. **Each of its 3,564 rows has an individually compiled and double-replayed strict entry**. Every first endpoint has energy 36 and raw entry peak 44. The receipts store the literal rotations and relative bridge for each first product. [First-product witnesses](../certificates/round23_ak3_search_first_edges.json.gz) · [Strict entry audit](../experiments/round23_ak3_search_entries.py) · [Round 22 starting witnesses](round-22-ak3-search.md)

| Calibration ending at literal `(x,y)` | AK(2) moves | Pure archive control moves |
|---|---:|---:|
| Prior guided graph | 42 | 17 |
| Prior bidirectional walk | 190 | 56 |
| Width-six novelty beam | 180 | 30 |
| Whitehead-scored beam | 546 | 55 |
| Reverse-witness-directed beam | 291 | 22 |

The guided graph and walk controls ran before the search. The three new controls used their production kernels. Each new control ledger passed both interpreters. For control starts other than literal AK(3), the existing harness substitutes the start words and initial lengths in a scratch build of the strict C++ verifier. [Width-six control ledgers](../certificates/round23_ak3_search_beam_controls.json.gz) · [Whitehead control ledgers](../certificates/round23_ak3_search_descent_controls.json.gz) · [Directed control ledgers](../certificates/round23_ak3_search_targeted_controls.json.gz)

## Forward coverage

Each main pass visits all 3,564 first rows and all five old witnesses. Per root and product depth, the beam tries 36 signed rotated products per parent. Every sixth proposal draws a relative bridge of length at most four. It rejects cyclic energy above 84 and previously retained ordered states at that root. It takes three low-energy candidates with random score perturbations and up to three further distinct candidates sampled from the remainder. From the first rows the next receivers are B,A,B,A. Both sixth-receiver choices occur. From the five witnesses the receivers alternate, with the starting slot alternating between passes. In pass zero **all 3,569 roots retained six children at the first extension**. A separate stack reducer and exhaustive rotation normalizer reproduced every state and count in twelve deterministic shards, including all five witness slots. The complete schedules comprise 1,326 full passes and 6 further completed shards, with 120 shards per pass. [Beam kernel](../experiments/round23_ak3_search_beam.py) · [Pass-zero frontier](../certificates/round23_ak3_search_pass0.tsv.gz)

| Forward search | Proposed products | Retained with multiplicity | Distinct pairs in this row of the table | Energy range |
|---|---:|---:|---:|---:|
| Nine extensions, width six | 7,827,068,844 | 237,298,663 | 85,767,668 | 17–84 |
| 24 signed corridors, sixth endpoints | 15,948,120 | 130,196 | 107,660 | 22–120 |
| All open signed histories, sixth endpoints | 26,502,264 | 231,016 | 187,029 | 17–128 |
| Previously empty first-distance strata | 1,337,472 | 12,384 | 12,347 | 17–372 |
| Up to 32 extensions, Whitehead score | 327,856,368 | 14,038,608 | 5,268,395 | 17–120 |
| Up to 22 extensions, directed trigram score | 30,561,980 | 1,582,458 | 1,372,272 | 17–104 |
| Up to 32 further products from signed sixth endpoints | 162,476,856 | 6,949,475 | 2,796,114 | 17–120 |

The union also includes the literal cyclic entries. Overlap between rows of the table is removed in the union. Exactly 29,025 union keys occur in the published 51,696-key forward checkpoint from Round 22. The Whitehead score favors short individual-coordinate minima under Aut(F₂), with separate retention for the sum of both minima and for novelty. Its 16 passes use caps 96, 108 and 120. The directed search uses five old and five new forward/reverse pairings with verified entries. It favors small differences of cyclic trigram counts in the homologically normalized frame while retaining energy-ranked and random candidates. These scores guide proposals. Exact comparisons decide the outcomes. [Whitehead search](../experiments/round23_ak3_search_descent.cpp) · [Directed search](../experiments/round23_ak3_search_target.cpp) · [Directed roots and their ledgers](../certificates/round23_ak3_search_targeted_roots.json.gz)

The sign-preserving corridor beam used every one of the 1,782 compatible distance-four first rows for each of the 24 signed ABABAA/ABABBB extensions. Rotations preserve the prescribed receiver and donor orientations throughout. It retained up to four states per root and depth under cap 120. Another beam read the full signed register, selected all 10,315 ordinary-open labels, and sampled two distinct first rows for each label at each axis distance 0–5. Under cap 128, 10,282 labels had a sixth endpoint. Reopening the 3,096 empty label/distance strata with zero relative bridge after the first product and cap 512 retained four sixth endpoints in each stratum. **All 61,890 label/distance strata therefore contributed actual endpoints.** The largest rescue energy was 372. These samples do not decide whether a signed label can expose a primitive. Both one-extra-product primitive scanners were negative on each of these three sixth-endpoint collections. [Signed corridor endpoints](../certificates/round23_ak3_search_corridor.tsv.gz) · [Open-label endpoints](../certificates/round23_ak3_search_open.tsv.gz) · [Reopened strata](../certificates/round23_ak3_search_rescue.tsv.gz) · [Signed register](round-23-ak3.md)

We also recovered one signed path in each of the 10,315 open labels at first distance zero. They end at 6,645 distinct cyclic pairs. For each label, the released record specifies the minimum, initial row order, six signed product edges, literal endpoint and digest of the expanded strict ledger starting at AK(3). An independent reader checked each prescribed sign and receiver, reconstructed the complete ledger, and replayed it with both strict interpreters. The six products are counted from the aligned minimum marking. [Signed sixth-endpoint witnesses](../certificates/round23_ak3_search_signed_six.jsonl.gz) · [Expansion and verifier](../experiments/round23_ak3_search_expand_six.py)

From those 10,315 literal sixth endpoints, three additional Whitehead-scored passes used caps 96, 108 and 120 and up to 32 further products. Each pass tried every label. The table counts their union separately, and every retained pair went through the same enlarged ambient and terminal-product audits. [Sixth-endpoint extensions](../experiments/round23_ak3_search_follow.py)

The lower bounds guided receiver selection without suppressing early archive meets. All nine energy-17 minima need at least six products to expose a primitive. From the literal start at least nine single-letter conjugations are necessary. The seven-multiplication and six-occupied-gap bound in the sibling census is conditional on using exactly nine conjugations. The seed ledgers already contain ordinary moves. [Product bound](round-23-ak3.md) · [Conjugation and gap bounds](round-23-ac-disproof.md)

## Known-trivial side and ambient comparisons

Replay of all 443,569 printed moves in the 640 pure Lisitsa–Vernitski ledgers and an independent parse of all 444,209 printed states produced the same **25,938** cyclic keys through energy 60. The new backward walks alternated 16 batches rooted at the basis with 16 rooted in the archive, 512 walks per batch, through cap 68. Including archive roots gave 85,006 distinct pairs. Union with the Round 22 reverse checkpoint gave 149,481. Four additional backward beam passes started from 96 copies of the basis, 1,952 archive roots and 2,048 intermediate reverse roots. Selection favored two nonprimitive rows and varied the target energy. These passes proposed 47,156,184 products, saved 1,932,192 distinct pairs with two nonprimitive rows and added 1,917,349 new keys. [Full reverse checkpoint](../certificates/round23_ak3_search_reverse.tsv.gz) · [Archive source](https://doi.org/10.5281/zenodo.23061803)

| Cyclic energy | Forward union | Reverse union |
|---|---:|---:|
| 2–16 | 0 | 15,903 |
| 17–33 | 1,681,249 | 516,173 |
| 34–40 | 4,656,566 | 354,784 |
| 41–52 | 18,777,189 | 599,505 |
| 53–60 | 16,916,608 | 336,003 |
| 61–84 | 50,140,154 | 244,462 |
| 85–128 | 1,344,548 | 0 |
| 129–512 | 7,668 | 0 |

The initial 149,481 reverse pairs give 123,041 simultaneous Whitehead classes. Blockwise comparison used both homological normalization and an independently implemented necessary cyclic-run test followed by exact Whitehead comparison of survivors. For the enlarged union, one implementation Euclidean-reduces the ordered exponent matrix to the identity. Another uses subtractive Nielsen moves. The kernel of Aut(F₂) → GL₂(ℤ) is inner, so normalized cyclic classes differ only by the finite row/order and alphabet symmetries. One lookup hashes exact minimal cyclic words. The other uses independent minimum rolling fingerprints over all rotations and inverses. Each expanded reverse index contains all signed letter markings. Neither lookup returned a candidate on any indexed forward block. A hash collision could add a candidate and could not hide an equality. The separate signed cyclic lookup was also empty. Unfiltered Whitehead reduction independently counted **1,888,362** classes on the full reverse side and found zero matches on its 5,119-pair check. The basis, a Nielsen shear and archive-derived product controls exercise the positive branches. [Normalized lookups](../experiments/round23_ak3_search_bulk.cpp) · [Whitehead cross-check](../experiments/round23_ak3_search_counter_audit.py)

For the primitive-coordinate check, cyclic Whitehead descent and the independent mechanical word of each primitive abelian slope agreed throughout the globally deduplicated union. The smallest individual Whitehead length in the union is 5. The unrestricted final-product decision was also checked on every block. One scanner uses seam cancellation and the required primitive slope. An independent solver reconstructs the middle-length cuff from a cut of the longest and a rotation of the shortest. Both accepted the AK(2) final-product fixture. [Independent terminal-product solver](../experiments/round23_ak3_search_last.cpp)

The receipt gives the histogram of the smaller of the two coordinate minima for every pair. [Coordinate tests](../experiments/round23_ak3_search_primitive.cpp)

## Exact joins beyond equality

| Test | Forward scope | Known-trivial scope | Result |
|---|---:|---:|---|
| Arbitrary-tail rank-two, stratified sample | 1,024 pass-zero pairs | 2,066,830 | No join |
| Arbitrary-tail rank-two, complete eligible pass-zero energy slice | 16,947 at energy 34–40, each row ≤31 | 149,481 | No join |
| One unrestricted product, then any simultaneous ambient automorphism | 425,200 | 149,481 | No join |
| One unrestricted product from entries and six frontier samples, then an ambient join | 9,690 | 2,066,830 | No join |
| Two unrestricted products changing receiver, then any simultaneous ambient automorphism | 287 | 149,481 | No join |
| Two unrestricted products to a primitive row | 71,117 | All primitive targets | No hit |

The rank-two decisions allow independent conjugating tails, free changes of subgroup basis and simultaneous signed ambient letter permutations. The intrinsic-basis index and the separate rotation-core/barbell test agreed. For small reverse energies the index exchanged the roles of the catalogues to shorten its bridge enumeration. Both engines accepted the basis versus its Nielsen shear. The 16,947-pair slice covers every pass-zero key satisfying the stated length conditions. The larger forward union has only the signed and simultaneous-ambient decisions everywhere. [Wide slice](../experiments/round23_ak3_search_wide.py) · [Reverse-beam shards](../experiments/round23_ak3_search_counter_join.py)

For the one-product test, fix the prospective receiver and donor sign. A Nielsen shear predicts the homological frame after that product. The donor must then agree with a reverse coordinate. It remains to decide whether three specified cyclic classes bound a pair of pants. A positive-gap realization has its longest cuff of the form $AqBq^{-1}$ up to rotations and signs. Otherwise the three cyclic arcs meet with overlap lengths fixed by their lengths. An independent checker multiplies literal intersecting-axis rotations, using the longest cuff as an input. Python and C++ independently generated the same candidate triples. They made 110,683,892 triple checks after within-shard deduplication. The source set is the union of pass zero, the 24 signed endpoints and the initial all-open-label endpoints. [Single-product join](../experiments/round23_ak3_search_neighbor.cpp) · [Independent contact test](../experiments/round23_ak3_search_contact.cpp)

For two products on different receivers, write the initial pair as $(A,B)$ and the final pair as $(U,V)$ in the predicted common marking. The intermediate cyclic pair must be $(U,B)$. The tests on $(A,B,U)$ and $(B,U,V)$ are jointly sufficient because the rows may be independently conjugated between products. Both rotation generators agreed on the touching first products. For longer disjoint first products, two different substring filters and the two pants tests agreed. The scan covered 2,296 signed charts. The two-product primitive scan instead used six four-cuff queries per source, 426,702 queries in total. Two disk implementations and a separate geometric four-boundary test agreed and accepted the positive control. Its source sample takes 4,096 distinct pairs from each of four frontiers, then adds the remaining corridor endpoints through energy 50 and original all-open-label endpoints through energy 35. [Receiver-changing join](../experiments/round23_ak3_search_two.cpp) · [Two-product primitive scans](../experiments/round23_ak3_search_suffix.py)

## Closest frontier pairs

In the homologically fixed frame, require one identical signed cyclic row. Minimize the absolute gap in complementary lengths, then maximize the common row length. The best gap is zero. The expanded-reverse ranking scanned exact strings with zero gap and shared length at least 107, a cutoff justified by a previously verified zero-gap match of length 107 in the intermediate index. The table gives representatives of ties. The Hamming column minimizes cyclic letter mismatches in the complementary rows over compatible markings, rotations and inversion. The two highest-ranked forward representatives have the same closest reverse partner. In the normalized frame each shares a length-183 row exactly. In their length-93 complementary rows, a minimizing alignment differs by the adjacent exchange `Yx` ↔ `xY` at zero-based positions 43–44, or `yX` ↔ `Xy` at positions 81–82, respectively. The exact product tests below exclude a join to that partner in at most three products in both cases. Neither length equality nor Hamming distance bounds the number of remaining AC moves. [Literal alignments](../results/round23_ak3_search_alignments.json)

| Forward cyclic representative | Reverse cyclic representative | Shared length | Complement mismatches / length |
|---|---|---:|---:|
| `XXXXyXyyyxyXY`<br>`XXXXyyyxyXYXXyXYXyXyyyxyXY` | `XXYXYYXyxyyyXXYY`<br>`XXYXYYXyxyyyXYXYXYXYYXyxyyyXXYY` | 183 | 2 / 93 |
| `XXXyXyxyXyyxyXYXXXyyyyxyXY`<br>`XXXyXyyyyxyXY` | `XXYXYYXyxyyyXXYY`<br>`XXYXYYXyxyyyXYXYXYXYYXyxyyyXXYY` | 183 | 2 / 93 |
| `XXXXyyxyXyxyxyXYXyXYXXy`<br>`XXyXXyyXyxyxyXYXyXY` | `XXyXYXyXYxYYXYYYY`<br>`XXyXYXyXyXYxYXYxYYXYYYY` | 155 | 10 / 109 |
| `XXyXYXyxYXXyXYXyyyXyyXyXyyyXyXXyyXY`<br>`XXyXYXyyXyyyXyXXyyXY` | `XXYXYXXYXyxyXyxyXYXYXXYXyxyXyyxyXYXy`<br>`XXYXYXXYXyxyXyyxyXYXy` | 147 | 114 / 261 |
| `XXyXYXyyXYYXXyXYXyyXyyyXyXXyyXyxyXy`<br>`XXyXYXyyXyyyXyXXyyXY` | `XXYXYXXYXyxyXyxyXYXYXXYXyxyXyyxyXYXy`<br>`XXYXYXXYXyxyXyyxyXYXy` | 147 | 110 / 261 |

Both sides of every displayed pairing have strict ledgers from their respective ends. Both interpreters replayed each ledger to its recorded literal endpoint, whose signed cyclic key is the table entry. They are separate paths. On 109 specified near pairings, including all five displayed, both receiver choices, all signs and both row orders gave no join with zero, one or two products, even with arbitrary conjugators and a final simultaneous ambient automorphism. Two products on the same receiver reduce to a four-cuff sphere with that donor repeated. The geometric test and a disk solver agreed. [Strict frontier ledgers](../certificates/round23_ak3_search_closest.json.gz) · [Pairwise exact tests](../experiments/round23_ak3_search_near.py)

An additional three-product screen tested 6,656 marked histories on 13 specified pairings. It excluded 6,656, and excluded all tested three-product markings on 13 pairings. For the 11 pairings that also passed the exact zero-through-two exclusion, at least four more products are required to reach that specified reverse partner up to the allowed symmetries. Each terminal row must be a product of signed conjugates of the two initial rows with the formal leaf counts of the receiver history. Running the history backwards supplies two further necessary equations. A positive flat equation alone does not construct a shared sequence of conjugators. The receipt distinguishes confirmed exclusions, paired positive flat equations and undecided histories. Four synthesized three-product fixtures, one of each receiver pattern starting in slot A, survived in their actual signed markings. Both strict interpreters replayed their literal product ledgers. [Per-marking decisions and witnesses](../certificates/round23_ak3_search_flat_markings.json.gz) · [Three-product decisions](../experiments/round23_ak3_search_three_budget.py) · [Fixture ledgers](../certificates/round23_ak3_search_three_controls.json.gz)

One inexpensive obstruction uses signed cyclic subword counts. For length $k$, count periodic cyclic windows and subtract the counts of inverse windows, using one coordinate for each inverse pair. In an oriented pants relation the boundaries split into at most six arcs counted with occurrence. In the intersecting case the three boundaries each have two arcs, paired with inverse orientations. In the disjoint case the long boundary has four arcs and the two short boundaries supply one each. Interior windows cancel. At most $6(k-1)$ starting positions cross a cut, including for short periodic cuffs. An empty intermediate word contributes zero. Thus a rim that is a product of $N$ conjugates has signed discrepancy at most $6(k-1)(N-1)$ in ℓ₁ from the sum over its oriented leaves, by successive multiplication. This holds in every simultaneous ambient chart. The two exponent vectors determine the net signed multiplicities. Separating windows were re-counted by an independent pass over the entire oriented boundary. The implementation passed 36,000 pants checks and 6,000 actual flat-product checks. The pants examples attained the single-product bound at every tested length from 2 through 7. [Subword witness test](../experiments/round23_ak3_search_subwords.py) · [Positive checks](../experiments/round23_ak3_search_subwords_check.py)

The same signed-window condition also screened all six two-product primitive-rim possibilities at each of the 12,347 high-energy rescue endpoints. It excluded 63,365 marked rims. Independent area and disk solvers agreed on 4,092 further negative markings after simultaneous shortening. The group refinement allowed six seconds per solver on at most twelve queries at once. It reached 201 group timeouts and left 352 groups unscheduled. When the broad beam finished, sixteen workers retried the remaining equations individually with three seconds per solver, a 3 GiB address-space limit per solver and a 960-second scheduling budget. Both solvers excluded 3,577 more markings. Of the remaining individual jobs, 2,983 timed out, 0 reached the memory limit and 65 were unscheduled. In total **9,508 rescue endpoints cannot expose a primitive in two more products**. The receipt lists all 3,048 undecided markings on 2,839 endpoints. The known positive two-product marking survived the screen and both solvers accepted it. Witness lines follow the order of the released rescue TSV. [Window discrepancies](../certificates/round23_ak3_search_rescue_rims.jsonl.gz) · [Grouped tests](../experiments/round23_ak3_search_rescue_refine.py) · [Individual retries](../experiments/round23_ak3_search_rescue_individual.py)

A four-product follow-up applied the singleton, pants and signed-window necessities without invoking the higher-cuff disk searches. Across 13 pairings, it excluded 18,326 of 26,624 marked histories. A 1,200-second refinement, with a two-second limit per exact solver call, reused flat equations across the surviving histories. Two exact disk solvers agreed on 638 distinct queries and excluded 1,599 additional histories among the 8,298 survivors that entered this stage. After both screens 6,699 histories remained open across those pairings. Every receiver pattern starting on A had a positive four-product fixture. [Four-product screen](../experiments/round23_ak3_search_four_budget.py) · [Exact refinement](../experiments/round23_ak3_search_four_refine.py) · [Strict fixtures](../certificates/round23_ak3_search_four_controls.json.gz)

## Runtime and memory

The guest exposed 32 vCPUs and 125 GiB of RAM. All long computations used the Round 21 process-group RSS guard. The broad beam used 27, then 23, 15 and finally 24 workers as cores moved to independent comparisons and subgroup shards. It resumed at atomic checkpoints at each change. The table gives wall seconds and sampled process-group RSS in KiB. Sampling can miss short peaks. Some guards covered waiting for a prerequisite, as noted.

| Computation | Wall seconds | Sampled peak RSS, KiB |
|---|---:|---:|
| Archive replay, strict controls and independent print reader | 30.90 | 130,944 |
| Nine-extension beam, four allocations | 18,900.42 | 1,115,236 |
| First backward walks | 111.63 | 57,000 |
| Backward nonprimitive-row beams | 335.73 | 479,672 |
| Whitehead-scored forward passes | 3,487.30 | 1,058,420 |
| Reverse-witness-directed passes and checks | 864.87 | 2,123,816 |
| All-open-label pass and checks, including prerequisite wait | 2,203.58 | 983,068 |
| Zero-stratum rescue and checks | 164.54 | 1,823,644 |
| 1,024-source rank-two scan against 149,481 reverse states | 2,670.20 | 713,576 |
| Additional reverse-beam rank-two shards | 4,553.45 | 5,844,572 |
| Full reverse Whitehead audit | 298.78 | 2,021,928 |
| Wider pass-zero rank-two slice | 3,562.97 | 1,694,852 |
| Expanded reverse one-product shards | 4,887.11 | 661,896 |
| All-label strict paths and downstream replay | 490.60 | 128,328 |
| Three beams from all signed sixth endpoints | 1,605.12 | 1,844,892 |
| High-energy rescue rim screen and refinement | 2,978.17 | 16,891,100 |
| Four-product screen and exact refinement | 1,476.38 | 1,073,372 |
| Global frontier merge and both coordinate checks | 455.98 | 261,380 |
| Standalone eight-pass continuation | 265.43 | 1,833,956 |
| Continuation overlap and terminal audits | 119.57 | 162,840 |

The extended ambient scans and subgroup jobs ran concurrently with the forward beams. Aggregate monitoring from 06:16 UTC onward observed a maximum of 21,752,400 KiB across guarded groups and their guards. Earlier phases have individual guard records. [Machine receipts](../results/round23_ak3_search_runtime.json)

## Reproduction

Use repository revision `a3d1b5f4a2ae6c3884af9313c86a7640a4dfaba3` with this track’s files overlaid. Run from the repository root. The recorded run used Python 3.12.3 and GNU C++ 13.3.0 on Linux. The full replay selects exactly the recorded pass/shard manifest. The driver uses sequential phases, so its wall time can exceed that of the concurrent research run. Completed checkpoints can be reused. GCC warns about the inherited, macro-renamed reference main in cyclic_component.cpp, which lacks an explicit return. The search binaries call their own entry points. [Reproduction driver](../experiments/round23_ak3_search_run.sh)

~~~sh
w="$HOME/r23-ak3-search/work/rebuild"
mkdir -p "$w"
curl -fL https://zenodo.org/records/23061803/files/640_simplification_paths.zip -o "$w/pure.zip"
for phase in prepare replay audit; do
  bash experiments/round23_ak3_search_run.sh "$w" "$phase" || exit 1
done
~~~

A single open-label witness can be expanded without rerunning a search. For example, this produces the full literal ledger for the first distance-zero sample of the indicated minimum-7 history and verifies it before writing it.

~~~sh
w="$HOME/r23-ak3-search/work/one-ledger"
mkdir -p "$w"
python3 experiments/round21_memory_guard.py 90 python3 -B \
  experiments/round23_ak3_search_expand_six.py "$w" 'ABABA/7/0/++++-+' > "$w/ledger.json"
~~~

To reproduce the eight-pass continuation on a fresh machine without rebuilding the preceding frontier, use the bundled first-layer and full reverse TSVs. This command resumes at the first pass after the published manifest, writes atomic per-shard checkpoints and compares every new retained state against the enlarged reverse index. Repeating the same command reuses finished shards. An optional final integer gives an explicit first pass. The continuation check used 18 workers. The default is 28, and the random seed depends only on the pass and root.

~~~sh
w="$HOME/r23-ak3-search/work/extension"
mkdir -p "$w"
python3 experiments/round21_memory_guard.py 108 python3 -B \
  experiments/round23_ak3_search_continue.py "$w" 8
~~~

The standalone command was also run on fresh scratch for eight full passes starting at pass 1327. It retained 948,073 distinct cyclic pairs and produced zero signed or normalized matches. Of these, 438,322 were new to the entire main union, bringing the joint total to 93,962,304. The primitive-coordinate and both terminal-product tests also gave zero hits. A literal set difference and a separate multi-file union histogram agreed. [Continuation audit](../experiments/round23_ak3_search_extension_audit.py)

To resume with the first eight passes beyond both published searches, start at pass 1335.

~~~sh
w="$HOME/r23-ak3-search/work/next"
python3 experiments/round21_memory_guard.py 108 python3 -B \
  experiments/round23_ak3_search_continue.py "$w" 8 1335
~~~

## Open directions

For the two length-183 matches, the constructive target is an adjacent exchange in the 93-letter complement while returning the shared row to its signed cyclic class. Any such bridge to the specified partner needs at least four products. Both literal ends are available for a two-sided search. The signed register now has concrete sixth endpoints in every sampled first-distance stratum. The rescue catalogue records the residual two-product rim decisions and supports further signed extensions from its high-energy endpoints. The receiver-changing two-product test can be extended to more forward sources because the two ends determine the intermediate pair. For the four-product marks surviving the cheap screen, the higher-cuff disk tests could rule out additional cases before searching for compatible intermediate cyclic classes.
