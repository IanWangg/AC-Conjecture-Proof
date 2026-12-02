# Nine single-generator conjugations necessary for an ordinary AK(3) trivialization

**Theorem.** Every ordinary rank-two AC path from the literal ordered pair `(xxxYYYY, xyxYXY)` in the fixed free group on $x,y$ to any free basis uses **at least nine single-generator conjugations**. Capitals denote inverses. The allowed operations are inversion of one row, right multiplication by the other row and conjugation of one row by one of $x,X,y,Y$. The count allows Nielsen intervals and intermediate words of arbitrary length. Derived Nielsen operations that expand into inversions and multiplications obey the same bound. Stabilization and changes of ambient marking lie outside its scope. Ordinary AC-triviality of AK(3) remains open.

The first appearance of any ambient primitive in the row subgroup requires at least **seven** conjugations. Simultaneous unimodular primitive slopes in that subgroup require at least **eight**. A second theorem, independent of total length, requires at least two conjugations on each axis. It excludes even a single arbitrary-power transport on one axis amid unlimited moves on the other.

The six-letter exclusion proves the requested intermediate theorem, **at least seven single-generator conjugations**, under the same hypotheses. The seven-letter exclusion raises the bound to eight and the eight-letter exclusion raises it to nine. At nine conjugations at least seven multiplications are necessary, at least six distinct internal gaps must contain products, and some axis change requires a subgroup whose shortest generating pair has maximum row length at least 19. The track receipt collects the censuses and SHA-256 digests of their underlying records. [Round 23 incidence receipt](../results/round23_ac_disproof_incidence.json).

## Six-conjugation census

For the unrestricted mask the first two splits leave 222 signed schedules with an admissible integral primitive slope pair and ambient final envelope. A third split excludes 192 and a fourth excludes the remaining 30. The 30 that survive three splits have a short description. Their first four letters are `XXXX` or any permutation of `Xxxx`. Their last two are `Y` followed by any letter, or `y` followed by `y` or `Y`. Survival requires some single branch to pass every test. [Complete six-letter receipt](../results/round23_ac_disproof_six.json).

| Permitted gaps | Schedule–mask pairs | Unsplit exclusion | First split | Second split | Third split | Fourth split | Survive |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4,096 | 4,096 | 0 | 0 | 0 | 0 | 0 |
| 1 | 20,480 | 20,480 | 0 | 0 | 0 | 0 | 0 |
| 2 | 40,960 | 40,960 | 0 | 0 | 0 | 0 | 0 |
| 3 | 40,960 | 36,052 | 4,908 | 0 | 0 | 0 | 0 |
| 4 | 20,480 | 9,938 | 9,168 | 1,374 | 0 | 0 | 0 |
| 5 | 4,096 | 1,152 | 1,800 | 922 | 192 | 30 | 0 |

A mask marks the gaps where multiplications are permitted. Its zeroes forbid only multiplication. Masks overlap as path classes. The last row alone proves the new exclusion. The JSON lists the masks once in binary order. In each schedule’s string, the character at the corresponding position gives its first excluding depth. Zero means the schedule fails before any split.

For the unrestricted mask the following table gives the strongest stage reached by any branch at the first excluding depth. A binary-incidence failure means the prefinal envelope lacks two distinct primitive parity slopes. An integral failure means two such parity slopes occur but no tested branch contains primitive classes of unimodular slopes. A final-envelope failure means some branch passed the integral test and none finished at the based rose. Two independent implementations agree on the reason for each of the 4,096 words. [Per-word reasons](../results/round23_ac_disproof_six_stages.json), [reason classifiers](../experiments/round23_ac_disproof_six_stages.py).

| First excluding depth | Binary incidence | Integral incidence | Final envelope |
|---:|---:|---:|---:|
| 0 | 1,056 | 0 | 96 |
| 1 | 1,512 | 152 | 136 |
| 2 | 872 | 0 | 50 |
| 3 | 182 | 0 | 10 |
| 4 | 30 | 0 | 0 |

## Seven-conjugation census

The binary test leaves exactly 24 of 16,384 signed schedules. Each has the form `XXY` followed by one of `XX, Xx, xX`, then one of `y,Y`, then any letter. Only the all-ones mask survives. Every one of these 24 passes a mod-4 split at just the first block followed by binary splits. None passes mod-4 splits at the first **two** blocks followed by binary splits. [Seven-letter census](../results/round23_ac_disproof_seven.json), [individual mod-4 classifications](../results/round23_ac_disproof_seven_refined.json).

| Permitted gaps | Unsplit | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Pass binary | Pass mod 4 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16,384 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 98,304 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 245,760 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 294,694 | 32,986 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 106,972 | 123,714 | 15,066 | 8 | 0 | 0 | 0 | 0 |
| 5 | 19,016 | 41,678 | 30,642 | 6,514 | 454 | 0 | 0 | 0 |
| 6 | 1,872 | 3,550 | 5,940 | 3,472 | 1,214 | 312 | 24 | 0 |

“Unsplit” and “Split” columns count first exclusions. The binary pass column follows testing through the final block. These figures cover all 1,048,576 schedule–mask pairs. A plus sign in the JSON records passage through every binary depth.

### Why extra binary splits cannot settle the seven-letter survivors

For each of the six distinct length-six prefixes of those 24 schedules, there is a fully binary-split branch whose endpoint is the rose. The receipt gives its six ordered line pairs and all intermediate vertex counts. A Schreier-word replay checks every count and the terminal rose. Conversely, if any other length-six prefix attained the rose, appending one letter would pass the unrestricted seven-letter test, contradicting the full census. No shorter prefix can reach the rose under full binary splitting, since it could be extended to a passing six-letter schedule. Thus six is the **exact first depth** at which this envelope construction can lose all subgroup information. [Six explicit branch witnesses](../results/round23_ac_disproof_rose.json), [independent branch replay](../experiments/round23_ac_disproof_rose.py).

For each such prefix, **every nonempty signed continuation** passes the unrestricted binary test, including full-depth splitting. From a rose one can keep the coordinate basis by making the generator matching the next letter its receiver. The corresponding split branch still contains that basis. The terminal primitive and envelope tests therefore pass. This explains why refining the first two blocks changes the outcome while adding further binary splits after the prefix cannot. These are witnesses for containing subgroups only.

## Eight-conjugation census

With Nielsen operations allowed at every gap, 280 of the 65,536 schedules pass the complete binary test. Their final letters run independently over all four signs and axes after exactly 70 distinct seven-letter prefixes. All 280 pass a mod-4 split at the first block and fail mod-4 splits at the first two blocks. There are no remaining eight-letter schedules. Allowing products at every gap covers every path with eight conjugations, so no additional mask computation is needed for this conclusion. [All signed words and first binary exclusions](../results/round23_ac_disproof_eight.json), [all 280 mod-4 classifications](../results/round23_ac_disproof_eight_mod4.json).

| First excluding binary depth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Eight letters | 3,264 | 5,442 | 12,914 | 16,992 | 17,064 | 7,350 | 2,138 | 92 | 280 |

A native two-sheet graph construction and an independent word-bouquet Schreier implementation ran on every signed word, without identifying any signs. Their full receipts agree byte for byte. At the integral test the primary discards signed edges between distinct strongly connected components, since a positive word with a fixed vertex lies entirely in one component. The verifier peels directed sources and sinks before saturating dense partial maps. The primary also drops a contained child if a based label-preserving map certifies containment in another child. All suffix tests are monotone under this inclusion. [Primary engine](../experiments/round23_ac_disproof_engine.cpp), [independent engine](../experiments/round23_ac_disproof_schreier.cpp), [sharded driver](../experiments/round23_ac_disproof_singletons.py).

### Sign equivalence for unrestricted schedules

Split the signed schedule into maximal consecutive runs on one axis. In every run except the last, only the number of positive letters matters. In the last run all sign choices are equivalent. This holds both for actual paths with unrestricted Nielsen intervals and for the singleton-block tests, including the first excluding split depth.

For one step on the same input pair, reversing the letter from positive to negative and switching the receiving row multiplies the old output by a simultaneous conjugation by the inverse letter. Such a simultaneous conjugation commutes with subsequent moves on this axis and with Nielsen changes. The shifts telescope to zero when two runs have the same positive count. A terminal shift preserves the property of being a basis. The graph argument swaps the two row-line assignments at the reversed letter. Ambient abelian line kernels are invariant under conjugation, and a conjugation permutes the family of cyclic-subgroup preimages in the nonabelian quotient. The intermediate groups at the prefinal primitive test differ at most by common conjugation, preserving their cyclic primitive classes.

