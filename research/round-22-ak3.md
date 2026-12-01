# Ordinary products from the cap-33 AK(3) waypoints

**All 75 higher-energy marked pairs need at least five ordinary products to expose a primitive row.** This covers all 59 energy-19 and all 16 energy-20 pairs in the cap-33 catalogue. All product lower bounds here allow arbitrary intervening inversions and conjugations, with no length or energy cap. At energy 17, **eight of the nine minima need at least six ordinary products to expose a primitive row**. These are rows 1–6, 8 and 9. All 1,548 five-product equations have independently checked decisions. Of the 64 positive spheres, 62 have also been excluded as ordinary continuations. The remaining cases are on row 7. Both surviving equations have receiver history ABAB and begin by changing the first catalogue slot. They are exchanged by simultaneous inversion of all boundaries. Any such continuation must reach cyclic energy at least **36 on its first product**. No strict ordinary continuation to a basis was found. [Source catalogue](../certificates/round18_ak3_c33_low20.tsv), [per-row counts](../results/round22_ak3_products.json), [equation certificates](../certificates/round22_ak3_spheres.json.gz).

## What the earlier rounds covered

Row numbers below are one-based lines of the original catalogue. Rows 1–9 have energy 17, rows 10–68 have energy 19 and rows 69–84 have energy 20. Round 20 gives strict entries from the literal AK(3) presentation to each minimum, with 869–941 elementary instructions and exact cyclic entry peak 33. The higher rows come from the same ordinary cap-33 component. The bounds here measure additional products from the indicated marking. [Strict entries](round-20-c33-minima.md), [cap-33 catalogue](round-18-cyclic33.md).

| Test | Direct published coverage before this round |
| --- | --- |
| At most two products, arbitrary receivers | All 84, as part of the 718,402 additions through energy 30 |
| Three products, first two receivers equal | All 84 in Round 19 |
| Three products, first two receivers different | Rows 1–9 in Round 19 |
| Four products, first three receivers equal | Rows 1–9 and 69–84 in Round 20 |
| Four products, changing among first three receivers | Rows 1–9 in Round 21 |
| Any number with one donor fixed | Both choices at every row 1–9 in Rounds 19–20 |

The earlier fixed-three receipt also includes five older Round 17 energy-20 minima. Those are a separate catalogue. [Three-product receipt](round-19-ak3.md), [fixed-donor receipts](round-20-ak3.md), [changing-receiver receipt](round-21-ak3.md).

There are two additional deductions from those earlier bounds. Exactly 49 of the higher rows can be reached in one product from a minimum after signed generator permutations, independent row inversions and row reordering. They are **10–12, 14 and 18–62**. A further three-product exposure from any of these would contradict Round 21. Keeping the short donor `xxyXYY` fixed along paths within the catalogue also transfers the all-length fixed-donor exclusion to one direction on **every row 10–62**. These are deductions for the stated markings and contact graph. The search for one-step contacts enumerated every zero-bridge product of cyclic rotations in both directions. A disjoint-axis product has cyclic length at least the sum of the two source lengths plus two, while every target coordinate has length at most 13. Two implementations agree on all 270 directed, donor-slot-labelled edges. [Transfer receipt](../results/round22_ak3_prior_transfers.json), [native contact audit](../experiments/round22_ak3_prior.cpp), [independent enumeration](../experiments/round22_ak3_prior.py).

Allowing every ambient automorphism of $F_2$ gives the same 270 edges and no zero-product identifications between distinct rows. For each signed choice of target slots and donor sign, the two exponent bases determine the only possible matrix in $GL(2,\mathbb Z)$. Elementary Nielsen lifts realize the matrix, and any two lifts differ by an inner automorphism. Thus it suffices to check the unchanged donor conjugacy class and the full pair-of-pants condition for the other slot. The two enumerations lift the matrix using column and row operations respectively. [Complete edge list](../results/round22_ak3_ambient.json), [native enumeration](../experiments/round22_ak3_ambient.cpp), [independent enumeration](../experiments/round22_ak3_ambient.py).

## Four products at energies 19 and 20

The two new full gap checks are alternating three on all 75 higher rows (750 distinct equations, 77,143 joins) and fixed four on both directions of all 59 energy-19 rows (590 distinct equations, 42,243 joins). All are negative. Together with the earlier receipts this settles all shorter histories needed for the four-product bound.

| First three receivers | Energy | Equations | Round 21 contracting products | Round 22 native joins | Spherical witnesses |
| --- | ---: | ---: | ---: | ---: | ---: |
| AAB | 19 | 826 | 93,897,821 | 2,359,233 | 0 |
| AAB | 20 | 224 | 1,304,561,019 | 659,036 | 0 |
| ABA | 19 | 1,180 | 5,564,779,276 | 59,804,907 | 7 |
| ABA | 20 | 320 | 14,315,793,022 (316 original + 4 charted) | 9,889,302 | 10 |
| ABB | 19 | 944 | 65,138,995 | 3,648,583 | 3 |
| ABB | 20 | 256 | 1,504,546,151 | 1,255,104 | 13 |

The Round 21 column uses its original implementation. Four expensive ABA cases on rows 81 and 82 also ran through the original contraction class after invertible Nielsen changes of generators. Their primitive classes were transported and checked explicitly. The native joins column uses the supplied catalogue coordinates throughout. Both new exact decisions agree on every case. The 33 positive equations occur on rows **63, 67, 69, 70, 71, 72** in ABA and **63, 69, 70, 71, 72, 73, 79, 80** in ABB. This gives 66 rows with every four-product case negative. The two contraction columns count different searches on the same equations. [Unmodified Round 21 search](../experiments/round21_ak3_four_products.cpp), [new join search](../experiments/round22_ak3_contract.cpp), [independent split-and-join search](../experiments/round22_ak3_split.cpp).

## Five products at the nine minima

Let $A$ denote the first receiver and $B$ its donor. At each product orient the receiver to retain its original occurrence with positive sign. Each multiplication then takes the cyclic class of the old receiver times a conjugate of the signed donor. For the final step, swapping the two rows amounts to cyclically permuting the two factors and, if necessary, inverting the whole word. Primitivity is invariant under both operations. Thus the last receiver may be taken equal to the fourth. The first receiver is called $A$, leaving eight binary patterns for the next three choices. The pattern AAAA has fixed donor through the first four products and is closed by Round 20, including the alternative fifth receiver. Both choices of initial slot and all 32 signs are used in each of the seven remaining patterns.

