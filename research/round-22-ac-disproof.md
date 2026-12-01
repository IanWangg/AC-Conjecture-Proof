# Six single-generator conjugations necessary for an ordinary AK(3) trivialization

**Theorem.** Every ordinary rank-two Andrews–Curtis path from the literal ordered rows `xxxYYYY`, `xyxYXY` in the fixed free group on $x,y$ to any free basis uses **at least six single-generator conjugations**. Here capitals denote inverses. The moves are row inversion, right multiplication by the other row and conjugation of one row by one letter in $x,X,y,Y$. The Nielsen intervals and word lengths are unrestricted. The conclusion also covers derived Nielsen operations that expand using only inversions and multiplications. Stabilization and changes of ambient marking are outside the hypotheses. Ordinary AC-triviality of AK(3) remains open.

Round 20 excludes at most four conjugations. Round 21 leaves 396 signed schedules of length five. Splitting the two first source rows into separate index-two subgroups excludes 338 of these. Splitting the rows once more, at the second conjugation, excludes the other 58. The binary primitive test suffices for this last step. [Four-conjugation exclusion](round-20-ac-disproof.md), [five-letter baseline](round-21-ac-disproof.md), [complete schedule-by-mask receipt](../results/round22_ac_disproof_incidence.json).

## Census

A 1 permits arbitrary multiplications in that gap. A 0 forbids them. Each row below starts with the schedules admitted under that mask by Round 21. Columns count mutually exclusive outcomes, processing tests from left to right within each pass. The unrestricted row alone suffices for the theorem. Narrower masks overlap it.

| Gap mask | Input | First split, binary incidence | First split, integral incidence | First split, final envelope | Second split, binary incidence | Survive |
|---|---:|---:|---:|---:|---:|---:|
| 0111 | 72 | 72 | 0 | 0 | 0 | 0 |
| 1011 | 116 | 116 | 0 | 0 | 0 | 0 |
| 1101 | 178 | 178 | 0 | 0 | 0 | 0 |
| 1111 | 396 | 324 | 0 | 14 | 58 | 0 |

In particular, all 28 proper-prefinal and all 368 ambient-prefinal cases of Round 21 are excluded. For the 14 final-envelope exclusions, every assignment admitting an integral primitive slope pair has a proper final containing group. A schedule receives the stage of its furthest-reaching branch. In the JSON, a second stage entry denotes a fresh pass with splits at both first blocks. Each signed schedule has its own entry for every previously surviving mask. [Machine-readable classifications](../results/round22_ac_disproof_incidence.json).

## Keeping the two source rows separate

Write $e:F(x,y)\to\mathbb F_2^2$ for ambient exponent parity. The initial integral exponent rows are $(3,-4)$ and $(1,-1)$ with determinant one. At every step the determinant is $\pm1$, since conjugation preserves exponents and each Nielsen operation acts unimodularly. Thus the current row parities are different nonzero vectors. Over the binary field each spans a line containing exactly one nonzero element.

Suppose the rows belong to a based subgroup $K$. For each ordered pair of distinct lines $L,M$, form $K_L=K\cap e^{-1}(L)$ and $K_M=K\cap e^{-1}(M)$. For the actual lines of the rows, the first row belongs to $K_L$ and the second to $K_M$. With transports $a,b$ the next containing group is
\[
  \langle aK_La^{-1},\ bK_Mb^{-1}\rangle .
\]
Each folded branch still contains both actual rows after an arbitrary Nielsen interval. Without a split the same transport rule takes both inputs equal to the current group. Starting with $H=\langle\texttt{xxxYYYY},\texttt{xyxYXY}\rangle$, the first split places the stationary and moving rows in separate kernels *before* transporting them. All their copies through the fourth conjugation retain those restrictions. The second pass splits the resulting group again. It permits all six new ordered line choices, including choices arising after arbitrarily many intermediate multiplications. No assumption of independence between actual row words is needed for containment. This uses an exact binary quotient on each copy of the source homology. It avoids enumerating individual source bases or using a length cutoff.

In a block without multiplications the two rows accumulate conjugators separately, with each new letter prepended to its receiver's word. Inversion commutes with transport. A freely cancelling transport would shorten the path below five conjugations and is already excluded by Round 20. The computation tries every remaining pair of transports, up to exchanging both row labels and both line assignments. For the three narrower masks a split is at the entry to a block. All schedules reaching the second pass have singleton blocks. [Product-free block argument](round-19-ac-disproof.md#products-between-conjugations).

## Necessary tests before and after the fifth letter

The Nielsen suffix preserves the generated subgroup. Consequently the two rows just after the last conjugation already form a basis, and both rows just before it must be individually ambient primitive with unimodular ambient slopes. Each cyclically reduced primitive representative must loop at some vertex of the prefinal branch graph. The two loops may use different vertices.