This produces 792, 2,704, 9,232 and 31,520 classes at lengths six through nine. At the first three lengths, every independently computed raw unrestricted depth was constant on its class. The nine-letter native runs choose different representatives, alternating opposite signs wherever possible in one implementation and sorting negative signs first in the other. [Raw sign audit](../results/round23_ac_disproof_signs.json), [canonical representatives](../experiments/round23_ac_disproof_signs.py), [alternative representatives and expansion](../experiments/round23_ac_disproof_classes.py).

## Nine-conjugation census

The two independent full-depth binary scans leave 5,104 of 262,144 signed schedules, in 746 of 31,520 sign classes. These represent 1,354 distinct eight-letter prefixes: 1,198 permit all four final letters and 156 permit just the two signs on one final axis. Among the binary survivors, 104 have only one `y`-axis conjugation and are excluded by the separate unbounded axis theorem below. The two expanded receipts agree byte for byte. [All signed nine-letter binary records](../results/round23_ac_disproof_nine.json).

| First binary exclusion | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Signed words | 6,400 | 9,254 | 20,878 | 35,346 | 61,998 | 64,820 | 38,470 | 17,970 | 1,904 | 5,104 |
| Sign classes | 117 | 478 | 1,876 | 4,508 | 7,686 | 8,568 | 5,505 | 1,865 | 171 | 746 |

The full three-mod-4 scan leaves **1,460 signed schedules in 137 classes**. Each passed the integral primitive-pair test and final rose test on at least one branch with mod 4 at the first three transports and binary at every later transport. All 609 other binary-positive classes fail. In the table, each row gives results for its own domain. The two placement rows use the binary and three-mod-4 survivors, respectively. The order-32 and four-mod-4 samples were selected computationally, so their pass rates should not be extrapolated. Several larger order-32 runs reached their per-job memory cutoffs. The published domains contain only classes on which both implementations returned an outcome.

| Additional necessary test | Signed examined | Signed excluded | Signed pass | Classes examined | Classes excluded | Classes pass |
|---|---:|---:|---:|---:|---:|---:|
| [Three initial mod-4 splits](../results/round23_ac_disproof_nine_mod4.json) | 5,104 | 3,644 | 1,460 | 746 | 609 | 137 |
| [Exact final placement, binary](../results/round23_ac_disproof_nine_placement.json) | 5,104 | 114 | 4,990 | 746 | 20 | 726 |
| [Exact final placement, three mod-4 splits](../results/round23_ac_disproof_nine_placed_mod4.json) | 1,460 | 52 | 1,408 | 137 | 6 | 131 |
| [Order 32 at positions 1–2, mod 4 at 3](../results/round23_ac_disproof_nine_central.json) | 418 | 244 | 174 | 38 | 20 | 18 |
| [Order 32 at positions 1–3](../results/round23_ac_disproof_nine_central3.json) | 48 | 24 | 24 | 6 | 3 | 3 |
| [Four initial mod-4 splits](../results/round23_ac_disproof_nine_four.json) | 62 | 50 | 12 | 7 | 5 | 2 |

After intersecting the verified unconditional exclusions with the two-axis and terminal-run restrictions, **1,078 signed schedules in 103 classes remain**. The incidence receipt lists every canonical representative and its multiplicity. For each filter it reports how many remaining words passed and how many lie outside its examined domain. An unexamined class is retained. Product budgets and bounds on the lengths of generators play no part in this count. No surviving envelope supplies a path. [Exact intersection and multiplicities](../results/round23_ac_disproof_incidence.json).

### Short generating pairs at axis changes

For a rank-two row subgroup $H$ let $\lambda(H)$ be the minimum, over all generating pairs of $H$, of the longer freely reduced ambient word length. In the nine-letter census **all 5,104 binary-positive schedules fail** if every change of conjugating axis is required to have $\lambda(H)\le16$. Both length implementations have finished on the full binary-positive domain. [Per-schedule results](../results/round23_ac_disproof_nine_length16.json).

At a change of axis the subgroup is constant across the intervening Nielsen interval. Given a containing group $K$, replace it there by the subgroup generated by the based loops of length at most $L$. This still contains $H$ if $\lambda(H)\le L$. The literal starting rows have length at most seven. No restriction is imposed at an internal step of a same-axis run or in the middle of a Nielsen interval. The sign-equivalence proof applies because the compensating shifts have canceled at every tested internal boundary.

In a shortest-path tree of $K$, write $d(v)$ for distance from the base. Every edge $v\to w$ on a based loop of length at most $L$ satisfies $d(v)+1+d(w)\le L$. Conversely each nontree edge with that inequality gives a fundamental loop of length at most $L$. Those loops generate the subgroup of all short loops by the usual spanning-tree decomposition. The primary keeps the qualifying edges and removes nonbase leaves. The verifier uses the reverse edge order for its tree and refolds the qualifying fundamental words. Both take three initial mod-4 splits and a fully binary suffix. They accept the proper-subgroup control, whose strict ledger has peak total length eight. [Length census](../experiments/round23_ac_disproof_length.py), [short-loop graph](../experiments/round23_ac_disproof_short.hpp), [independent chord implementation](../experiments/round23_ac_disproof_length_audit.hpp).

Requiring two short loops with determinant $\pm1$ at every switch strengthens the same calculation. For each input the programs find the first passing threshold between 7 and 20, or exclude every threshold through 20. The signed histogram is 120 at 18, 64 at 19, 352 at 20 and 4,568 above 20. No schedule passes below 18. Thus any nine-conjugation path must have a switch with $\lambda(H)\ge18$. A generating pair of the actual row subgroup has unimodular ambient exponents because it is related to the two actual rows by Nielsen moves. The first implementation walks the length-bounded abelian cover of the based graph and the second joins two half-paths at a common vertex, subtracting their exponent vectors. [All 5,104 thresholds](../results/round23_ac_disproof_nine_length20.json).

The lower bound increases to **$\lambda(H)\ge19$ at some switch on every nine-conjugation path** by enumerating short generating pairs at sparse switches. Among the 536 words that pass the preceding length-20 test, the new first-pass counts are 120 at 19, 352 at 20, and 64 above 20. At a switch, list the freely reduced based words of length at most $L$ with coprime exponent coordinates, identifying inverses. If there are at most 24, replace the envelope by the disjunction of the subgroups actually generated by two listed words of determinant $\pm1$. Every true subgroup with $\lambda(H)\le L$ is among them. If the list is larger, retain the short-loop envelope. At an exact candidate the earlier primitive and rose exclusions can be imposed directly. This scan used the absence of any primitive through five and of simultaneous unimodular primitive classes through seven. The two implementations enumerate loops by a pruned depth-first walk and by joining half-paths of equal or adjacent lengths. [Short-pair thresholds](../results/round23_ac_disproof_nine_smallpairs20.json), [primary enumeration](../experiments/round23_ac_disproof_short_pairs.hpp), [independent half-paths](../experiments/round23_ac_disproof_short_pairs_audit.hpp).

A further test compares consecutive exact candidates across a run on $t$. The subgroups enlarged by $t$ must agree. For a single transport $c$ between $H$ and $G$, put $U=H\cap G$ and $V=H\cap c^{-1}Gc$. A true marking requires both factors nontrivial, $\langle U,V\rangle=H$ and $\langle U,cVc^{-1}\rangle=G$. For longer runs the unsplit reverse envelope from $G$ must contain $H$. The two implementations use shifted-basepoint intersections and intersections of separately conjugated graph bases. All 472 words surviving the sparse-pair threshold still pass at the same bound in this comparison. [Linked-switch thresholds](../results/round23_ac_disproof_nine_linked20.json), [based intersection](../experiments/round23_ac_disproof_phase_link.hpp), [word-bouquet audit](../experiments/round23_ac_disproof_phase_link_audit.hpp).

### When a nine-letter path must multiply rows

**Any nine-conjugation path to a basis needs a row multiplication before its third conjugation.** This includes the interval before the first conjugation. The following counts use the exact literal input and forbid products through the indicated conjugation. At the handoff the subsequent Nielsen interval is unrestricted. The envelope test uses mod 4 on any of the first three positions that remain, then binary splits throughout.

| Product-free through conjugation | Signed inputs | Excluded here | Remaining |
|---:|---:|---:|---:|
| 1 | 5,104 | 4,814 | 290 |
| 2 | 290 | 146 | 144 |
| 3 | 144 | 144 | 0 |

Both exact-prefix implementations try both receivers. One normalizes the signs and order of the two rows, the other carries all ordered and inverted variants and folds the resulting words separately. Interchanging row labels is bookkeeping because either receiver is eligible. A sign change within a run interchanges receivers and shifts the two rows by the same conjugation without changing the number or timing of products. At a handoff in the interior of such a run, the shift commutes through the rest of the run. This justifies using opposite representatives in the two implementations. A passing longer exact prefix must pass each shorter one by containment. [First conjugation](../results/round23_ac_disproof_nine_initial1.json), [second](../results/round23_ac_disproof_nine_initial2.json), [third](../results/round23_ac_disproof_nine_initial3.json), [literal marking enumeration](../experiments/round23_ac_disproof_initial.py).