The entries below specify the entire boundary multiset. Expand named rows recursively, reverse order and invert signs for a negative power, then adjoin $P^{-1}$. Here $P$ is the Euclidean primitive with the exponent vector of the expanded output. The source determinant has absolute value one and every update is an integral elementary shear, so that vector is primitive. In rank two it specifies the oriented conjugacy class of the primitive. The five signs $s,t,u,v,w$ vary independently. [Primitive representative construction](../experiments/euclidean_primitive_audit.py), [native expansion](../experiments/round22_ak3_five_products.cpp), [independent expansion](../experiments/round22_ak3_menu.py).

| History | Intermediate rows | Output before appending $P^{-1}$ | Cuffs | Equations per pair |
| --- | --- | --- | ---: | ---: |
| AAAB | $C=AB^sB^tB^u$ | $BC^vC^w$ | 10 | 18 |
| AABA | $C=AB^sB^t$, $D=BC^u$ | $CD^vD^w$ | 12 | 28 |
| AABB | $C=AB^sB^t$ | $BC^uC^vC^w$ | 11 | 24 |
| ABAA | $C=AB^s$, $D=BC^t$ | $CD^uD^vD^w$ | 12 | 28 |
| ABAB | $C=AB^s$, $D=BC^t$, $E=CD^u$ | $DE^vE^w$ | 14 | 32 |
| ABBA | $C=AB^s$, $D=BC^tC^u$ | $CD^vD^w$ | 13 | 24 |
| ABBB | $C=AB^s$ | $BC^tC^uC^vC^w$ | 10 | 18 |

A spherical equation asks whether separately conjugated factors multiply to one. The Hurwitz exchange $(a,b)\mapsto(b,b^{-1}ab)$ preserves the product and exchanges the two conjugacy classes. Equal oriented multiplicity vectors therefore give one test at each choice of first slot. The census identifies 1,548 equations across nine sources from 4,032 signed histories. Also identifying simultaneous inversion of all boundaries gives **1,350** classes within source and history (162, 198, 180, 198, 234, 216, 162 in table order). Every positive still has to identify each intermediate row with the same cyclic class at every occurrence.

| History | Menu | Decided | Independently checked | Contracting products in retained searches | Spherical witnesses | Ordinary lifting open |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AAAB | 162 | 162 | 162 | 5,838,862 | 0 | 0 |
| AABA | 252 | 252 | 252 | 194,472,813 | 4 | 0 |
| AABB | 216 | 216 | 216 | 54,651,902 | 2 | 0 |
| ABAA | 252 | 252 | 252 | 123,274,702 | 9 | 0 |
| ABAB | 288 | 288 | 288 | 1,177,089,746 | 34 | 2 |
| ABBA | 216 | 216 | 216 | 173,824,219 | 15 | 0 |
| ABBB | 162 | 162 | 162 | 19,860,416 | 0 | 0 |
| **Total** | 1,548 | 1,548 | 1,548 | 1,749,012,660 | 64 | 2 |

Each menu entry has an independent spherical verdict. Only ABAB retains an ordinary lifting question. [Verifier output](../results/round22_ak3_verification.json). The contraction column counts the native joins when both direct receipts exist. For a certificate assembled from smaller equations it counts retained native leaf joins, explicit contact/deletion steps and native joins in any final restricted search, once per distinct node within that root. Rejected trials, cache hits, separating splits and coordinate changes are outside this column. The per-equation bundle retains the two direct counters separately. A cached decision in a persistent row search can require zero new contractions.

## Deciding and checking the equations

The first native search chooses a forced exterior endpoint whenever a returning arc fails the subset-sum test on either side. A region containing just one other hole has the stronger requirement that the two cyclic words be inverse conjugates. Distinct forced endpoints consume distinct inverse sites. The independent search cuts a selected boundary at one site, branches on exterior partners and includes every feasible separating return with its two complementary sets of holes. If that boundary has more occurrences of a letter than available exterior inverse sites, at least one of any exterior-capacity-plus-one such occurrences must return. The implementation can branch on those returns alone. Both recursions reduce to direct annulus and pair-of-pants decisions. [Join recursion](../experiments/round22_ak3_contract.cpp), [split recursion](../experiments/round22_ak3_split.cpp), [literal factor reconstruction from splits](../experiments/round22_ak3_splits_replay.py).

An aligned contact between oppositely oriented copies of an entire coefficient contracts them to the empty word. Their deletion therefore suffices as a child. Once every such child is negative, every planar solution would avoid all aligned contacts. A second test uses the vertex links of the ribbon pairing. Index a turn by the site immediately following it and let $s(i)$ denote the cyclic successor. Pairing inverse sites $i,j$ gives the two transitions $i\to s(j)$ and $j\to s(i)$. Give each transition the weight of its source turn plus a bias, with opposite biases on these two transitions. If every directed cycle has weight at least $L>0$, the total corner weight bounds $L$ times the number of ribbon vertices from above. The biases cancel and the total is fixed by the input. With $N$ letters, $b$ cuffs and $c$ connected components, planarity requires $V=N/2-b+2c\ge N/2-b+2$. A strict integral upper bound below this threshold excludes the equation. Only integer weights and exact all-pairs shortest-path checks enter the certificate. Floating-point optimization proposes weights. [Weight search](../experiments/round22_ak3_curvature.py), [integer Python checker](../experiments/round22_ak3_curvature_verify.py), [independent C++ checker](../experiments/round22_ak3_dual.cpp).

For the two-relator disk calculation, regard the primitive as a distinguished boundary and the remaining cuffs as positive or negative faces of the two source types. Unimodularity determines the signed excess of each type from the boundary exponent vector. Inserting an inverse face pair preserves a positive answer. A negative upper budget therefore excludes smaller budgets with the same signed excess. A returning arc splits the boundary and partitions the face budgets. An exterior arc consumes one face. Both operations preserve the full unbounded problem. The independent disk implementation enumerates oriented submultisets and also computes a lower bound on exterior sites by a noncrossing interval recurrence. [Face-budget search](../experiments/round22_ak3_area.cpp), [independent disk search](../experiments/round22_ak3_disk.cpp).

