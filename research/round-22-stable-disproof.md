# Four original-letter conjugations are necessary for stable AK(3)

2026-12-01. **Every free stable AC trivialization of literal AK(3), in the programme's normalized instruction model, needs at least four conjugations by an original signed generator.** The theorem permits arbitrary Nielsen intervals and any finite number of auxiliary rows. At total budget 20, all 715 single-block degree-eight cuts are empty, closing the two-padding branch. The one-padding lifting cut excludes widths nine and ten. The remaining free candidates have one active interval of width 11 through 18 and require between 12 and 14 Nielsen instructions. The established distance bounds are **20 stable and 21 ordinary**. [Conjugation proof receipt](../results/round22_stable_disproof_conjugations.json) · [Two-padding comparisons](../results/round22_stable_disproof_two_padding.json) · [Width nine](../results/round22_stable_disproof_width9.json) · [Width ten](../results/round22_stable_disproof_width10.json)

Write $p=x^3y^{-4}$ and $b=xyxy^{-1}x^{-1}y^{-1}$. Start at $(p,b)$ and end at either order of the positive standard basis. The fixed-rank section charges one instruction for a row inversion, a signed right product with a different row, or conjugation by one signed ambient generator. Swaps are absorbed into row labels. Inserting and deleting a trivial generator–relator pair cost one each. A strict ledger expands signed products into elementary inversions and positive products when needed. Width counts edges, including the birth and death. $D_d$ denotes the rank-two characteristic-two Magnus group truncated through degree $d$. [Peak-rank normalization](round-01-stable-disproof.md) · [Ordinary bound](round-17-stable-disproof.md) · [Stable bound](round-10-stable-disproof.md)

## The last three-conjugation schedule