Allowing one product before the third conjugation leaves 240 of the 5,104 schedules. All 240 fail when the same product budget runs through the fourth conjugation. Thus **at least two row multiplications precede the fourth conjugation on any nine-conjugation path**. For positive budgets the first implementation expands both sides and signs of a product, while the second expands a single right product on every ordered, signed version of a pair. Each starts the suffix from the actual based subgroup of that candidate marking. [One-product prefix of length three](../results/round23_ac_disproof_nine_budget1_prefix3.json), [prefix of length four](../results/round23_ac_disproof_nine_budget1_prefix4.json).

With a total budget of two products before the third conjugation the same 240 words remain and all require just one product for that prefix test. All 240 fail with two products permitted through the fourth conjugation. In consequence a nine-conjugation path requires **at least three products before conjugation four** as well as a later product between conjugations eight and nine. [Two products through three conjugations](../results/round23_ac_disproof_nine_budget2_prefix3.json), [through four](../results/round23_ac_disproof_nine_budget2_prefix4.json).

### How many internal gaps must contain products?

**Every nine-conjugation path to a basis has row multiplications in at least six of its eight internal gaps.** Its last gap must be occupied by the simultaneous-primitivity theorem below. We tested every five-gap mask that includes that gap on every three-mod-4-positive signed word. A marking with fewer occupied gaps is covered by adding permitted gaps to its mask. Multiplications before the first conjugation and after the last are unrestricted. The computation keeps each individual signed word and its mask.

| Permitted internal gaps | Signed words tested | Masks per word | Cases | Exclude at binary split depths 0, 1, 2, … | Pass |
|---:|---:|---:|---:|---|---:|
| [3](../results/round23_ac_disproof_nine_gaps3.json) | 1,460 | 21 | 30,660 | 27,522, 3,138 | 0 |
| [4](../results/round23_ac_disproof_nine_gaps4.json) | 1,460 | 35 | 51,100 | 15,466, 26,926, 8,656, 52 | 0 |
| [5](../results/round23_ac_disproof_nine_gaps5.json) | 1,460 | 35 | 51,100 | 1,158, 10,658, 27,796, 10,616, 872 | 0 |
| [6](../results/round23_ac_disproof_nine_gaps6.json) | 1,460 | 21 | 30,660 | 48, 844, 3,094, 14,082, 10,612, 1,770 | 210 |

The two engines fold transported parity covers and independently enumerate receiver choices. At five gaps the native block-folding implementation and the signed Schreier implementation agree on every first excluding depth. The Python graph engine provides an additional cross-check on completed words. All accept the proper-subgroup control. [Block-folding engine](../experiments/round23_ac_disproof_gap_blocks.hpp), [mask driver](../experiments/round23_ac_disproof_nine_gaps.py).

On a fixed sample of 12 six-gap word/mask pairs that pass binary, 12 still pass mod 4 at the first block and binary throughout the suffix. The independent computation uses the signed Schreier engine with the same profile. [Per-pair classifications](../results/round23_ac_disproof_gap_voltage.json).

For exactly six occupied gaps we can transfer exclusions between sign-equivalent words **at the same mask**. On reversing one letter and exchanging its receiver, the resulting ordered marking differs by simultaneous conjugation on the current axis. It passes through all Nielsen moves and conjugations on this axis. The accumulated shifts cancel at every run boundary when the sign counts agree. A shift after the last run preserves the property of being a basis. This construction preserves every multiplication time.

Intersecting the unconditional filters above with all such transferred mask exclusions leaves **2 signed schedules, 1 classes and 2 signed schedule–mask pairs** at exactly six occupied gaps. The raw six-gap scan used here is complete, covering 1,460 of 1,460 words. Unexamined rows impose no restriction. The incidence receipt identifies each surviving class and all of its remaining masks. [Six-gap intersection](../results/round23_ac_disproof_incidence.json).

**Every nine-conjugation path needs at least seven row multiplications in total.** Seven or more occupied gaps already give seven products. Every remaining candidate at exactly six occupied gaps also fails the literal first-conjugation test with no preparatory product, so one more product is required before the first conjugation. Counting both kinds of move gives at least 16 elementary operations on a nine-conjugation path, before counting inversions. [Preparatory-product exclusions](../results/round23_ac_disproof_nine_initial1.json).

The sole remaining six-gap class consists of `XXYXXXYXy` and `XXYXXXYXY`, both with mask `11111001`. These words also fail the two-product prefix through conjugation three and the switch test at width 20. Any realization of either word with six occupied gaps would require at least three products before conjugation three and a switch with $\lambda(H)\ge21$. [Prefix budget](../results/round23_ac_disproof_nine_budget2_prefix3.json), [Switch widths](../results/round23_ac_disproof_nine_length20.json).

| Exact occupancy mask | Remaining signed schedules | Remaining sign classes |
|---|---:|---:|
| `11111001` | 2 | 1 |

A schedule can contribute to several rows. In each mask the leftmost bit is the gap after the first conjugation.

### Replayed prefixes that survive the suffix obstruction

The schedule `XyYXYxXyY` admits a three-conjugation prefix from the literal starting pair whose exact endpoint still passes the remaining binary splits. The ledger uses three products and ends at `(xxxYYYY, yxxxYYYYxxxYYYYxYXyyyXX)`. Its successive based subgroup cores have 10, 12, 14 and 26 vertices. There is no cancellation on a receiver within a product-free interval. Starting from this last **actual subgroup**, a binary branch on the remaining letters has 97, 368, 1,348, 2,421 and 1 vertices, reaching the rose at the eighth position of the schedule. Thus replacing the first three envelopes by exact marked prefixes, then passing only their subgroup to the same binary suffix test, cannot exclude this schedule.

For the same word, a two-conjugation prefix with one preparatory product ends at `(xxxYYYY, yyxYXyyyXXY)`. Starting there, one mod-4 and successive binary splits reach the rose on the eighth transport. For `xXXXYXXyY`, even an initial literal transport with no preparatory product permits a branch to pass the remaining two mod-4 splits and binary suffix. The strict prefix ledgers are replayed by both repository interpreters. The suffixes are containing-subgroup traces checked by independent sheet constructions, with a further small-graph Schreier-word check. None of these traces gives an AC continuation from its handoff. [Strict prefixes](../certificates/round23_ac_disproof_prefix_ledgers.json), [endpoints and checked branches](../results/round23_ac_disproof_nine_prefixes.json), [replay driver](../experiments/round23_ac_disproof_prefixes.py).

For three of the exact prefix markings, a stronger suffix test excludes the marking. On the two-transport endpoints of `xXXXYXXyY` and `XyYXYxXyY`, the remaining binary suffix passes with up to two leading mod-4 positions and fails at three. On the three-transport endpoint of `XyYXYxXyY`, a single leading mod-4 position suffices. These results constrain the individual marked prefixes and leave other prefixes of each schedule open. [Exact root profiles](../results/round23_ac_disproof_root_profiles.json).

## Order-32 refinements at nine conjugations

The canonical word `XXYxXXyXy` passes three initial mod-4 splits with a fully binary suffix. Upgrading its first two blocks to an order-32 quotient, keeping mod 4 on the third and binary afterwards, excludes it. The independent check used the representative `XXYXXxyXY`. The class consists of six words, formed by permuting `xXX` in the middle run and taking either sign in the final run. [Order-32 classifications, including these six exclusions](../results/round23_ac_disproof_nine_central.json), [fixed domain](../certificates/round23_ac_disproof_central_domain.txt).

Write the elements of the finite quotient as $(a,b,c)$ with the first two entries modulo four and the last modulo two. The product adds coordinates and adds $ab'$ to the last entry. Send the ambient generators to $(1,0,0)$ and $(0,1,0)$. Each row with primitive slope has image of order four, and belongs to the preimage of the cyclic subgroup it generates. There are four such subgroups over each of the three nonzero parities. Their right-coset graphs have eight sheets. The primary calculation follows the matching mod-4 and mod-2 projected branches throughout the suffix. Both projections preserve containment.

The independent construction starts with each two-sheet ambient parity kernel $L$, a free group of rank three. Use its three spanning-tree chords as coordinates in $H_1(L,\mathbf F_2)$. A row of the chosen nonzero parity gives four possible vectors. For each vector take the inverse image of its span. These give the same eight-sheet covers. Indeed the image of $L$ in the order-32 group is abelian of order 16, since two collinear parities have zero commutator. Its subgroup of squares has order two and is generated by the square of any row of the chosen parity. The quotient by squares has order eight, hence is exactly the mod-two homology of $L$. A row's cyclic subgroup is the inverse image of its line there. The two methods accept the proper-subgroup control with the same voltage profile. [Coset and two-sheet calculations](../experiments/round23_ac_disproof_lifts.py).