Some reduced-diagram searches retain the original cuff-site identities when joining or splitting. Once all dipole deletions are excluded, a prescribed aligned contact anywhere would give a forbidden diagram. Greedy free or cyclic cancellation is valid on a cut diagram since adjacent inverse letters can be paired by surgery. A completion using a forbidden original contact would itself give a forbidden completion of the parent. Two separate implementations check these restricted searches. [Split search with marked sites](../experiments/round22_ak3_mask.cpp), [independent join-only search](../experiments/round22_ak3_colour.cpp).

A contact between distinct coefficient types can also be forbidden when its uniquely merged child is negative. Each such contact names that child in the proof graph. The native checker reconstructs it before testing the restricted diagram. [Contact search](../experiments/round22_ak3_learn.py), [native reconstruction](../experiments/round22_ak3_learn_check.cpp).

Some certificates make invertible elementary Nielsen changes of the ambient generators before solving a child. The checker verifies the image and inverse change on every coefficient. [Coordinate changes](../experiments/round22_ak3_marking.py).

Write $T=N/2-b+2$, $W$ for the total turn weight and $D=W-LT$. In a planar reduced pairing each actual vertex link has weight at most $L+D$. Splitting a projected closed walk at repeated turns gives simple directed circuits, each of weight at least $L$. Their counts must cover every turn with its input multiplicity, balance each contact with its reverse contact, and total between $T$ and $\lfloor W/L\rfloor$. Some inputs violate an integral separating inequality on every leaf of a finite branching proof. Both checkers enumerate the circuits and verify the integer inequalities. When $D<L$, an actual link cannot split into two circuits. Lifting eligible circuits to the individual cuff copies then gives a finite exact-cover test. The two implementations require every literal turn once, consistent inverse mates and the planar Euler equality. [Circuit enumeration](../experiments/round22_ak3_cycles.py), [integer certificate checker](../experiments/round22_ak3_circuit_check.cpp), [literal exact cover](../experiments/round22_ak3_lifted.py), [independent native cover](../experiments/round22_ak3_lifted_check.cpp).

Two further searches fix bands between literal sites. Each completed link spends its weight minus $L$ from $D$. A partial link path must admit a return to its start within the remaining bound. One search thickens the assigned bands and checks that the partial surface has genus zero. Nonempty complementary rims of a connected component must bound disjoint collections of other components with the opposite total exponent vector. The second search explicitly cuts punctured spheres at cross contacts and partitions all remaining cuffs on a return. Both apply free cancellation on cut rims. [Band search](../experiments/round22_ak3_arcs.cpp), [independent surgery search](../experiments/round22_ak3_surgery.cpp).

An invertible signed generator permutation, simultaneous reversal of all cuffs and insertion of an inverse pair also transfer some decisions. Each certificate specifies the chart, the multiset inclusion and the child. [Inclusion check](../experiments/round22_ak3_dominance.py).

A restricted band search can also forbid contacts whose merged child has a checked negative verdict. The list of these children is part of its receipt.

## Can the spherical witnesses be realized?

The checker reconstructs literal factors, checks each against its prescribed conjugacy class and freely reduces their product to the empty word. For every signed history represented by the equation it reorders the factors, rebuilds the multiplication tree and compares the oriented cyclic classes at each shared node. A consistent assignment compiles to elementary instructions. For example, row 7 is `(xxyXYY, xxYxYxYXyxY)`. In the retained AABA case 3 witness, the signs $(-,-,+,-,-)$ give three distinct first-update classes, three second-update classes and two third-update classes. This particular factorization cannot be the five-step path. [Free-equality and shared-class check](../experiments/round22_ak3_shared.py), [realization receipts](../certificates/round22_ak3_realization.json.gz).

For the 33 higher-row hits, all 86 raw signed histories were checked. Committing the first shared class to every zero-bridge product or to a witness-named class of length at most 40 gave 3,826 tests. Sixteen resulting suffixes were positive. Committing the following common row gave 1,060 further tests, all negative. The separate exhaustive bridge search checks every product with intersecting axes and every reduced bridge of lengths one through four before the last constant-receiver block. Once that block begins its spherical equation is sufficient as well as necessary, since the donor is literally fixed. Equal terminal sign multisets give the same possible products under Hurwitz exchanges. Across 40 queries the length-four test made 145,396 first-prefix and 45,328 second-prefix tests. Eight relaxed suffixes passed at the first prefix and none passed at the second. Both native decisions agree. An actual four-product continuation on those rows would require a bridge of length at least five somewhere before the final fixed-donor block. [Prefix enumeration](../experiments/round22_ak3_bridges.cpp), [unbounded suffix tests](../experiments/round22_ak3_bridge_scan.py), [witness-named classes](../experiments/round22_ak3_refine.py).

The subgroup test excludes **all ordinary realizations of 21 of the 33 positive higher-row spherical equations**, without any bound on conjugating words. This settles every ABB hit and the ABA hits on row 67, as well as individual ABA hits on rows 63, 70 and 71. For the other twelve ABA equations, every nonpinching possibility also fails. Only a separating curve cutting off one inverse pair can remain. At energy 17 the same complete gluing test excludes all signed realizations of **44** positive equations. The per-case archive lists the signs and the number of compatible marked subgroup types. [Subgroup and gluing receipts](../certificates/round22_ak3_subgroups.json.gz), [subgroup verifier](../experiments/round22_ak3_subgroups.py).

Given an actual spherical solution, let $H$ be the subgroup generated by its based factors. Folding their labelled loops gives its Stallings graph. Conjugating a factor by another element of $H$ leaves its homology class in $H$ fixed. For a specified signed expansion, the product on either side of a repeated row thus has a known mod-two edge chain once the equal-label occurrences are assigned. If two such products are conjugate in the ambient free group, their cyclic loops read the same word. Their product in the fibre square of the graph must be a closed path. The ordered pair of their chains must therefore lie in the image of a single component's cycle space. We enumerate all assignments within each oriented coefficient class and check these necessary linear conditions for every repeated row. The native checker uses a spanning tree and chord coordinates. The independent checker keeps every graph edge. For the retained higher-row factorizations all 86 signed histories fail throughout their entire Hurwitz orbits. At energy 17, 244 of 244 checked signed histories fail throughout their retained witness orbits. [Fold and fibre square](../experiments/round22_ak3_orbits.py), [native checker](../experiments/round22_ak3_orbit_check.cpp).