Erase the auxiliary letters, retaining their row slots. Conjugations by auxiliary letters may occur arbitrarily in this theorem because erasure makes them act identically. The projected rows start in $H=\langle p,b\rangle$ and must generate $F(x,y)$ at the end. Round 06 excludes zero, one and two original-letter conjugations. Round 11 leaves only the signed schedule $x,x,Y$ for three, where $X=x^{-1}$, $Y=y^{-1}$ and $w^g=gwg^{-1}$. Immediately before the third conjugation all rows belong to $K=\langle H,H^x,H^{x^2}\rangle$. The 20-vertex core has rank six. The six displayed source rows in the order $(p,b,p^x,b^x,p^{x^2},b^{x^2})$ generate $K$ and give a basis of its mod-two homology. [Envelope bound](round-06-stable-disproof.md#three-necessary-original-letter-conjugations-in-the-free-group) · [Last-row completion](round-11-three-conjugations.md)

Use those six coordinates as bits 0 through 5, least significant first. Immediately before a conjugation let $S$ be the span of all current row vectors, $T$ the span of the stationary rows and $d$ the vector of the receiving row. Then $S=T+\langle d\rangle$. Enumerate $T=S$ with any $d\in S$, and every hyperplane $T<S$ with $d\in S\setminus T$. This permits arbitrarily many stationary rows. Nielsen instructions preserve the span. Begin with $S=\langle 1,2\rangle$. Under each of the first two $x$ conjugations, shift the two coordinates of each transported copy one copy to the right. The next span is $T+\langle 4d\rangle$, where $4d$ denotes that bit shift. Carrying the chosen expressions in the transported generators makes this a necessary condition through both conjugations. There are 3,324 distinct $(T,d)$ before $Y$.

If $w\in K$ receives $Y$, the single word $q=Ywy$ must complete $K$ to the ambient rose, since all stationary rows lie in $K$ and all subsequent moves preserve the generated subgroup. The principal-fold test reads a prefix of $q$ from the base, crosses a pair of vertices whose identification folds to the rose, and reads the suffix back to the base. In parallel it reads $q$ in $YKy$ and records the six-bit homology of $w$. The 41 possible unordered switches admit exactly one donor parity, **43**. This leaves 32 marked pairs. The word `xyyyXYYYY` realizes that parity and completes $K$ in a direct fold. [Completion criterion](round-11-three-conjugations.md) · [Marked automaton](../experiments/round22_stable_disproof_conjugations.py)

For a character $\chi$ annihilating $T$, the stationary rows actually lie in $K_\chi=\ker(\chi:K\to\mathbb F_2)$. Thus $q$ must also complete this subgroup, while $w$ can still range over all of $K$. Three of the 63 nonzero characters suffice. Numbers excluded are charged only once in mask order.

| Character mask | Rose-producing vertex pairs in the double cover | Admissible donor parities | Further marked pairs excluded |
| ---: | ---: | --- | ---: |
| 1 | 82 | empty | 6 |
| 3 | 92 | empty | 6 |
| 4 | 134 | empty | 20 |

All 32 are excluded. The independent check constructs each kernel from Schreier generators, folds it, and explores the based fibre product with the donor core. At a possible switch the prefix and reversed suffix end over the same donor vertex. Their possible voltage differences form a coset of the subgroup of loop voltages in the product component. This gives the same parity sets and switch counts for every cover. Masks 2 and 8 both accept parity 43. This proves the four-conjugation bound. At stable budget 20 with one added pair, the 18 middle instructions therefore include at most **14 inversions and signed products combined**. [Independent fibre-product check](../experiments/round22_stable_disproof_check_conjugations.py) · [All covers, controls and timings](../results/round22_stable_disproof_conjugations.json)

## Which four-conjugation schedules remain

Write $L_U$ for the inverse image of a mod-two homology subspace $U$ in a free subgroup $L$. At the first letter $a$, the stationary words belong to $H_T$ and the receiving word belongs to $H_{\langle d\rangle}$. Thus the next tuple lies in $\langle H_T,(H_{\langle d\rangle})^a\rangle$. For the second and third letters expand this group by adjoining its conjugate. Apply the one-row completion test at the fourth letter. Among the 256 ordered signed schedules, this leaves 43.

For a further test retain the same first marked pair $(T,d)$ and split the next span again at the second letter $b'$. Use the common folded envelope generated by $H,H^a,H^{b'},H^{b'a}$. The stationary vectors and the second transported donor determine a subspace of its homology. Take the inverse image of that subspace before expanding at the third conjugation. Both completion conditions must hold for the same first marked pair and second split. The independent implementation constructs the subgroup covers by following labelled edges, uses a different spanning tree, and verifies candidate completions by adjoining the word read in the based product graph. Both tests accept the known relaxed completion for the prefix $x,x$ followed by $Y$. The 36 schedules still admitted with exactly four original-letter conjugations are listed below. These restrictions permit arbitrary auxiliary rank and arbitrary Nielsen gaps. [Full schedule lists and receipts](../results/round22_stable_disproof_four_schedules.json) · [Independent cover implementation](../experiments/round22_stable_disproof_check_four.py)

| First two letters | Permitted two-letter suffixes |
| --- | --- |
| `Xx` | `xY`, `yx` |
| `Xy` | `xY`, `xy` |
| `Yx` | `xY`, `yX`, `yx` |
| `xX` | `Yx`, `xY` |
| `xY` | `XY`, `Xy`, `xY` |
| `xx` | `YX`, `YY`, `Yx`, `Yy`, `xY`, `yX`, `yY`, `yx`, `yy` |
| `xy` | `xY`, `xy`, `yX` |
| `yX` | `XY`, `yX` |
| `yx` | `xY`, `yX`, `yx` |
| `yy` | `XX`, `XY`, `Xx`, `Xy`, `xX`, `xx`, `yX` |

## Reproduction of the two-block exclusion

The rerun matches every saved layer count from AK(3) and the basis, before and after trimming. The Round 21 occupation checker reproduces the prior 210-word JSON byte for byte. The three intersections are respectively between the blocks, inside the first block from AK(3), and inside the first block from the basis. Peak RSS below is the process-group guard's sampled value. [Round 21 cut](round-21-stable-disproof.md) · [Rerun receipt](../results/round22_stable_disproof_reproduction.json)

| Degree | Three midpoint counts | Expansions | Interned rows | Wall seconds | Peak KiB |
| ---: | --- | ---: | ---: | ---: | ---: |
| 3 | 133,498 / 308,682 / 363,797 | 9,772,807 | 128 | 54.56 | 876,940 |
| 8 | 0 / 0 / 0 | 143,892,603 | 925,841 | 766.81 | 17,480,684 |

A separate calculation generates all six crossing times directly. At the midpoint there are 100 words between blocks and 55 in each orientation inside a block. Group prefixes by their set of legal suffixes and combine tuple layers only when their remaining finite languages agree. In the inside-block cases, read the last edge backward from the opposite midpoint. This calculation uses the independent homogeneous-polynomial arithmetic. It recovers all three degree-three counts in 25.56 seconds with 133,500 KiB peak RSS, and the three degree-eight zeros in 463.05 seconds with 3,621,628 KiB peak RSS. [Crossing-time implementation](../experiments/round22_stable_disproof_check_baseline.cpp)

## The single four-active block

For a 16-edge erasure the normalized 17-vertex occupation word has the form
$$2^{1+i}3^{1+j}4^{s-1}3^{1+k}2^{1+l},\qquad i+j+k+l=14-s.$$
Here superscripts count consecutive vertices. Nonnegative compositions give $\binom{17-s}{3}$ words for width $s$. Independently choosing four distinct crossing ticks gives the same set of 715 strings. [Exact census](../results/round22_stable_disproof_words.json) · [Both enumerations](../experiments/round22_stable_disproof_words.py)

For $s=5$ start with three formal nonidentity rows $a,b,c$. Import $a^{\pm1}$, apply three internal instructions, then impose the last equality of the discarded row and its signed donor. The 937,672 different terminal cases compare with a three-row ordinary ball of radius four containing 170,886 tuples. The following bins are disjoint.

| Comparison | Cases covered |
| --- | ---: |
| Literal radius four | 473,760 |
| Substitute the discarded row at the donor | 238,948 |
| Rewrite by the last cyclic equality, radius four | 88,342 |
| Literal or substituted target, one additional edge | 31,880 |
| Rewritten target, one additional edge | 3,518 |
| Conditional three-forward/two-backward comparison among the remaining 101,224 | 98,994 |
| Passed to the collar cut | 2,230 |

A conditional rewrite is an equality under the actual terminal relation. Substituting a uniquely occurring generator, or replacing a cyclic relator segment by the inverse complement, suffices whenever the resulting balls meet. Only successful rewrites certify a replacement. A second implementation builds the explicit radius-five ball and verifies the first residual set exactly. An independent depth-first conditional search reproduces the same ordered 2,230 remaining templates. [Local receipt](../results/round22_stable_disproof_local.json) · [Residual templates](../certificates/round22_stable_disproof_width5_templates.txt.gz)

Specialize after the outer birth and $j=0$ or 1 flat three-row moves. Permute the three rows into every template assignment. A death equality in $D_8$ has zero old exponents modulo 16. Projecting to either single Magnus variable detects that exponent modulo 16. The two old rows just before the outer birth have a unimodular exponent matrix, and ambient conjugating letters contribute zero net exponent. The specialized lists have 319 and 6,267 cases. Each returned triple is reachable from $(a,b,1)$ in at most $6+j$ three-row moves under its equality. Direct enumeration of the whole prefix, including both outer donors, gives 74,566 and 2,478,956 cases. Both conditional engines cover every one. The replacement retains the three-active endpoint after the inner death. A saving contradicts the four-slot budget-15 exclusion, and an equal-length replacement contradicts the all-idle one-spare corridor at 16. Reversing the argument covers $k\le1$ too. Thus the local test alone eliminates **164 of the 220** width-five words. [Direct cap generator](../experiments/round22_stable_disproof_direct_caps.cpp) · [Independent conditional search](../experiments/round22_stable_disproof_check_caps.cpp) · [One-spare saturation](round-19-stable-disproof.md#the-long-four-active-interval-in-degree-eight)

| Four-active width | Occupation words | Excluded locally | Nonempty degree-eight cuts |
| ---: | ---: | ---: | ---: |
| 5 | 220 | 164 | 0 |
| 6 | 165 | 0 | 0 |
| 7 | 120 | 0 | 0 |
| 8 | 84 | 0 | 0 |
| 9 | 56 | 0 | 0 |
| 10 | 35 | 0 | 0 |
| 11 | 20 | 0 | 0 |
| 12 | 10 | 0 | 0 |
| 13 | 4 | 0 | 0 |
| 14 | 1 | 0 | 0 |
| **All** | **715** | **164** | **0** |

Both meet-in-the-middle engines also test the locally excluded words. Expand each end at the exact prescribed occupations, leaving two or three middle edges. A move preserves the other three entries of a sorted four-row tuple. Index unchanged triples at the far boundary and their pairs, and add their singletons for a three-edge gap. These are necessary tests for successively longer bridges. Require exact equality of the final tuple. The independent engine multiplies homogeneous polynomial blocks in a different monomial numbering, builds the intermediate set from one side and intersects from the other. A one-sided bit filter can add work through collisions. Final tuple comparisons are exact. The per-word receipt records the split, gap, both boundary sizes and checked intersections. [Native cuts](../experiments/round22_stable_disproof_bridge.cpp) · [Independent polynomial and cut implementation](../experiments/round22_stable_disproof_audit_cut.cpp) · [Per-word results](../results/round22_stable_disproof_two_padding.json)

The 210 two-block words and all 715 single-block words are empty in degree eight. Consequently **a free stable path of cost 20 cannot use two padding pairs** in normalized form. Every actual two-padding path would supply an erased path, and Round 20 would turn it into one of these finite cases. The inference uses existence of a normalized path in the *same erased group*. It never transports an auxiliary marking across a replacement. [Round 20 normalization](round-20-stable-disproof.md) · [Budget-15 exclusion](round-09-stable-disproof.md)

## Literal one-padding lifts at widths nine and ten

Round 19 gives a single interval, with the spare equal to literal $z$ at each boundary and both other rows pure old words. All 18 projected $D_9$ moves are effective. The outside $18-s$ moves are ordinary rank-two moves. Work from the nearer end, at most four outside steps away for either width. Denote its labelled pure rows by $a,b$. Their unimodular exponent matrix makes them a free basis of their rank-two subgroup. After choosing the donor and sign the labelled entry just inside the interval is $(a,b,za^\epsilon)$. [Literal boundary condition](round-19-stable-disproof.md#the-remaining-isolated-interval)

Enumerate all $s-2$ internal moves with the original-letter conjugators. Call the old birth donor $a$. When the first internal move is a conjugation, call its letter $x$. Restore both old row orders and all eight signed ambient permutations when evaluating the endpoint balls. Slide a boundary move across birth or death when it acts on the other row without reading the spare, or inverts the donor with a compensating sign change. For width ten also commute independent internal moves to ascending recipient order, discard cancellable inverse pairs and test for a slide after commutation. Independence requires distinct recipients and neither move reading the other's recipient. A slide gives a smaller width with the same literal endpoints. Apply the width-nine conclusion first. Deleting an inverse pair reduces the free length below the established stable lower bound of 20. [Boundary slides](round-19-stable-disproof.md#moving-an-instruction-across-birth-or-death) · [Labelled trace search](../experiments/round22_stable_disproof_matrix.cpp)

Keep the integer $z$-coefficient column $q$ and the primitive dependence $\lambda$ of the three projected exponent rows. Initially $q=(0,0,1)$ and $\lambda=(-\epsilon,0,1)$, with $\lambda\cdot q=1$. A signed product updates $q_r\leftarrow q_r+\delta q_d$ and $\lambda_d\leftarrow\lambda_d-\delta\lambda_r$. At the last cancellation $q=e_r$, and $\lambda=e_r\pm e_d$ specifies the signed projected equality. A backward table of these constraints prunes prefixes. At the return any ordinary replacement of cost at most $s+2$ would give an ordinary path of cost at most 20. Test literal and donor-substituted targets against short ordinary balls, then use conditional cyclic rewrites and length-decreasing backward steps to certify further replacements. Every unresolved case goes to the lift. [Ordinary obstruction](round-17-stable-disproof.md#ordinary-degree-ten-length-20) · [Conditional replacements](../experiments/round22_stable_disproof_rules.cpp)

Replay each remaining labelled trace with its **actual spare**. Its integral Fox derivative with respect to $z$, evaluated at $z=1$, must be zero on each pure survivor and one on the returned $z$. Scan the full words and sum signed occurrences at their erased prefixes. After subtracting the required derivative, each nonzero coefficient needs an opposite sign at an equal old group element. Keep every singleton equality and one shortest disjunction, together with the old death equality. Discarding further clauses enlarges the searched set. A nontrivial pure equation in $a,b$ or in $x,y$ is impossible. In a mixed equation the two old exponent vectors must have the same gcd, since the entry matrix is unimodular.

An independent implementation uses full exponent matrices modulo three for suffix feasibility, checks the integer cancellation at the leaf, constructs the 10,514,136-element formal ordinary radius-seven ball, and computes the derivative by the Fox product rule. It verifies all 26 raw residual sets and all lifted systems at each width. Another checker specializes the equations directly at the labelled endpoint markings and reproduces the ordered outside-query files byte for byte. The last column below counts queries directed to the AK(3) ball. The opposite query file is empty at both widths. The independent free-word searches and the degree-ten check find zero matches. These conclusions exclude **actual free lifts**. The use of free-word equations in the middle is essential. [Symbolic audit](../experiments/round22_stable_disproof_check_nine.cpp) · [Independent endpoint specialization](../experiments/round22_stable_disproof_check_queries.cpp) · [Independent outside search](../experiments/round22_stable_disproof_check_outside.cpp)

| Width | Terminal comparisons | Short residual templates, summed by shard | Marked trace comparisons | Distinct equation systems | Satisfied systems | Concrete entry/return pairs | Outside queries | Hits |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 358,026,876 | 3,363,689 | 2,419,359 | 95,636 | 16,316 | 249,276 | 55,220 | 0 |
| 10 | 327,872,226 | 43,479,157 | 26,030,717 | 2,955,153 | 381,842 | 1,771,756 | 426,740 | 0 |

The smaller terminal count at ten reflects the internal commutation pruning. The two ordinary endpoint balls through radius four have 14,265 and 4,720 unordered pairs. The positive controls include a literal width-nine AK(3) excursion carrying $z$ on two rows and returning $(p^{-1},b,z)$, a known strict three-step exit from $(xy,y)$, and a positive degree-eight basis-to-basis block with 2,116 matching middle tuples. At width ten a second AK(3) excursion returns $(p,(yx)b(yx)^{-1},z)$ and passes the internal commutation and boundary-slide tests. Both Fox implementations accept both transported traces. The excursions compile to 13 and 16 strict elementary moves including insertion and deletion. The repository Python and native interpreters agree on both endpoints. [Controls](../results/round22_stable_disproof_controls.json) · [Width-nine strict ledger](../certificates/round22_stable_disproof_positive.json.gz) · [Width-ten strict ledger](../certificates/round22_stable_disproof_positive_width10.json.gz) · [Width-nine queries](../certificates/round22_stable_disproof_width9_ak_queries.txt.gz) · [Width-ten queries](../certificates/round22_stable_disproof_width10_ak_queries.txt.gz)

## Counting the other middle instructions

Let $N$ count inversions and signed right products after erasing the conjugation instructions from the labelled one-padding program. Their order, slots and signs are retained. The integral exponent triples run from $((3,-4,0),(1,-1,0),(0,0,1))$ to a permutation of the three unit rows. Meet in these matrices, then restore the slot permutation on every suffix. Each enumerated half has at most six steps and starts with entries of magnitude at most four. Doubling at every step would still bound each entry by 256, within the signed 16-bit encoding. The first instruction touching the initial spare must import a signed old donor into it. Reading backward, the same holds for the terminal spare. The first crossing precedes the last, the original spare must be used as a donor, and at least three products cross its cut. These conditions apply to the length-minimizing candidate. The global lower bound of 20 makes every length-20 candidate minimizing. [Crossing conditions](round-01-stable-disproof.md#necessary-relator-mixing-at-the-peak-rank) · [Matrix enumerator](../experiments/round22_stable_disproof_skeletons.cpp)

First erase $z$ and map $x,y$ to the projective classes of $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right),\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)$ modulo five. The braid relator maps to the identity. Permit each row to be conjugated independently by any group element at zero cost. The possible conjugacy classes of a signed product are enumerated from representatives and a whole donor class. An independent generator uses suffix feasibility in the integral matrix graph and an action on five letters in $A_5$. It verifies the actual sets of programs passing each test.

For each remaining labelled program, evaluate the actual three rows in $\operatorname{SL}_2(\mathbb Z/2^d)$. Set $U=\left(\begin{smallmatrix}1&7\\0&1\end{smallmatrix}\right)$ and $V=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$ and use $x=U$, $y=VUV^{-1}$ and $z=V^2UV^{-2}$. At each program position allow conjugation of any row by any of the four original signed letters, spending at most $18-N$ in total. Transport the minimum conjugation costs across each prescribed signed product or inversion. Lift from modulus 2, retaining only states whose lower image can still meet its opposite endpoint within budget. The independent implementation expands by total clock time, intersects at tick nine with the program position attached, then trims by reverse edges. It allows a wait at every tick. Both implementations accept the strictly replayed control excursion with five prescribed Nielsen instructions and four conjugations. They also accept the signed product taking $(xy,y,z)$ to $(x,y,z)$ through every tested modulus up to 65,536. [Modular cost search](../experiments/round22_stable_disproof_skeleton_lift.cpp) · [Independent timed search](../experiments/round22_stable_disproof_check_skeleton.cpp) · [Complete program counts and modulus histograms](../results/round22_stable_disproof_nielsen.json)

| Nielsen instructions | Integral programs | After crossing tests | After class test | After modular lift |
| ---: | ---: | ---: | ---: | ---: |
| 0–7 combined | 1,460 | 0 | 0 | 0 |
| 8 | 2,878 | 80 | 0 | 0 |
| 9 | 226,137 | 5,478 | 952 | 0 |
| 10 | 1,073,135 | 86,735 | 21,928 | 0 |
| 11 | 36,064,861 | 2,337,094 | 769,044 | 0 |

At eleven instructions, 458,140 representatives suffice for the primary modular test. Store each row as a word with an orientation sign. An inversion flips that sign, while a product into a negative receiver becomes a left product in the stored words. Original-letter conjugations act on either orientation in the same way. Programs giving identical signed product lists, endpoint signs and target permutations therefore have the same reachable matrices at a fixed conjugation budget. The independent timed search replays each original program in its original instruction order. [Grouped search](../experiments/round22_stable_disproof_grouped.py) · [Eleven-instruction receipt](../results/round22_stable_disproof_nielsen11.json)

By reduction between consecutive powers of two, one common modulus suffices for every program passing the class test at each completed level. The largest first-failure moduli were 4,096 at $N=9$, 2,048 at $N=10$, 8,192 at $N=11$.

Thus a length-20 free candidate needs **12 through 14 Nielsen instructions** in its 18-instruction middle. The compatible count pairs $(N,c)$ are $(12,6)$, $(13,5)$, $(14,4)$, where $c$ counts original-letter conjugations. Each certificate line gives the first failing modulus, the labelled instructions and the endpoint slots for $x,y,z$. Each three-character instruction gives the zero-based receiver, the donor (3 denotes inversion), and the sign (p or m). [Programs at $N=9$](../certificates/round22_stable_disproof_nielsen9_moduli.txt.gz) · [Programs at $N=10$](../certificates/round22_stable_disproof_nielsen10_moduli.txt.gz) · [Programs at $N=11$](../certificates/round22_stable_disproof_nielsen11_moduli.txt.gz)

## Runtime and memory

Summed job wall time includes parallel jobs and the filtering implementations used for the recorded runs. The reproduction driver replays each recorded split. Peak RSS is the maximum sampled for one completed guarded job in the indicated comparison.

| Computation | Summed job seconds | Peak GiB |
| --- | ---: | ---: |
| Width-five collar of one, direct cases and test | 471.1 | 0.38 |
| Width-five collar of one, independent check | 1,868.3 | 0.24 |
| 715 degree-eight cuts | 95,517.2 | 6.12 |
| 715 independent comparisons | 100,430.4 | 4.81 |
| Width 9, symbolic search | 699.5 | 0.63 |
| Width 9, independent symbolic check | 687.9 | 1.24 |
| Width 9, independent endpoint specialization | 103.4 | 0.10 |
| Width 10, symbolic search | 8,161.7 | 6.62 |
| Width 10, independent symbolic check | 3,497.8 | 8.52 |
| Width 10, independent endpoint specialization | 2,241.2 | 0.15 |
| Nielsen modular lifts, primary | 122,570.9 | 0.12 |
| Nielsen modular lifts, audit | 64,311.3 | 0.05 |
| Conjugation proof, primary | 2.1 | 0.02 |
| Conjugation proof, audit | 22.7 | 0.02 |
| Four-letter schedule test, primary | 1.5 | 0.03 |
| Four-letter schedule test, audit | 122.6 | 0.08 |

The observed elapsed spans of the 715 primary cuts and their independent checks were 2.98 and 2.94 hours, respectively. These spans include gaps between jobs and overlap in wall time. The eleven-instruction modular comparison spanned 1.75 hours.
The session began at approximately 08:49 UTC and reached the final receipt at 14:04 UTC. The largest recorded aggregate RSS sample for guarded computation groups was 87.30 GiB. Aggregate sampling began at 09:16 UTC and had gaps of unknown total duration. The monitor was restarted, and a race reading the working directory of an exiting process was corrected at 13:39 UTC. Individual job peaks come from their own guards. One early handoff briefly overlapped 31 compute workers against the requested limit of 30. The optional worker was stopped. Interrupted or resource-limited attempts contribute no exclusions.

## Open directions

The remaining occupation words are exactly the 36 schedules left by these tests, $2^{1+i}3^{s-1}2^{1+j}$ with $11\leq s\leq18$ and $i+j=18-s$, $i,j\geq0$. The counts by increasing width are 8, 7, 6, 5, 4, 3, 2 and 1. Existence of a free lift is open for these schedules. The occupation and instruction counts are separate necessary tests, and a free lift must satisfy both. The other restriction is **12 through 14 Nielsen instructions**, with $18-N$ original-letter conjugations. At $N=14$, the four signed conjugating letters must also be one of the 36 schedules above. At budget 20 the ordinary branch and three or more padding pairs were already excluded. The next literal cut is width eleven. Choose the endpoint with at most three outside steps, propagate the integral auxiliary column and projected dependence through nine internal moves, then impose the full Fox return conditions on the actual auxiliary row. In the independent instruction-count cut, test the $N=12$ programs with 6 conjugations. For $N=14$, fix one of the 36 signed four-letter schedules before enumerating the Nielsen gaps. Closing the remaining one-padding cases would raise the free stable bound to 21. [All remaining occupations and count pairs](../results/round22_stable_disproof_remaining.json) · [Earlier padding bound](round-11-stable-disproof.md)

## Reproduction

Use the repository at `c4a2ab82b473aeab00f8809e8b7cf29259c14d7a` with the accompanying new files installed at their relative paths. The driver builds the native programs, runs each heavy job under the Round 21 memory guard and verifies results before assembling receipts. It defaults to four workers. Runtime and memory fields are machine-dependent. Reuse the same scratch directory to resume completed occupation and symbolic shards. The saved query files also allow the final literal membership test to be replayed separately. [Reproduction driver](../experiments/round22_stable_disproof_reproduce.sh)

~~~sh
work="$HOME/r22-stable-disproof/work/replay"
bash experiments/round22_stable_disproof_reproduce.sh all "$work"

# Replay an individual checkpointed stage.
bash experiments/round22_stable_disproof_reproduce.sh controls "$work"
bash experiments/round22_stable_disproof_reproduce.sh two "$work"
bash experiments/round22_stable_disproof_reproduce.sh ten "$work"
AC_GROUP_WORKERS=20 bash experiments/round22_stable_disproof_reproduce.sh eleven "$work"

# Independent replay of the largest nonempty query file.
c++ -std=c++17 -O3 experiments/round22_stable_disproof_check_outside.cpp -o "$work/check-outside"
gzip -dc certificates/round22_stable_disproof_width10_ak_queries.txt.gz > "$work/width10-queries.txt"
python3 experiments/round21_memory_guard.py 8 "$work/check-outside" xxxYYYY xyxYXY "$work/width10-queries.txt"
~~~