### Earliest rose after three mod-4 splits

The mixed construction can first reach the rose after **eight** transports if primitive incidence is required only before the final transport of the eventual schedule. One explicit prefix is `XXYxXXXY`. Its successive vertex counts are 75, 530, 4,232, 15,723, 45,950, 119,713, 278,115 and 1. From that point every nonempty signed continuation passes the same three-mod-4-then-binary test. Earlier arrival would give a passing eight-letter schedule by appending letters at the rose, contrary to the full eight-letter census even with just two initial mod-4 splits.

A second trace for `XXYxXXyxX` first reaches the rose on its ninth transport. Its prefinal graph has 843,207 vertices and passes the integral incidence check. The examples record each of the two slope forms at every transport. An independent explicit sheet construction replays the vertex counts, the first arrival at the rose and the prefinal incidence test where applicable. A separate Schreier-word fold also checks the small initial graphs. These are containing-subgroup witnesses. [Two explicit traces](../results/round23_ac_disproof_nine_witnesses.json), [trace generation and replay](../experiments/round23_ac_disproof_witnesses.py).

The arrival at depth eight persists even with **order 32 at each of the first three transports**. For `XyYXYxXyY`, the verified successive sizes are 155, 2,474, 37,259, 148,877, 535,816, 1,935,162, 3,394,742 and 1. The certificate specifies both cyclic subgroups at every split. The matrix-coordinate calculation generates the graph sizes, and the intrinsic parity-kernel construction independently replays them. Together with the eight-conjugation exclusion, depth eight is sharp for reaching the rose in this stronger construction. [Branch assignments](../certificates/round23_ac_disproof_central_branch.json), [checked trace](../results/round23_ac_disproof_central_branch.json).

## Proof of containment