To cover other solutions, tighten the boundary maps of the punctured sphere and take inverse images of generator midpoints. Returning arcs on any one cuff are noncrossing. A nonempty cyclically reduced cuff has a cross contact, since a noncrossing complete inverse matching would make its word trivial. A forced endpoint restricts the disjunction further by abelian balance. Cutting a cross arc merges two prescribed rotations $a,b$. For a nontrivial merged class, every sewing to a child peripheral element $m$ has $g(ab)g^{-1}=m$. Conjugators differ by the cyclic centralizer of $m$. If $m$ is a $k$th power of its primitive root, retain all $k$ phases. Multiplication by $m$ itself changes neither the generated subgroup nor its peripheral conjugacy classes. Sewings consider each matching child cuff. If two child representations give the same unbased labelled core and the same multiset of peripheral conjugacy classes in it, changing representatives conjugates the attachment by an element of the child subgroup. The resulting enlarged subgroups and peripheral classes agree up to the same equivalence. This justifies deduplication. At an annulus the two factors are inverse conjugates. Both native sphere engines independently check every local positive child. A separate native graph implementation reconstructs all parent classes from the child lists. [Native cross contacts](../experiments/round22_ak3_atlas.cpp), [sewing enumeration](../experiments/round22_ak3_atlas.py), [independent marked graph check](../experiments/round22_ak3_sew_check.cpp).

A trivial merged boundary at a nonterminal sewing allows an arbitrary relative conjugator. The enumeration then claims only the nonempty-seam sector unless the remaining families are checked. For the twelve exceptional higher equations there are 238 retained marked states across the nonempty-seam lists. Every state fails the repeated-row test. A separating curve mapping trivially divides the original cuffs into two spherical sublists. The side missing the primitive must have zero signed excess of both source types by unimodularity. Both native searches test every such inverse-pair deletion. In each exceptional equation exactly one choice survives, a single opposite pair of one source class, and the complementary sphere has one marked subgroup type. [Separating cases](../experiments/round22_ak3_pinches.py).

The twelve remaining positive ABA equations also exclude ordinary realizations. In an ordinary path one can write every multiplication as $R_i\gets R_i(g_j R_{1-i}^{s_j}g_j^{-1})$ up to an overall conjugation. Every later occurrence of this expression uses the same $g_j$. For a based factor $qUq^{-1}$ in the marked subgroup $H$, its positive source marking is the vertex $Hq$ in the right Schreier graph. Invert the factor first if it is an occurrence of $U^{-1}$. The source words have primitive exponent vectors and are therefore not proper powers. Their centralizers are exactly their own cyclic groups, so the vertex is invariant under the choice of $q$ and under $H$-conjugacy of the factor.

Each leaf in the signed expansion has a prefix of donor-conjugator indices. Moving to a receiver child retains the prefix and moving to a donor child appends its index. Reversing an occurrence reverses the order of its leaves and their signs, preserving those prefixes. Every prefix, including the empty prefix, ends at a leaf by continuing through receiver children. Thus an assignment of the observed marked vertices specifies all endpoints. For each $j$, the ordered tuple of vertices before appending $j$ must be carried by the single word $g_j$ to the ordered tuple after appending $j$. This map must be a partial bijection. Its simultaneous lifts give a path in the labelled product graph between the two tuples. A reduced path between core vertices stays in the core of the Schreier graph. The test enumerates all assignments among equal oriented cuffs.

It remains to cover the arbitrary relative conjugator of the separated pair. Fold the unique complementary marked graph together with a circle labelled by the omitted source $U$. In the vertex-contact case, identify any vertex of the complement with any cyclic phase of $U$ and fold. Otherwise the two graphs have an immersed connecting path, with its first and last directions unused at the corresponding endpoints. These cases are exhaustive by folding a path joining the two graphs from both ends until either its ends meet or an immersed bridge remains. The two new peripheral factors are inverse loops on the attached circle. Vertex contacts and one-edge bridges all fail the fibre-square homology check.

For a longer bridge, fix words $p,q$ of equal length read **towards the middle** from its two ends. Keep the two finite end graphs, each with its fixed initial path attached. For a tuple of marked vertices, any simultaneous path either stays in these known graphs or visits a frontier vertex in at least one coordinate. Thus the two endpoint tuples must either belong to the same product component, or both of their components must encounter the frontier. This necessary test covers every possible middle at once. For a surviving chart, directly test the complete bridges $p q^{-1}$ and $p c q^{-1}$ for each single letter $c$, keeping only reduced words. For a longer bridge, branch on one more letter at each end. The last surviving chart disappears by depth **seven**. No bound on the length of a conjugating word enters the conclusion. A separate implementation builds the marked graph, expands the moves forward, permutes occurrences and searches the tuple graphs independently. Its per-depth counts agree with the native enumeration on every equation. [Native bridge enumeration](../experiments/round22_ak3_corridors.cpp), [chart construction](../experiments/round22_ak3_corridors.py), [independent verifier](../experiments/round22_ak3_corridor_check.py), [complete counts](../results/round22_ak3_corridors.json).

At the minima the separating-curve and simultaneous-conjugator calculation excludes every ordinary realization of AABA-07-04, AABA-07-08, ABAB-01-24, ABAB-01-28, ABAB-02-20, ABAB-02-25, ABAB-05-24, ABAB-05-28, ABAB-07-04, ABAB-07-09, ABAB-07-11, ABAB-07-20, ABAB-07-25, ABBA-02-04, ABBA-02-14, ABBA-07-06, ABBA-07-08, ABBA-07-21. Here a name records the receiver history, the one-based catalogue row and the zero-based oriented equation index. [Five-product bridge counts](../results/round22_ak3_five_corridors.json).

Simultaneous inversion of all cuffs reverses the sphere orientation and inverts each marked peripheral element. This transports the entire marked list, including the bound on the nonpinching sector, to the opposite oriented equation. The checker reconstructs these transports. [Marked reversal](../experiments/round22_ak3_reverse_atlas.py).

When a rim has no forced site, the marked disk enumeration can choose a single site and include returns as well as cross contacts. A return writes the rotated rim as $c a c^{-1} b$. Enumerate the partitions of the other cuffs, solve the two child spheres, and align their distinguished peripheral factors with $a$ and $b$ respectively. Conjugate the first set of remaining factors by $c$ and insert the parent rim. Both segments are nontrivial because the rim is cyclically reduced. Each child rim belongs to the group generated by its remaining cuffs, by the surface product relation. Every matching child occurrence and every centralizer phase is retained. The independent native marked-graph checker reconstructs the resulting parent states. [Marked disk enumeration](../experiments/round22_ak3_disk_atlas.py), [return-sewing controls](../results/round22_ak3_return_controls.json).