* **Binary incidence.** Require loops for primitives of two distinct nonzero ambient parities in the *same* marked branch. Starting with each independently signed alphabet, saturate the two primitive basis substitutions while tracking each word's partial vertex map and its slope parity. A fixed vertex detects a loop. The binary voltage used here is ambient exponent parity. The two source restrictions have already been applied as covering graphs.
* **Integral incidence.** Require a single positive Nielsen basis state, on some signed alphabet, whose two maps both have fixed vertices. Its exponent determinant is exactly $\pm1$ over the integers. Conversely, slopes of two possible prefinal primitives with absolute determinant one can be placed in a common closed quadrant by orienting the rows and signing the axes. Two interior slopes in opposite sign quadrants up to inversion would have determinant magnitude at least two. In the nonnegative quadrant, two unit-determinant columns are comparable componentwise unless they are the coordinate basis up to order: crossed strict inequalities give determinant magnitude greater than one except for that basis. Subtract the smaller from the larger and iterate. Reversing this Euclidean descent gives the two positive substitutions, allowing interchange of the initial column order. A primitive cyclic class in rank two is determined by its primitive slope up to orientation. Hence some representatives of both classes occur together, regardless of the original based conjugating tails. [Primitive-map enumeration](research-r.md), [integral slope framework](round-20-ac-disproof.md#all-relevant-primitive-classes-in-the-prefix-cores).
* **Final envelope.** For the last letter $c$ require $\langle K,cKc^{-1}\rangle=F(x,y)$. Either receiver choice obeys this containment. The folded based graph of the full group is the one-vertex rose.

The integral test adds no schedule-level exclusion after binary incidence in this census. The remaining branches are decided by the final envelope or by a second binary split. No higher modulus is needed. All saturations have finite state spaces because they use partial maps of finite graphs. A missing map stays missing in a concatenation; once a word has empty domain, its partner's only possible surviving map in descendants is its unchanged map.

## Independent verification and controls

The primary computation builds each kernel as a two-sheet graph cover, changing sheet exactly on labels outside the selected line. It attaches the transports, identifies the bases, folds conflicting transitions, and keeps the component of the new base. It enumerates sparse partial maps using the product of the second word followed by the first. The alternate implementation obtains a spanning-tree basis for the group, chooses a transversal $\{1,t\}$ for each index-two kernel and builds its Schreier generators $r w\overline{rw}^{-1}$. It conjugates those words and uses the repository's word-bouquet fold with an integer-sized graph validator. It enumerates dense maps with a missing-vertex sentinel and multiplies the two words in the opposite order. Both orders realize the same positive slope descent and the same primitive cyclic classes. The verifier recomputes every stage for every schedule–mask entry. [Graph construction](../experiments/round22_ac_disproof_support/graphs.py), [Schreier-word verifier](../experiments/round22_ac_disproof_support/verify.py).

Both implementations accept three schedules from the rose under all four masks. A proper-subgroup control starts at $(\texttt{xxyyX},\texttt{y})$, uses the signed schedule `xyXyX`, and reaches $(x,y)$ in nine elementary operations. Both splits accept this control for every listed mask. Its strict ledger is replayed by both `elementary_verify.replay` and `StrictPath`. The graph of $\langle x,y^3\rangle$ passes binary incidence and fails integral incidence: primitive slopes $(1,0)$ and $(1,3)$ have distinct parities, and every slope determinant in this subgroup is divisible by three. [Control ledger and replay](../results/round22_ac_disproof_incidence.json).

## Reproduction

Repository base `782ba5299eb07da2667505076c282c84d42377af`. The Round 21 stdout was compared byte for byte before adding the new experiments. Its SHA-256 is `813398c846f1288a50b3b3c3dcdbf16bcef72a468b00d1e3a4792c745fd5f37e`. Run from the repository root.

~~~sh
set -o pipefail
guard=experiments/round21_memory_guard.py
python3 "$guard" 112 python3 -B experiments/round21_ac_disproof_five_conjugations.py \
  | diff -u results/round21_ac_disproof_five_conjugations.json -
python3 "$guard" 112 python3 -B experiments/round22_ac_disproof_incidence.py \
  | diff -u results/round22_ac_disproof_incidence.json -
python3 "$guard" 112 python3 -B experiments/round22_ac_disproof_support/verify.py
~~~

Each run used one computation worker under the 112 GiB guard. Times are wall seconds. RSS is the guard’s sampled peak for the child process group.

| Run | Seconds | Peak RSS (KiB) |
|---|---:|---:|
| Round 21 byte comparison | 19.56 | 34,484 |
| Round 22 census and controls | 2.47 | 37,704 |
| Independent census and controls | 21.79 | 35,640 |

## Open directions

For six conjugations the prefinal group needs five transports. Apply the same two successive parity splits first and retain the first surviving branches with an integral primitive slope pair. Those branches are the places to test a third split or a higher homology voltage. This round gives no census at length six and no obstruction to an unrestricted ordinary trivialization.