Split the schedule into blocks at the permitted gaps. Commute inversions past conjugation within a block and prepend each new letter to the transport word of its receiver. Enumerate every receiver choice. Interchanging the two transport words just interchanges the two independently assigned row lines. A cancellation within one transport would save at least two conjugations and give a path already excluded by the preceding bound. At each of lengths six through nine the shorter length is excluded before applying this pruning. [Block argument](round-19-ac-disproof.md#products-between-conjugations), [previous lower bound](round-22-ac-disproof.md).

The ambient exponent matrix of the actual rows is always unimodular. If the rows belong to a based envelope $K$, their parities therefore lie on distinct lines $L,M$ in the ambient binary plane. Intersect $K$ separately with the inverse images of these lines under exponent parity. Transport the two intersections by the two block words and fold their join. One of the six ordered line choices contains the transported pair. A permitted Nielsen interval preserves the subgroup of the pair. Induction carries the containment through any prescribed number of splits. After the chosen split depth, use $K$ itself on both sides. Testing an unsplit suffix first permits early rejection by inclusion.

Immediately before the *final block*, both rows must already be ambient primitive and their exponent determinant must have absolute value one. Indeed, the block transports and possibly inverts each row, and its output must generate the ambient group before the final Nielsen interval. This works for final blocks of any length, including masks ending in zero. Apply the Round 22 fixed-vertex parity test and its simultaneous integral slope test to the input envelope. The latter saturates positive Nielsen basis substitutions on each signed alphabet. It allows the two fixed vertices to differ. Finally require the join after the two final transports to be the based rose. If the split depth reaches the final block, separate the rows there as well. Absence of a branch is an obstruction with no word-length cutoff. A passing branch records necessary conditions only. [Integral slope argument](round-22-ac-disproof.md#necessary-tests-before-and-after-the-fifth-letter).

### The mod-4 refinement

Each actual row slope is a primitive vector modulo 4. Its span is the kernel of a surjective linear form on the ambient exponent plane over the integers modulo 4. Enumerate primitive forms up to multiplication by a unit. There are six kernels. Two slopes with unit determinant have perpendicular forms with unit determinant, so the ordered row assignment ranges over all 24 such pairs of kernels. For each form $(a,b)$ take a four-sheet cover of the current envelope. Traversing $x$ adds $a$ to the sheet and traversing $y$ adds $b$, modulo 4. Root the cover at sheet zero of the old base. Joining the transported kernels therefore retains the actual rows in at least one branch. Reduction modulo two supplies a binary upper envelope for pruning. Beyond the mod-4 prefix, take the full binary suffix test on the refined branch. This refines subgroup membership itself and retains the integral slope test before the final block. [Voltage covers](../experiments/round23_ac_disproof_voltage.py), [modular driver](../experiments/round23_ac_disproof_refine.py).

### A nonabelian check on the same 24 schedules

A second refinement uses the order-eight dihedral quotient represented by upper unitriangular $3$-by-$3$ matrices over the binary field. Send $x$ and $y$ to the elementary transvections in positions $(1,2)$ and $(2,3)$. For an actual row of nonzero parity, enumerate the cyclic subgroups generated by all lifts of that parity. The actual row belongs to the preimage of its own cyclic subgroup. Retain ordered pairs with independent abelian projections. These covers distinguish the two reflection subgroups over a reflection parity, information absent from the binary line test.

Apply this split to the initial blocks and binary splits thereafter. All 24 schedules pass one dihedral split and fail at two. The primary calculation forms the permutation cover on right cosets $Cg$ of each cyclic subgroup $C$. The independent calculation uses a transversal of the orbit of $C$ under a spanning-tree basis for the current envelope and folds the resulting Schreier words. Both computations accept the proper-subgroup control. This gives a second obstruction on the residual family with a different finite quotient. [Dihedral receipt](../results/round23_ac_disproof_seven_dihedral.json), [coset-cover engine](../experiments/round23_ac_disproof_engine.cpp).

## Independent check

The primary program uses two-sheet covers and sparse partial word maps. The verifier partitions the letter positions independently, constructs kernel generators by Schreier rewriting and folds transported words. It uses dense maps with a missing-vertex sentinel and opposite composition order. It checks the full set of signed words, every mask and the first excluding depth independently. Both programs accept full-depth splitting of the proper-subgroup control with initial rows `(xxyyX,y)` and schedule `xyXyX`. Its elementary ledger and two strict replays are recorded in Round 22. The primary also checks a rose control at all six-letter depths. [Primary computation](../experiments/round23_ac_disproof_census.py), [independent verifier](../experiments/round23_ac_disproof_verify.py), [control ledger](../results/round22_ac_disproof_incidence.json).

For seven letters a second implementation builds word bouquets from coset representatives of each kernel and tests the two dense word maps in reverse composition order. It independently computes every one of the 1,048,576 binary classifications, plus the first mod-4 exclusion for each of the 24 survivors. Its binary results agree at every depth recorded in the receipt. The modular driver also accepts the proper-subgroup control through five consecutive mod-4 covers. [Word-based implementation](../experiments/round23_ac_disproof_schreier.cpp), [complete audit](../experiments/round23_ac_disproof_audit.py).

### Exact placement of a final basis inside an envelope

For a last transport by $c$, the final-envelope condition admits an exact replacement for the question it asks of a given based subgroup $K$. Is there a pair of elements in $K$ such that conjugating one by $c$ produces an ambient basis? The candidate elements need not generate $K$. This distinction matters when $K$ strictly contains the actual row subgroup.

Up to individually inverting and ordering columns and choosing signs for the ambient alphabet, a unimodular pair of slopes is a nonnegative unimodular matrix. The two nonnegative columns are comparable coordinatewise except at the initial axes, so successive Euclidean column subtractions reduce them to the axes. Reversing the subtractions gives a positive basis pair $(u,v)$. Any basis with that oriented exponent matrix is a **common conjugate** of $(u,v)$, by $\operatorname{Out}(F_2)=GL(2,\mathbb Z)$. Hence one needs a word $g$ for which $u$ fixes the coset $Kg$ and $v$ fixes $Kc^{-1}g$, allowing exchange of the two words. [Earlier use of the rank-two marking identity](round-22-ak3.md).

Compute the component of $(K,Kc^{-1})$ under simultaneous right reading in the two coset graphs. Both endpoints of a cyclically reduced nontrivial loop lie in the finite core. A reduced common path between core vertices stays there. When the initial second point lies outside the core, its unique way back is a single $c$ edge. This gives a finite decision without a bound on $g$ or on either primitive word. Unlike independent fixed-vertex tests, the two fixed vertices must both occur in a reachable pair. One implementation traverses unordered pairs in a core augmented by the missing edge. The other uses ordered pairs and forces the exterior return before searching the original core. The independent positive controls are 100 generated basis markings with literal conjugation undone on one row. The proper input `(xy,Xyx)` passes for a final $x$. The 24 seven-letter and all 280 eight-letter binary survivors still pass this exact endpoint test. [Seven-letter placement](../results/round23_ac_disproof_seven_placement.json), [eight-letter placement](../results/round23_ac_disproof_eight_placement.json), [controls and driver](../experiments/round23_ac_disproof_placement.py), [general two-core test](../experiments/round23_ac_disproof_last_basis.py).

## Conjugations before simultaneous primitivity

**Theorem.** Starting at the literal pair, at least **eight single-generator conjugations** must precede any marking whose two rows are individually ambient primitive. Every path to a basis has a multiplication after at least eight conjugations. In a nine-conjugation path a multiplication is required strictly between conjugations eight and nine, since the final conjugation itself preserves both primitive classes. This allows arbitrarily many multiplications and inversions throughout.

Here the test stops after the prefix and asks only for two cyclic primitive classes with determinant of absolute value one in the same envelope. There is no final transport or final-join requirement. Once this incidence holds, any further sequence of transports can retain it: choose based representatives of the two primitive classes and transport one at each step. Their primitivity and determinant persist, and one split branch contains them. Therefore exclusion at a given length also rules out all shorter prefixes. An inversion or a conjugation cannot first make two individual rows primitive, so some multiplication after the stated prefix is necessary.

| Transports | Signed prefixes | Fail full binary | Additional failures, first mod-4 split | Additional failures, first two mod-4 splits | Pass |
|---:|---:|---:|---:|---:|---:|
| 4 | 256 | 256 | 0 | 0 | 0 |
| 5 | 1,024 | 1,024 | 0 | 0 | 0 |
| 6 | 4,096 | 4,090 | 0 | 6 | 0 |
| 7 | 16,384 | 16,314 | 0 | 70 | 0 |

The six binary-positive prefixes are exactly the six earlier rose witnesses. A native partial-map test and an independently folded explicit cover test agree on every signed prefix after expansion from opposite sign representatives. Both accept the proper-subgroup marking from the strict positive control and reject the integral-incidence control generated by `x,yyy`. [Four-letter receipt](../results/round23_ac_disproof_primitive4.json), [five-letter receipt](../results/round23_ac_disproof_primitive5.json), [six-letter receipt](../results/round23_ac_disproof_primitive6.json), [seven-letter receipt](../results/round23_ac_disproof_primitive7.json), [driver](../experiments/round23_ac_disproof_primitive.py).

### First appearance of a single ambient primitive

**At least seven single-generator conjugations are necessary before even the subgroup of the two rows can contain an ambient primitive.** The endpoint test now accepts a fixed vertex for either member of a positive primitive basis substitution. It still splits the two actual source homologies at every transport. A primitive present earlier can persist in the envelope by preserving that element’s line and choosing a complementary line. In the actual rank-two subgroup an ambient primitive element is also primitive there, by the free product decomposition relative to its ambient cyclic free factor.

| Transports | Signed prefixes | Full binary exclusions | First mod-4 exclusions | Second mod-4 exclusions | Pass |
|---:|---:|---:|---:|---:|---:|
| 4 | 256 | 256 | 0 | 0 | 0 |
| 5 | 1,024 | 1,020 | 0 | 4 | 0 |
| 6 | 4,096 | 4,018 | 10 | 20 | 48 |

The two endpoint programs accept `x,yyy` for single primitivity and reject it for simultaneous unimodular primitivity. [Four transports](../results/round23_ac_disproof_oneprimitive4.json), [five](../results/round23_ac_disproof_oneprimitive5.json), [six](../results/round23_ac_disproof_oneprimitive6.json).

Among the 48 six-letter prefixes left by the first two mod-4 steps, a third mod-4 step excludes four and a fourth excludes another 40. The remaining four are `XXXY` followed by any two signed $x$-axis letters. All fail the profile with order 32 at the first two steps, mod 4 at the third, and binary thereafter. The two implementations agree on each word and its first failure in both refinements. Thus any first primitive **row** must also appear by a multiplication after at least seven conjugations. [Four-mod-4 census](../results/round23_ac_disproof_oneprimitive6_four.json), [four final exclusions](../results/round23_ac_disproof_oneprimitive6_final.json).

The same endpoint census at seven transports gives 15,590 binary exclusions, then 78 and 134 additional exclusions at the first and second mod-4 positions. The remaining 582 signed prefixes pass the containing-subgroup test. [Seven-transport single-primitive census](../results/round23_ac_disproof_oneprimitive7.json).

### An arbitrarily long terminal run

Fix the final axis $z$. During a terminal run using only $z,Z$ and Nielsen moves, $\langle H,z\rangle$ is constant for the actual row subgroup $H$. It must be the ambient group at entry to that run. For each signed prefix and each choice of $z$ the two programs adjoin $z$ to the final envelope and fold. The last character in these receipts tags the axis and costs no conjugation. Permutations of signs in the last prefix run preserve this test when the tag is the same axis. When it is the other axis, only equal positive counts are identified.

| Transports before an unrestricted terminal run | Prefix/axis choices | Binary failures | Further mod-4 failures | Pass |
|---:|---:|---:|---:|---:|
| 3 | 128 | 127 | 0 | 1 |
| 4 | 512 | 500 | 0 | 12 |
| 5 | 2,048 | 1,946 | 2 | 100 |

The only three-letter exception to this test is `XXX` followed by a terminal $y$-axis run. A shorter successful prefix could be padded on the terminal axis with additional transports preserving $\langle H,z\rangle$ and admitting matching line assignments. Equivalently, if the actual continuation is shorter than the proposed padding, the existing nine-letter theorem excludes it. The exception passes three mod-4 splits. Replacing the first by the order-32 quotient and keeping mod 4 on the next two excludes it in both implementations. **Every path to a basis must therefore have at least four conjugations before its final run on a single axis**, regardless of the length of that run or its Nielsen intervals. [Mod-4 exception](../results/round23_ac_disproof_tail3_extra0.json), [independent order-32 exclusion](../results/round23_ac_disproof_tail3_extra2.json). [Three-prefix test](../results/round23_ac_disproof_tail3.json), [four](../results/round23_ac_disproof_tail4.json), [five](../results/round23_ac_disproof_tail5.json), [endpoint driver](../experiments/round23_ac_disproof_milestone.py).

At prefix length four the same argument raises the lower bound to **at least five conjugations before the final homogeneous run**. Of the twelve remaining prefix/axis choices, a fourth mod-4 position together with its shorter prefixes excludes two. On the other ten, upgrading the first two positions to order 32 excludes nine. The lone `XXYX` with terminal axis $y$ then fails order 32 on the first three positions with mod 4 on the fourth. [Four-step voltage extension](../results/round23_ac_disproof_tail4_four0.json), [first order-32 positions](../results/round23_ac_disproof_tail4_four2.json), [last exceptional prefix](../results/round23_ac_disproof_tail4_four3.json).

At prefix length five the 100 surviving choices decrease to 82 with four initial mod-4 positions, then to 41 by upgrading the first two to order 32 and to **20** by upgrading the third. These 20 pass the terminal subgroup test only. The prefix-six two-mod-4 computation tests all 8,192 signed prefix/axis choices and leaves 741. [Five-prefix four-mod-4 test](../results/round23_ac_disproof_tail5_four0.json), [first two order-32 positions](../results/round23_ac_disproof_tail5_four2.json), [third](../results/round23_ac_disproof_tail5_four3.json), [six-prefix baseline](../results/round23_ac_disproof_tail6.json).

## Unbounded runs along one axis

**Proposition.** During any initial segment in which all conjugating letters lie in $a,A$ for one fixed axis $a=x$ or $y$, the subgroup of the two rows contains no ambient primitive. There is no restriction on the number, signs or placement of these conjugations or on the Nielsen intervals. Moreover, no path to a basis can have all its conjugations on this axis except for a single **positive** letter on the other axis, anywhere in the schedule.

Let $H$ be the literal source subgroup and $B_a=\langle H,a\rangle$. In the displayed spanning-tree bases the integral character $h$ has the following values. Direct evaluation gives $h(a)=1$ and $h(p)=h(b)=0$ on the two relators.

| Axis | Free basis of $B_a$ | Character on that basis | Cover modulus | Cover vertices |
|---|---|---|---:|---:|
| $x$ | `x, YYYY, yxyXY` | $(1,-3,1)$ | 3 | 15 |
| $y$ | `y, xxx, xyxYX` | $(1,4,1)$ | 2 | 8 |

All rows of an initial homogeneous segment remain in the kernel of $h$, hence in the indicated finite cyclic cover $K$ of $B_a$. A chord-voltage cover and an independent fold of the Schreier words $a^i w a^{-(i+h(w)\bmod q)}$ give identical based graphs. The repository’s certified primitive test and a second sparse signed-substitution saturation both find no ambient primitive in either cover. This proves the first assertion for arbitrary run length. [Character covers, primitive audit and controls](../experiments/round23_ac_disproof_axis.py).

For the second assertion, let $c$ be the sole other-axis letter and $v$ its receiving row. After this move the group generated by the two rows **together with $a$** stays constant, since an $a$-conjugation is invertible inside that group. Reaching a basis requires it to be ambient. Enlarging the stationary side to $B_a$ gives the necessary condition $\langle B_a,cvc^{-1}\rangle=F$ with $v\in K$. Both $B_a$ have rank three. An added word that completes such a group must read across a single vertex identification that folds to the rose. An uncovered gap would instead increase rank. The reduced-word completion automaton finds no completing word for $(a,c)=(x,y)$ or $(y,x)$. An independent calculation explores the based component of $B_a$ times the conjugated donor graph: a completion occurs exactly when two vertices over the same donor vertex project to a rose-producing pair in $B_a$. The paths to those vertices give the two factors of the completing word. Both checks accept the inverse-letter controls, giving `xyyyX` for $(x,Y)$ and `yxxY` for $(y,X)$. These control words complete the enlarged subgroup; neither gives an AC path. [Uniform-run receipt](../results/round23_ac_disproof_axis.json), [single-word completion argument](round-11-three-conjugations.md).

### The receiving row for a lone inverse letter

The inverse orientation first reduces to a single intrinsic primitive class. Denote the three displayed basis words of $B_a$ by $(t,s,r)$ in table order. If a path uses precisely one other-axis conjugation, by the inverse letter $c$, its receiving row immediately before that move must be conjugate **inside $\langle s,r\rangle$** to the following word or its inverse.

| Repeated axis | Lone letter | Required intrinsic class | Ambient cyclic representative up to inversion |
|---|---|---|---|
| $x$ | `Y` | $r^3s$ | `xyyyXYYYY` |
| $y$ | `X` | $r^{-4}s$ | `yxxxxYXXX` |

To see this, first enlarge the donor to $B=B_a$. In the based product of the graphs of $B$ and $cBc^{-1}$, choose tree paths to all reachable vertex pairs. Paths to any one vertex differ by a based loop of the product. A single-word completion across a rose-producing vertex identification therefore puts the donor in a finite union of double cosets $J d J$, where $J=B\cap c^{-1}Bc$ in donor coordinates. For $(x,Y)$ the product gives $J=\langle s,r^4\rangle$ and representatives $r^{\pm1},r^{\pm3}$. For $(y,X)$ it gives $J=\langle s,r^3\rangle$ and representatives $r^{\pm1},r^{\pm2}$. In particular every possible donor $v$ lies in $\langle s,r\rangle$. A second automaton checks that the regular language of reduced completions has empty intersection with the complement of $c\langle s,r\rangle c^{-1}$, including a positive control for each forward-letter orientation. [Double cosets and language audit](../experiments/round23_ac_disproof_donor.py).

The initial triple $(t,p,b)$ generates $B$ of rank three and is a free basis. Every Nielsen move on the two rows, and conjugation of either by $t^{\pm1}$, preserves that property. Killing $t$ now projects the two rows to a basis of the free group on $s,r$. In that quotient the receiving word $v$ is unchanged. Its two intrinsic exponents are therefore coprime, and its character is zero. In table order their only possibilities up to sign are $(1,3)$ and $(1,-4)$. The rank-two primitive slope classification proves the stated conjugacy restriction.

Both required classes can actually occur after homogeneous prefixes of literal AK(3). The receipt contains elementary ledgers to $r^3s$ and $r^{-4}s$ in the first row, with both strict replays. For each control the ensuing inverse-letter transport completes the enlarged $B_a$ to the rose, while adjoining the axis to the **actual** transported pair still gives a proper subgroup. Thus the class restriction alone cannot eliminate the inverse-letter cases. [Ledgers, exact endpoints and subgroup checks](../results/round23_ac_disproof_donor.json).

### Excluding a single transport by any power on the other axis

**Theorem.** Fix either generator $t$ and denote the other by $z$. Allow arbitrary Nielsen moves and arbitrarily many conjugations by $t^{\pm1}$ throughout. Even one additional move conjugating a row by **any** $z^j$, $j\in\mathbb Z$, cannot give a free basis from literal AK(3). In particular an ordinary path needs **at least two conjugations on each axis**, with no bound on its total length.

Write $S=z^{ek}$ and $R=tzt^{-1}$, where $(e,k)=(-1,4)$ for $t=x$ and $(+1,3)$ for $t=y$. The previous basis of $B_t$ is $(t,S,zRz^{-1})$. Put $h=-1-ek$, so $h=3$ or $-4$. Before the exceptional move the stationary and receiving rows $u,v$ complete $t$ to a basis of $B_t$. Afterwards $\langle t,u,z^jvz^{-j}\rangle$ must be ambient.

Since $z^k\in B_t$ normalizes the character kernel, the enlarged single-word completion test depends only on $j\bmod k$. At residue zero all rows stay in $B_t$. At each of the other residues the reduced-word and fiber-product tests leave only residue $-1$. The results for the three nonzero residues at $t=x$ are fail, fail, pass, and those for $t=y$ are fail, pass. [Residue tests](../results/round23_ac_disproof_axis.json).

Write $j=kn-1$ and first consider $w=z^{-1}vz$. The double cosets computed above, now in the free basis $R,S$ of $z^{-1}\langle s,r\rangle z$, use $I=\langle S,R^k\rangle$. Invert $v$ if necessary so that $w$ is conjugate to $W=R^hS$. Inverting a row does not change either required generating group. Its total $R$-exponent is $-1\bmod k$, so $w\in I R^{-1} I$.

In fact **$w=dWd^{-1}$ with $d\in I$**. In any reduced representative of $I R^{-1} I$, every $S^{\pm1}$ occurs at $R$-exponent residue $0$ or $-1$. This follows by reading a product of two $I$-words separated by $R^{-1}$, then freely reducing. Write $w=L R^i S R^{h-i} L^{-1}$ without cancellation, by cyclically reducing $w$. An $S$-letter in $L$ at residue $b$ has a matching inverse letter at residue $b-1$. For $k\ge3$ both residues can be allowed only when $b=0$. Hence $L=d_1R^g$ for some $d_1\in I$: append $R^{-g}$ to close the path in the $k$-cycle with its single $S$-loop at zero. The central $S$ occurs at residue $g+i=0$ or $h\bmod k$. Absorbing a multiple of $R^k$ into $d_1$ leaves $S R^h$ or $R^hS$; these are conjugate by $S\in I$.

The triple $(t,v,b_d)$ is a basis of $B_t$ for $b_d=z d R d^{-1} z^{-1}$, since $(R^h S,R)$ is a basis of the two-generator factor. Both $u$ and $b_d$ therefore complement $\langle t,v\rangle$ by one generator. It follows that
\[
u\in\langle t,v\rangle\, b_d^{\pm1}\,\langle t,v\rangle.
\]
Indeed, use the free basis $(t,v,b_d)$ and strip the initial and final $t,v$ words from $u$. Adjoining the remaining reduced word to the two-loop $t,v$ rose attaches its cyclic reduction on a possibly empty stem. To produce the three-loop rose the stem must be empty and the remaining loop a single $b_d^{\pm1}$.

Take $J$ to be the index-four kernel of the parity map on the free basis $(S,tSt^{-1})$ of $I$. Let $d_0$ represent the coset of $d$ and let $d_1$ represent the coset of $z^{kn}d$. The second coset differs by the first coordinate of the parity plane exactly when $n$ is odd. Form the following based subgroups and word:
\[
 C=\langle t,J,d_1 W d_1^{-1}\rangle,\qquad
 U=\langle t,zJz^{-1},z d_0 W d_0^{-1} z^{-1}\rangle,\qquad
 b=z d_0 R d_0^{-1} z^{-1}.
\]
The actual transported row belongs to $C$ and $u\in U b^{\pm1}U$, by normality of $J$ in $I$. Thus some word in $U b U$ must complete $C$ to the rose; the inverse double coset gives the same test by inversion. This reduces **all** conjugators $d$ and **all** integers $n$ to eight cases per axis.

| Axis | Parity cosets of $d$ | Parities of $n$ | Vertices of $C$ | Vertices of $U$ | Unordered rose-producing vertex pairs in $C$ | Passing cases |
|---|---:|---:|---:|---:|---:|---:|
| $x$ | 4 | 2 | 16 | 24 | 72 | 0 |
| $y$ | 4 | 2 | 12 | 18 | 36 | 0 |

The first program builds a finite automaton for $U b U$. It saturates silent transitions under concatenation and cancellation $c\varepsilon c^{-1}$, then intersects its reduced words with the single-switch language of completers of $C$. The second uses inverse Schreier transversals, a separate union-of-sets fold, and vertex identifications in $C$. It asks directly whether the **identity** occurs in the product of the unreduced double-coset language and the inverse-closed completer language. A worklist closes the identity relation under concatenation and opposite-letter wrapping. These rules recognize precisely the words freely reducing to the identity. Both implementations accept the control $C=\langle x,y^2\rangle$, $U=\langle x\rangle$, $b=xyx^{-1}$. [Sixteen-case receipt](../results/round23_ac_disproof_rare.json), [primary automaton](../experiments/round23_ac_disproof_rare.py), [independent identity-language audit](../experiments/round23_ac_disproof_rare_verify.py).

### A product-free block on the other axis

Allow arbitrary Nielsen intervals and transports by the fixed axis $t$ before and after one block. Within that block allow only row inversions and conjugations by the other axis $z$ or its inverse. Commuting inversions through those transports gives powers $z^i,z^j$ on the two rows. A necessary condition for reaching a basis is that **neither exponent is zero modulo $k$, and at least one is $-1$ modulo $k$**. Here $k=4$ for $t=x$ and $k=3$ for $t=y$. The surviving unordered residue pairs of this obstruction are $(1,3),(2,3),(3,3)$ and $(1,2),(2,2)$ respectively.

For a first sieve, restrict the two pre-block rows to their distinct ambient parity lines in the homogeneous character cover $K$. For each ordered assignment enlarge one transported row to its entire transported subgroup and adjoin $t$. The other transported row must complete this enlarged group to the rose. Test in both directions. The envelopes depend only on the two residues because $z^k$ normalizes the height cover and all three parity kernels in it. The reduced-word switch automaton and the based fiber-product test agree on all assignments. The receipt lists their surviving parity pairs separately for each residue pair.

If $i$ is divisible by $k$, the stationary transported row stays in $B_t$. The earlier single-donor analysis therefore applies to the other row with its power congruent to $-1$. In the notation of the arbitrary-power proof, the stationary double coset is now conjugated by a power of $S$. Its even powers lie in $zJz^{-1}$ and hence in $U$, so just two cases remain. This row also lies in the kernel of the original height character modulo six, since both the original row and its conjugate have height zero. Intersect the stationary completion language with this height cover. None of the 16 cases per axis passes. The independent identity-language check imposes height on the unreduced double-coset path before testing free reduction. Each factor word and the middle word are loops in $B_t$, so their paths lift from every sheet of its height cover. Both programs accept an explicit proper-filter control. [Residues and 32 height cases](../results/round23_ac_disproof_block.json), [implementations and control](../experiments/round23_ac_disproof_block.py).

The case $(1,3)$ for $t=x$ also fails. Enlarge the row of residue one to $yKy^{-1}$ and adjoin $x$. The donor of residue $-1$ must complete this group. The powers $y^4$ belong to the enlarged group because $S$ has height divisible by three. With the same $R,S,W$ as above, the donor intersection in transported coordinates is now $I_1=\langle S,RSR^{-1},R^4\rangle$. The representatives are $R^{\pm1},R^{\pm2},R^{\pm3}$. Thus the normalized donor again has intrinsic form conjugate to $W$. For total $R$-exponent $-1$ modulo four, its reduced $S$-letters occur only at residues $3,0,1$. An independent finite automaton verifies this directly by recognizing the coset with an $R$-cycle of length four, $S$-loops at those three positions, and terminal vertex at residue three.

In a cyclic reduction $L R^i S R^{h-i} L^{-1}$, a mirrored pair from $L$ can consequently start at residue zero or one. Stripping its final $R$-power puts $L$ in $I_1$ times an $R$-power. For the remaining rotation $R^p S R^{h-p}$, the central residue $p$ is $3,0$ or $1$. Its conjugator from $W$ can be taken as $R^{p-h}W^j$ with $j=0,1,2$ respectively. In each case this path closes in the $I_1$ graph with $S$-loops at zero and one. Thus $d$ in $dWd^{-1}$ belongs to $I_1$.

Replace the index-four parity kernel by the index-eight kernel on the three displayed generators of $I_1$. As before there are two parity offsets for the donor power and two for the stationary power. Conjugate the stationary double coset by $yS^m$ and use $yK_{x,6}y^{-1}$ for its height condition. All 32 cases fail in both implementations, using different transversals. The remaining unordered pairs after this refinement are **$(2,3),(3,3)$ for $t=x$ and $(1,2),(2,2)$ for $t=y$**. In particular, if the only two $y$-axis conjugations in an entire path form one such block, both must use $Y$ and they must have different receivers. [Double cosets and 32 exclusions](../results/round23_ac_disproof_block_x.json), [independent language and completion checks](../experiments/round23_ac_disproof_block_x.py).

### A signed count recoverable from a homogeneous endpoint

Let $p,b$ be the two literal relators. During a homogeneous $t$ phase, write the exponent-zero subgroup of $B_t=\langle t,p,b\rangle$ in its Schreier basis $t^ip t^{-i},t^ib t^{-i}$ for $i\in\mathbb Z$. Its abelianization is a module of rank two over $\mathbb Z[T,T^{-1}]$, with multiplication by $T$ induced by conjugation by $t$. Put the two row vectors in the columns of a matrix over that ring. Inversions and products change the determinant only by sign. A $t$ or $t^{-1}$ transport on either row multiplies it by $T$ or $T^{-1}$. The initial matrix is the identity. Consequently the determinant at the endpoint is
\[
\pm T^{n_+-n_-}.
\]
Changing the generating pair of the same rank-two subgroup changes only the sign. **The based subgroup at the switch therefore determines the signed count of all preceding homogeneous transports**, even with unlimited Nielsen operations. In particular a path of $n$ same-sign transports is shortest among homogeneous paths to the same subgroup. The pair $(p,b^2 t b^{-1}t^{-1})$ has the original projected basis after killing $t$, both heights zero, and the original ambient exponent matrix. Its determinant $2-T$ excludes a homogeneous history.

The audit starts with the folded endpoint subgroup, takes a spanning-tree basis, and reads its words as chains of height-indexed oriented chords in the cyclic cover of $B_t$. The exterior product of the two chains is the source exterior product shifted by the signed count, up to an overall sign. Ten controls are elementary ledgers, each replayed by both strict interpreters. The checker derives the degree from the subgroup without using the moves. [Control ledgers and negative examples](../results/round23_ac_disproof_grading.json), [chain calculation](../experiments/round23_ac_disproof_grading.py).

For a finite $t$ run the height indices lie between minus the negative count and the positive count. Over $\mathbf F_2$ the projections of the two rows span a plane in the ordinary homology of the finite free product of these height-indexed factors. Each step chooses two different nonzero vectors of the current plane and shifts one of them one height. The 96 possible planes after `XXX` yield 84 passes when their full preimages are enlarged by adjoining $y$. A chord-voltage computation and a Schreier-generator construction agree on the number and first passing plane. The finer tracked order-32 test above excludes this same terminal configuration. [Plane census](../results/round23_ac_disproof_homogeneous_x3_planes.json), [two constructions](../experiments/round23_ac_disproof_laurent.py).

### Limits of replacing the initial run by a height cover

Another test removes the length of the initial homogeneous run altogether. Retain its character modulo 12 and the fact that its two rows project to a free basis of $B_t/\langle\!\langle t\rangle\!\rangle=F(s,r)$. Its two projected images are reflections in a suitable dihedral action on an odd number of points. Choose the sign character sending both actual ambient parity lines to the nontrivial sign. If $(A,B)$ are the ambient $t,z$ exponents of a height-zero row, the $s,r$ exponents after killing $t$ are $(-A-B,ekA+(1+ek)B)$. Thus the sign character factors through that projection on all actual rows.

The commutator of a generating basis in a free group of rank two is conjugate to the starting commutator or its inverse. For reflections with fixed points $i,j$ their commutator translates by $4(i-j)$ modulo the odd modulus, up to the chosen convention. Intersect each source row’s mod-4 kernel with its point stabilizer and retain only ordered choices satisfying this commutator constraint. One calculation uses Schreier representatives of the product action and the other uses chord voltages. Refolding the joining words independently checks a first-switch rose for each signed orientation.

With modulus three and height twelve, the first transport on the opposite axis already admits a rose for each orientation. Counting distinct child graphs **separately for each ordered mod-4 pair**, there are 24 rose records out of 40 for each of $x,X$, and one out of 46 for each of $y,Y$. All 16 opposite-first signed suffixes of length two pass. A first-step rose also admits every nonempty continuation under the corresponding suffix rules. Thus retaining only this phase overgroup, even with the dihedral correlation, loses information at the very first switch. At the literal source the analogous dihedral fibres for three and five points both preserve the 16 signed words of the class `XyYXYxXyY` with three initial mod-4 positions. [Complete controls, four catalogues and signed outcomes](../results/round23_ac_disproof_fibres.json), [dihedral checks](../experiments/round23_ac_disproof_fibres.py).

## Reproduction

The guest exposed 32 logical CPUs and 131,989,284 KiB of memory. The runs used Python 3.12.3 and GCC 13.3.0. Repository base `53e94ce71ec8e924ad4c428ed37e3329f7ff7beb`. The Round 22 stdout matched its tracked receipt byte for byte, SHA-256 `ddf6ca0c20b144e51561f3d93c13a2e2158a5ab90e5bcb8beae6950e3825aa4a`. From the repository root, use a fresh scratch directory for an independent rerun or reuse it to resume after an interruption.

~~~sh
bash experiments/round23_ac_disproof_reproduce.sh /tmp/ak3-round23
~~~

The driver compares every generated JSON byte for byte with the corresponding receipt using `diff`, runs the independent checks and observes the memory guard. A final independent summary audit enumerates the signed domains, verifies the file digests and rebuilds the mask and class intersections. [Summary audit](../experiments/round23_ac_disproof_summary_check.py). To install the track files, extract the accompanying archive at the repository root of the stated commit. A new scratch directory recomputes from zero. The same directory resumes completed shards. The theorem stages were run and checked individually during the session. The final combined shell script was syntax-checked. An extraction onto a clean snapshot of the base commit replayed the Round 22 receipt, seven-letter refinement, independent seven-letter refinement checks, explicit order-32 witness and summary audit. Both full five-gap classifications were also regenerated on that extraction from empty native and independent caches, with empty diffs over all 51,100 cases. The continuation driver was also exercised on a two-class fixture made from genuine completed checkpoints and its output matched the expected expanded result. The whole multi-hour driver was not run again from empty caches after packaging. To check just the deterministic summary from the distributed stage records, run `python3 -B experiments/round23_ac_disproof_receipt.py | diff -u results/round23_ac_disproof_incidence.json -`. The full run above also reconstructs the stages. Set `WORKERS` to choose the number of workers between one and thirty. [Reproduction driver](../experiments/round23_ac_disproof_reproduce.sh).

| Run | Wall seconds | Sampled peak group RSS (KiB) |
|---|---:|---:|
| Round 22 byte comparison | 5.40 | 37,492 |
| Six-letter census, 26 workers | 11.12 | 777,820 |
| Independent six-letter census, 26 workers | 147.23 | 834,960 |
| Six-letter reason table | 88.89 | 187,736 |
| Independent six-letter reason table | 1,303.94 | 197,244 |
| Signed-class audit against six through eight | 18.88 | 31,600 |
| Seven-letter census, first checkpoint run (3 workers, interrupted) | 112.28 | 845,444 |
| Seven-letter census, resumed (26 workers) | 478.86 | 9,112,180 |
| Independent seven-letter census (14 workers) | 89.81 | 3,326,572 |
| Mod-4 refinement of all 24 survivors (4 workers) | 25.47 | 316,512 |
| Independent mod-4 audit (5 workers) | 12.60 | 548,400 |
| Rose witnesses and independent replay | 11.22 | 85,204 |
| Dihedral prefix census (one worker) | 7.74 | 223,160 |
| Independent dihedral census (one worker) | 26.39 | 236,868 |
| Uniform-axis and power-residue tests | 0.47 | 23,060 |
| Donor languages and strict control replays | 0.46 | 23,224 |
| Sixteen arbitrary-power cases | 1.70 | 22,936 |
| Independent identity-language audit | 0.88 | 18,108 |
| Eight-letter binary, first checkpoint run (3 workers, interrupted) | 399.21 | 9,201,772 |
| Eight-letter binary, resumed (18 workers) | 778.40 | 17,597,804 |
| Independent eight-letter binary (8 workers) | 5,214.53 | 9,511,936 |
| Eight-letter mod-4, initial sample | 272.61 | 2,373,944 |
| Eight-letter mod-4, remaining words | 43.13 | 2,019,192 |
| Independent eight-letter mod-4 | 1,145.94 | 8,407,728 |
| Product-free block, both methods | 32.31 | 24,444 |
| Additional $(1,3)$ exclusion, both methods | 207.98 | 28,036 |
| Primitive-pair prefixes, length 4, primary / independent | 10.68 / 9.42 | 341,552 / 331,660 |
| Primitive-pair prefixes, length 5, primary / independent | 13.62 / 10.69 | 341,300 / 331,144 |
| Primitive-pair prefixes, length 6, primary / independent | 95.62 / 49.01 | 343,248 / 338,828 |
| Nine-letter binary, primary (13 workers) | 8,620.76 | 23,331,756 |
| Nine-letter order-32/mod-4 test, primary | 352.02 | 9,652,964 |
| Independent parity-kernel test in six first-line sectors | 921.79 | 7,351,748 |
| Nine-letter binary independent, four checkpoint segments | 2,967.05 / 392.96 / 5,235.07 / 4,714.41 | 16,088,396 / 17,559,732 / 16,506,696 / 16,669,140 |
| Nine-letter three-mod-4 final checkpoint segments, primary / independent | 4,148.40 / 5,868.05 | 16,957,400 / 22,351,380 |
| Nine-letter placed mod-4, primary / independent | 1,023.56 / 2,457.76 | 8,902,128 / 10,153,300 |
| Simultaneous primitive incidence at seven, primary / independent | 3,144.83 / 906.21 | 660,792 / 1,367,988 |
| Switch width 20 with short slopes, primary / independent | 1,605.57 / 1,854.04 | 1,841,764 / 10,038,156 |
| Five-gap native / independent | 341.03 / 946.55 | 683,640 / 353,480 |
| Order-32 branch construction and independent replay | 22.26 | 570,524 |
| Two initial order-32 positions, interrupted expanded search, primary / independent | 558.15 / 1,629.15 | 33,558,728 / 38,945,716 |
| Two initial order-32 positions, interrupted primary restart | 417.95 | 25,179,280 |
| Three initial order-32 positions, six-class sample, final primary / independent segments | 1,701.86 / 2,867.64 | 19,328,244 / 22,667,820 |
| Four mod-4 positions, sample and interrupted independent segment | 1,553.90 / 743.96 | 19,917,068 / 23,092,256 |
| Terminal prefix five, third order-32 position, final segments | 240.84 / 470.82 | 5,946,460 / 6,838,756 |
| Four mod-4 positions, final independent checkpoint segment | 1,515.24 | 24,714,840 |
| Six-gap primary checkpoint segments | 474.04 / 590.76 / 565.00 | 932,836 / 1,725,608 / 3,358,852 |
| Six-gap independent checkpoint segments | 1,639.69 / 774.04 | 384,924 / 2,379,992 |
| Single primitive at seven, primary / independent | 3,197.27 / 1,845.99 | 2,117,240 / 3,684,528 |
| Binary placement at nine, primary / independent | 2,581.26 / 5,607.21 | 2,463,192 / 2,255,880 |

The aggregate process-group monitor sampled a peak of 107.69 GiB. Timings are wall times for individual guarded jobs. Concurrent rows overlap, and a final checkpoint segment can reuse previously computed classes.

During a checkpoint restart, three audit workers outlived their guard. They overlapped the replacement workers for approximately three minutes, when allocations could have totaled 33. I stopped their process group, discarded the 32 completed independent nine-letter checkpoints from that window, and subsequently retired all 176 files for the 34 affected or potentially affected classes, including partial sectors. The reported comparisons use fresh guarded checks of those classes. I added separate aggregate-memory and orphan-process monitoring for the rest of the session. The six-, seven- and eight-letter theorem runs were unaffected.

## Open directions

The two six-gap candidates both pass mod 4 at their first block. Test mod 4 at the second block of mask `11111001`, or retain the ordered markings across its three-letter product-free block. Excluding this last class would force seven occupied gaps in any nine-conjugation path. The unresolved ninth conjugation requires an obstruction that survives the early collapse of the containing subgroup to the rose. Exact markings retain enough information to distinguish prefixes whose unrestricted envelopes coincide. The remaining five-letter terminal-prefix cases also provide a smaller target for a stronger unbounded run theorem. For the simultaneous-power block, the remaining residue pairs require a joint condition on the two rows.

Extend a higher-voltage census from the published boundary with the following command. Use 3 for three initial order-32 splits, 2 for two followed by one mod-4 split, or 4 for four initial mod-4 positions. The driver removes all previously double-checked classes from the pending set. It checkpoints each first parity sector, with finer cyclic-subgroup checkpoints for order 32. It checks the pending domain in both implementations, merges each result with the published record, and diffs the two complete expanded receipts. Reuse the same scratch directory after interruption. [Continuation driver](../experiments/round23_ac_disproof_resume_lifts.sh).

~~~sh
bash experiments/round23_ac_disproof_resume_lifts.sh /tmp/ak3-round23 3
~~~