Two ABAB equations on minimum 7 each have exactly three positive separating deletions among eleven balanced choices. Either single opposite pair can be removed, and both pairs can be removed together. [Independent deletion audit](../results/round22_ak3_separating_checks.json), [resumable deletion menus](../certificates/round22_ak3_separating_subsets.json.gz). Cutting along a maximal disjoint family gives the nonpinching parent, a two-piece surface, or a complementary sphere with two separate annuli. At a two-piece surface the same arbitrary-bridge test works for two finite marked graphs of any shape. The receipts cover 163 distinct two-graph configurations with both vertex identifications and all possible immersed connecting paths independently excluded. Three disjoint pieces require an additional analysis of their relative positions. [Component certificates](../certificates/round22_ak3_component_bridges.json.gz), [surface decomposition](../experiments/round22_ak3_components.py), [configuration verifier](../experiments/round22_ak3_component_audit.py). The nonpinching parent contributes 1,335 incompatible marked types on ABAB-07-02, 1,335 incompatible marked types on ABAB-07-05.

For a decomposition into the complementary sphere and two annuli, identify a vertex in any two of their three immersed cores and fold. Equal marked graphs and those already covered by a two-piece surface are removed. This leaves 266 charts on ABAB-07-02 and 229 on ABAB-07-05. For 263 and 227 of these, respectively, the native and independent checks exclude every attachment of the third piece. The archived chart IDs record the two identified vertices. Configurations with three disjoint cores still allow two independent relative conjugators. [Three-piece contact receipts](../certificates/round22_ak3_three_piece_contacts.json.gz), [contact enumeration](../experiments/round22_ak3_three_contacts.py), [independent replay](../experiments/round22_ak3_touch_audit.py).

A further check handles the long bridges in 3 of the five remaining contact charts. Fix the first and last five letters of the bridge. Map the unknown middle to a rose on $x,y$ by identifying its ends. In a genuine graph the middle is a path, so each of its edges has even total traversal in every closed walk. The projected chain therefore has zero parity on each rose generator. Each repeated intermediate row must lift to a loop at its prescribed peripheral vertices with the sum of its leaf chains. Simultaneous loops at two vertices lie in the cycle space of their fibre product. The two programs construct that product independently, using chord coordinates or all graph edges, and check every signed assignment. Finite intervening lengths and all vertex identifications were checked separately. The remaining contact charts are `ABAB-07-02_touch01_10_0`, `ABAB-07-02_touch01_32_0`. On these charts the archived per-sign counts specify which long sectors remain. [Collar and finite-bridge counts](../certificates/round22_ak3_bridge_collars.json.gz), [native projected homology](../experiments/round22_ak3_collar_homology.cpp), [independent checker](../experiments/round22_ak3_collar_check.py).

### Fixing the actual first product on row 7

The two surviving equations start at $A=$ `xxyXYY` and $B=$ `xxYxYxYXyxY`. Fix the cyclic first product $C$ and leave every later conjugating word unrestricted. The remaining four products have boundary budget five copies of $C$, three of $B$ and the primitive rim. The sign excess of each coefficient is fixed by the rim. The two disk engines decide this smaller sphere. Inverting every boundary gives the same verdict for the inverse primitive rim. For a subset of the length-three queries the two face-budget engines used an invertible ambient Nielsen change of coordinates. Each such receipt includes the substitutions, and the register checks both directions on every coefficient and the rim. Each finite row below counts distinct suffix queries within its named equation.

| First axis distance | Equation | First classes / suffix queries | Decided spheres | Positive spheres | Ordinary exclusions |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0 | ABAB-07-02 | 66 | 66 | 1 | 66 |
| 0 | ABAB-07-05 | 33 | 33 | 1 | 33 |
| 1 | ABAB-07-02 | 132 | 132 | 0 | 132 |
| 1 | ABAB-07-05 | 66 | 66 | 0 | 66 |
| 2 | ABAB-07-02 | 396 | 396 | 0 | 396 |
| 2 | ABAB-07-05 | 198 | 198 | 0 | 198 |
| 3 | ABAB-07-02 | 1188 | 1188 | 0 | 1188 |
| 3 | ABAB-07-05 | 594 | 594 | 0 | 594 |

At distance zero the axes intersect. The two positive suffix equations arise from the same first cyclic row, `XYxYxxYxYxYxy`. Each has 28 incompatible nonpinching marked types and a single possible separating pair. The complementary chart has one marked type. Independent arbitrary-bridge and vertex-contact tests exclude that attachment for all corresponding signs. The full marked checker recomputed each live sewing for these two suffixes. A separate search also replayed the candidate suffix factorizations after fixing a second and, where necessary, a third actual product. [First-product menu and disk checks](../experiments/round22_ak3_prefix_disks.py), [independent first-class census](../experiments/round22_ak3_first_classes.cpp), [first-product decisions](../certificates/round22_ak3_first_products.json.gz), [suffix sewings](../certificates/round22_ak3_prefix_subgroups.json.gz), [fixed-prefix trace checks](../certificates/round22_ak3_prefix_follow.json.gz). Any remaining five-product path from row 7 must start with a disjoint bridge of length **at least 4**. For axis distance $d>0$, the cyclic first product has length $6+11+2d$ and the unchanged donor has length 11. Its first-step cyclic energy is therefore **at least 36**. These deductions put no bound on the later conjugations. [First-product lower-bound register](../results/round22_ak3_first_products.json). In particular, such a path must leave the cap-33 component’s energy range on its first product.

For three pairwise disjoint cores the connecting tree either attaches both other components to a middle component or has a branch vertex outside the three cores. Enumerating the positive integral lengths of its two or three arms gives a finite calculation at each total length. The native and independent programs have checked 2,929,608 labelled placements across 22 completed choices of equation, middle component and arm lengths. They found 0 surviving signed placements under the simultaneous-conjugator test. The archive lists the exact lengths and distinguishes the two orientations. The `--max-edges` command resumes this finite enumeration. [Disjoint placements](../certificates/round22_ak3_three_piece_trees.json.gz), [native enumeration](../experiments/round22_ak3_triple_trees.cpp), [independent placement check](../experiments/round22_ak3_triple_trees.py). Every disjoint shape and placement of total length two or three is excluded in both orientations. These two lengths account for 1,574,868 placements.

At energy 17, 64 literal spherical factorizations were checked across 244 corresponding signed histories. None of these factorizations gave consistent repeated classes. The split backend completed 83 zero-bridge prefix queries at energy 17 (4,895 prefix tests, 0 actual continuations). The contract backend completed 72 zero-bridge prefix queries at energy 17 (3,341 prefix tests, 0 actual continuations). The Hurwitz-orbit search evaluated 686,085 factorizations across 86 signed histories at energies 19–20. The Hurwitz-orbit search evaluated 1,155,220 factorizations across 147 signed histories at energy 17. For the surviving energy-17 histories the unrestricted existence of consistent repeated rows remains open. [Shared-class search](../experiments/round22_ak3_shared.py), [Hurwitz moves](../experiments/round22_ak3_braid.cpp).

| Minimum | Negative spheres | Positive spheres | Ordinary exclusions among positives | Positive spheres with lifting open | Ordinary lower bound |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 159 | 13 | 13 | 0 | 6 |
| 2 | 164 | 8 | 8 | 0 | 6 |
| 3 | 172 | 0 | 0 | 0 | 6 |
| 4 | 172 | 0 | 0 | 0 | 6 |
| 5 | 166 | 6 | 6 | 0 | 6 |
| 6 | 172 | 0 | 0 | 0 | 6 |
| 7 | 137 | 35 | 33 | 2 | 5 |
| 8 | 172 | 0 | 0 | 0 | 6 |
| 9 | 170 | 2 | 2 | 0 | 6 |

The [ordinary lower-bound register](../results/round22_ak3_bounds.json) identifies each open equation by history, source and index. These bounds concern the named marked starting pairs. The remaining IDs are `ABAB-07-02`, `ABAB-07-05`. The signs in product order are `-+---`, `++--+`, `++-+-`, `+++-+` and `++++-` on ABAB-07-02, and `+-+--` on ABAB-07-05. These six histories include four distinct cases after also exchanging the final two fixed-donor signs.

For the two open equations one can state the ordinary question directly in $F(x,y)$. Write $U^{g}=gUg^{-1}$, and use the appropriate sign string $(s,t,u,v,w)$ and primitive $P$ from the menu. The unknowns are six unrestricted free words. Set
$$
 C=A(B^s)^{g_1},\qquad D=B(C^t)^{g_2},\qquad E=C(D^u)^{g_3}.
$$
The remaining equality is
$$
 D(E^v)^{g_4}(E^w)^{g_5}=P^{g_6}.
$$
A solution uses the same $C,D,E$ at every occurrence and compiles to five ordinary products. Conversely, independently conjugating the rows between products can be absorbed into these six words. The cap on a first bridge in the finite census bounds only the first factorization and the marked suffix exclusions then cover all four later products.

## Positive controls and independent checks

Seven nonprimitive source pairs reach the literal basis $(x,y)$ with the seven specified receiver histories. In table order their five-product paths replay in **17, 23, 21, 23, 23, 21 and 27** elementary instructions. All 21 strict control ledgers agree under the elementary verifier and the independent word-level move interpreter, including the ordered receiver slots and the literal basis endpoint. [Ledger replay counts](../results/round22_ak3_control_ledgers.json). Each of these seven gives a positive sphere in both native implementations. Its explicitly constructed factorization also passes the common-row test. Seven additional nonprimitive fixtures have distance exactly five products to the signed standard basis in abelianization. Breadth-first enumeration of integral row shears through radius four, with row inversions and exchanges free, supplies the lower bound. Their strict paths to $(x,y)$ give the upper bound. This minimality statement concerns the standard basis target. [Strict controls](../certificates/round22_ak3_controls.json), [distance-five controls](../certificates/round22_ak3_minimum_standard_controls.json), [control sphere receipts](../results/round22_ak3_control_spheres.json), [distance-five sphere receipts](../results/round22_ak3_standard_control_spheres.json).

A further 49 balanced disk equations compare the two face-budget searches to literal inverse-letter matchings at widths 8–14 (35 positive and 14 negative). Both face-budget engines also accept all fourteen strict controls. Every returned disk trace reconstructs a freely trivial product. The calibration separately checks the reduced band and literal-link searches when their dual hypotheses apply. [Calibration data](../results/round22_ak3_calibration.json), [reproduction driver](../experiments/round22_ak3_calibrate.py).

A third set of seven nonprimitive fixtures has **distance exactly five to any free basis**, one for each receiver history. The strict upper bounds replay in 37, 53, 41, 45, 41, 43 and 47 instructions. For the lower bound, reverse a hypothetical path of length at most four and carry its starting free basis to $(x,y)$ by an ambient automorphism. There are $1+4+16+64+256=341$ signed receiver sequences. In each sequence the exponent bases determine the ambient matrix carrying the given source to the reverse output. Its outer Nielsen class is unique. Each source row in this chart would bound a disk with the specified number of $x$ and $y$ monogons. On the cyclic rim, matched rim sites form a noncrossing inverse-letter pairing. Unmatched sites must be absorbed by the monogons. Conversely a matching within the two budgets extends by annuli, since the signed excess is fixed. For every shorter sequence, at least one row fails this necessary test. The native interval calculation minimizes unmatched $x$ for each allowance of $y$. The second implementation splits at the rightmost site with signed-excess pruning. Two distinct Nielsen lifts also give the same transformed cyclic words. [Strict distance-five fixtures](../certificates/round22_ak3_any_basis_controls.json), [per-history checks](../results/round22_ak3_any_basis_distance.json), [native interval test](../experiments/round22_ak3_basis_distance.cpp), [independent verifier](../experiments/round22_ak3_basis_check.py).

All 21 control spheres also have constructive positive certificates. The C++ and Python implementations independently expand the five based shared-row moves, check the peripheral conjugacy classes and reduce the complete product to the identity. This check includes the seven fixtures of distance five to any free basis. [Positive factorizations](../certificates/round22_ak3_positive_factors.json), [native factor checker](../experiments/round22_ak3_factor_controls.cpp). The simultaneous-conjugator test accepts all 21 strict controls. The projected loop test also accepts all 21 after subdividing each generator edge, attaching a separate unmarked circle and collapsing an unknown middle connector. The subdivision supplies a free attachment direction and preserves the displayed solution. [Projected-loop controls](../results/round22_ak3_collar_controls.json). Six return-sewing tests compare the marked disk construction and its independent graph checker. An additional counted-boundary search agrees with the disk searches on 134 cases (120 positive and 14 negative). [Move controls](../results/round22_ak3_move_controls.json), [counted-boundary checks](../results/round22_ak3_packed_checks.json).

At each width 8 through 14 the literal ribbon checker enumerated the inverse-letter matchings of 500 balanced short random equations. All 3,500 were positive. An additional negative at each width $b$ has one cuff $yxY X^b$ and $b-1$ copies of $x$. The literal checker also rejects all seven. Its only symmetry shortcut in this family identifies indistinguishable unpaired monogons. This gives both signs at each new width. [Pairing implementation](../experiments/round22_ak3_pairings.cpp), [counts by width](../results/round22_ak3_pairings.json).

## Reproduction

The commands assume repository commit `782ba5299eb07da2667505076c282c84d42377af` plus this round's files. Run from the repository root with Python 3, NumPy, SciPy and a C++17 compiler. The optional SAT circuit-search backend also uses the `python-sat` package. Set `PY` to the scientific Python interpreter, e.g. `dotce-python` on the project machine. The production searches computed the independent decisions. The default audit checks the saved verdicts, reconstructs factor witnesses and verifies the proof records. The sphere verifier’s `--full` option repeats the native leaf searches. The marked verifier independently reconstructs the saved graph types and sign tests. Its `--full` option enumerates the live children again, including candidates omitted as negative. This run repeated that full child check on the higher-row charts and both fixed-first positive suffixes. The guard measures sampled process-group RSS. The commands below run the guarded jobs sequentially. Counts from this session, including the scopes of full child re-enumeration, are recorded in the [verification receipts](../results/round22_ak3_verification.json).

~~~sh
work="${WORK:-$PWD/../round22-work}"
mkdir -p "$work"
PY="${PY:-python3}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
guard() { python3 experiments/round21_memory_guard.py 64 "$@"; }
for map in four:round21_ak3_four_products five:round22_ak3_five_products \
  contract2:round22_ak3_contract split2:round22_ak3_split pair:round22_ak3_pairings \
  factorcontrols:round22_ak3_factor_controls collarhom:round22_ak3_collar_homology firstclasses:round22_ak3_first_classes tripletrees:round22_ak3_triple_trees \
  basisdist:round22_ak3_basis_distance compcontacts:round22_ak3_component_contacts twocomp:round22_ak3_two_components \
  packed2:round22_ak3_packed legacycase:round22_ak3_legacy_case \
  corridors:round22_ak3_corridors ambient:round22_ak3_ambient prior:round22_ak3_prior contacts:round22_ak3_contacts dual:round22_ak3_dual \
  mask:round22_ak3_mask colour:round22_ak3_colour learncheck:round22_ak3_learn_check \
  circuitcheck:round22_ak3_circuit_check liftcheck:round22_ak3_lifted_check \
  atlasbin:round22_ak3_atlas orbitcheck:round22_ak3_orbit_check sewcheck:round22_ak3_sew_check \
  caps:round22_ak3_caps arcs:round22_ak3_arcs surgery:round22_ak3_surgery \
  area:round22_ak3_area disk:round22_ak3_disk bridges:round22_ak3_bridges braid:round22_ak3_braid; do
  guard c++ -O3 -std=c++17 -pthread "experiments/${map#*:}.cpp" -o "$work/${map%%:*}"
done
src=certificates/round18_ak3_c33_low20.tsv
guard "$work/ambient" < "$src" > "$work/ambient.tsv"
guard python3 -B experiments/round22_ak3_ambient.py > "$work/ambient.json"
head -9 "$src" > "$work/low"
tail -n +10 "$src" > "$work/high"
guard python3 -B experiments/round22_ak3_bundle.py "$work" --restore
guard "$PY" -B experiments/round22_ak3_verify.py "$work"
guard python3 -B experiments/round22_ak3_subgroups.py "$work" --restore
guard python3 -B experiments/round22_ak3_subgroups.py "$work" --verify
guard python3 -B experiments/round22_ak3_corridor_check.py "$work"
fivecorr=$(python3 -c "import json;print(' '.join(json.load(open('results/round22_ak3_five_corridors.json'))))")
guard python3 -B experiments/round22_ak3_corridor_check.py "$work" --folder pinch-five --names $fivecorr
guard python3 -B experiments/round22_ak3_bounds.py --verify
guard python3 -B experiments/round22_ak3_control_ledgers.py
guard python3 -B experiments/round22_ak3_factor_controls.py "$work"
guard python3 -B experiments/round22_ak3_move_controls.py
guard python3 -B experiments/round22_ak3_collar_controls.py "$work"
guard python3 -B experiments/round22_ak3_basis_check.py "$work"
guard python3 -B experiments/round22_ak3_return_controls.py "$work"
guard python3 -B experiments/round22_ak3_packed_check.py "$work"
guard "$PY" -B experiments/round22_ak3_calibrate.py "$work"
guard "$work/pair"
guard python3 -B experiments/round22_ak3_control_check.py "$work/contract2" "$work/split2"
guard python3 -B experiments/round22_ak3_control_check.py "$work/contract2" "$work/split2" \
  --controls certificates/round22_ak3_minimum_standard_controls.json
~~~

The next block rebuilds ordinary-lifting checks. The first line checks the full list of live cross contacts in both native implementations, including children omitted as negative. The higher-row scope completed during this run. For work on the minima, the marked disk search saves each finished child. The chart-audit commands check arbitrary bridges and vertex identifications. Restoring their archives skips previously settled sectors. Add `--recheck` to either audit to repeat the independent calculations and compare them with the saved counts.

~~~sh
guard python3 -B experiments/round22_ak3_subgroups.py "$work" --verify --full --scopes atlas-higher pinch-higher
guard python3 -B experiments/round22_ak3_disks_collect.py "$work"
guard python3 -B experiments/round22_ak3_collect_hits.py "$work"
guard python3 -B experiments/round22_ak3_seam_check.py "$work" --restore
guard python3 -B experiments/round22_ak3_seam_check.py "$work" ABAB-07-02 ABAB-07-05
guard python3 -B experiments/round22_ak3_five_seams.py "$work"
names=$(python3 -c "import json; d=json.load(open('results/round22_ak3_bounds.json')); print(' '.join(k for v in d['five']['rows'].values() for k in v['open']))")
if [ -n "$names" ]; then
  guard python3 -B experiments/round22_ak3_disk_atlas.py "$work" "$work/five-hits" "$work/atlas-five" $names
  guard python3 -B experiments/round22_ak3_five_pinched_atlas.py "$work" --disk $names
fi
guard python3 -B experiments/round22_ak3_reverse_atlas.py "$work"
guard python3 -B experiments/round22_ak3_components.py "$work" ABAB-07-02 ABAB-07-05
guard python3 -B experiments/round22_ak3_component_results.py "$work" --restore
guard python3 -B experiments/round22_ak3_component_audit.py "$work" ABAB-07-02 ABAB-07-05 --workers 8
guard python3 -B experiments/round22_ak3_touch_audit.py "$work" ABAB-07-02 ABAB-07-05 --workers 8
guard python3 -B experiments/round22_ak3_collar_check.py "$work" --depth 5
~~~

The next commands reproduce the first-product census and the disjoint three-piece search. `--recheck` compares an existing receipt or writes a missing one. Omitting it resumes the unfinished first-product and tree profiles. The prefix bounds script reads the archived first-product and marked-suffix certificates. The three commented publication commands refresh that register after additional decisions.

~~~sh
residual="ABAB-07-02 ABAB-07-05"
tested="$residual ABAB-07-08 ABAB-07-12"
guard python3 -B experiments/round22_ak3_prefix_disks.py "$work" --restore
guard python3 -B experiments/round22_ak3_prefix_disks.py "$work" $tested --radius 3 --verify-menu
# To rerun both engines on every archived fixed-first query:
# guard python3 -B experiments/round22_ak3_prefix_disks.py "$work" $tested --radius 3 --check-archive --workers 8
guard python3 -B experiments/round22_ak3_prefix_disks.py "$work" $residual --radius 3 --workers 8 --dedup-inverses
guard python3 -B experiments/round22_ak3_suffix_atlas.py "$work"
guard python3 -B experiments/round22_ak3_prefix_follow.py "$work" --restore
guard python3 -B experiments/round22_ak3_prefix_follow.py "$work" --workers 4
guard python3 -B experiments/round22_ak3_suffix_atlas.py "$work" --verify --full
guard python3 -B experiments/round22_ak3_prefix_bounds.py --verify
# To publish additional completed first-product cuts from this workspace:
# guard python3 -B experiments/round22_ak3_prefix_disks.py "$work" --pack
# guard python3 -B experiments/round22_ak3_suffix_atlas.py "$work" --pack
# guard python3 -B experiments/round22_ak3_prefix_bounds.py
guard python3 -B experiments/round22_ak3_triple_trees.py "$work" --restore
guard python3 -B experiments/round22_ak3_triple_trees.py "$work" $residual --max-edges 4
~~~

For a direct search for a genuine lift one can increase a common bridge radius. The first command fixes the actual first cyclic product. The second examines positive suffixes, fixes subsequent intermediate rows as needed, and leaves the terminal two fixed-donor products unrestricted. A successful lift joins to the matching Round 20 route from literal AK(3) and replays both the suffix and the concatenated elementary ledger. Each individual radius is a finite search.

~~~sh
d=4
guard python3 -B experiments/round22_ak3_prefix_disks.py "$work" $residual --radius "$d" --workers 8
guard python3 -B experiments/round22_ak3_prefix_follow.py "$work" --radius "$d" --workers 8
~~~

The following reruns the original four-product implementation. Both new independent campaigns can also be rebuilt in empty checkpoint directories.

~~~sh
guard python3 -B experiments/round22_ak3_legacy_charts.py "$work"
for mode in AAB ABA ABB; do
  guard "$work/four" "$mode" "$work/high" 8 500000 > "$work/$mode.json"
done
for solver in contract split; do
  guard python3 -B experiments/round22_ak3_dispatch.py "$work/${solver}2" \
    "$work/rebuilt-high-$solver" --workers 16 --modes AB AAA AAB ABA ABB
done
guard "$PY" -B experiments/round22_ak3_verify.py "$work" --full --workers 16
~~~

To resume from the shipped per-equation checkpoints, the direct command skips already verified roots and computes the missing independent sides. It imposes no per-equation timeout by default. The alternative certificate search checkpoints each completed subequation as well. The bundle command reassembles counts and receipts after a run.

~~~sh
guard "$PY" -B experiments/round22_ak3_hybrid.py "$work/contract2" "$work/split2" \
  "$work/hybrid" --workers 12 --seconds 5 --depth 12 --masked "$work/mask" "$work/colour" \
  --circuits "$work/circuitcheck" --links "$work/liftcheck" --arcs "$work/arcs" "$work/surgery" \
  --area "$work/area" "$work/disk" --skip "$work/contract-results" "$work/split-results"
guard python3 -B experiments/round22_ak3_disk_queue.py "$work" --workers 12 --seconds 300 --cache 3000000
guard python3 -B experiments/round22_ak3_inverse_queue.py "$work" --workers 14
guard python3 -B experiments/round22_ak3_resume.py "$work" --workers 16
guard python3 -B experiments/round22_ak3_disks_collect.py "$work"
guard python3 -B experiments/round22_ak3_collect_hits.py "$work"
guard python3 -B experiments/round22_ak3_bundle.py "$work"
~~~

The track used about 6.06 hours of elapsed wall time through 2026-12-01 05:36 UTC on the 32-vCPU CPU guest. Campaigns shared at most 22 compute workers. The results file records sampled peak process-group RSS and approximate elapsed time for completed guarded jobs. Per-job times are the spans from log creation to the final write. The catalogue-coordinate Round 21 runs took 1,099 s and 614 MiB (AAB), 16,137 s and 1,181 MiB (ABA through interruption) and 1,351 s and 316 MiB (ABB). The four separately charted ABA equations took 6 s and 51 MiB together. An additional once-per-second aggregate sample, starting at 00:22 UTC, peaked at 17.17 GiB. It is a sampled measurement over that interval. [Timing and memory receipts](../results/round22_ak3_products.json).
