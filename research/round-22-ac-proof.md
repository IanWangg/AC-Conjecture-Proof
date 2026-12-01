# A sixth-power obstruction in the width-two Wirtinger repair

2026-12-01. **The absolute exponent menu drops from {1,2,3,6} to {1,2,3}.** In the conjugated-overlap branch of the aligned width-two repair, a finite permutation quotient of the $C$ deletion excludes every multiple of six at arbitrary word length. For each remaining magnitude there are explicit normalized words satisfying the two shared middle equations through binary degree three in the $C$ fibre and in the tested finite $B$ images through five points. Two such wing pairs, one from each surviving binary second-degree class, fail the exact lift for every middle conjugator with those wings. The branch and the ordinary AC status of AK(3) remain open. [Round 21 normalization](round-21-ac-proof.md), [direct finite certificate replay](../experiments/round22_ac_proof_verify.py).

## A separator on 104 points

Use $t_i=x^i(xy)x^{-i}$, with the height of $x$ equal to one and that of $y$ equal to minus one. The $C$ Schreier relation solves for $t_{i+3}$ as $wvwvu^{-1}v^{-1}$ for $(u,v,w)=(t_i,t_{i+1},t_{i+2})$. Iterate that shift on triples in the alternating group on four letters. One periodic tuple gives the following 26 successive lamp permutations. The numbers are zero-based lexicographic indices among **all** permutations of $(0,1,2,3)$ in one-line notation. [Schreier presentation and outer conjugacy requirement](round-19-ac-proof.md), [period search](../experiments/round22_ac_proof_exponent.py).

~~~text
0 7 3 15 8 8 11 8 23 3 7 11 3 0 16 4 11 12 12 15 12 23 4 16 15 4
~~~

Write the tuple as $(p_j)$ with indices modulo 26. On points $(j,k)$ define $x(j,k)=(j-1,k)$, $d(j,k)=(j,p_j(k))$, and $y=x^{-1}d$. Multiply permutations by composing from right to left. Then $xy=d$ and $t_i$ acts on block $j$ by $p_{j+i}$. The index recurrence kills $C$ on every block. The following orders can also be checked directly from the two original permutations without Schreier rewriting.

| Word in the original generators | Order |
| --- | ---: |
| $C=$ `XXYYxyXyyxYY` | 1 |
| $A=$ `XXYYxyyyxYY` | 26 |
| $b^{-1}=$ `XYx` | 52 |

Every height-zero word is a product of the $t_i^{\pm1}$, so its image lies in $A_4^{26}$, of exponent six. If $6\mid\alpha$, the normalized intermediate $V^\alpha b^{-1}$ maps to $b^{-1}$ for **every** permitted $V$. Its order rules out the required conjugacy to $A$, even up to inversion. As a positive control the point-action replayer accepts a conjugated stable letter with an inserted sixth power of $xy$. The period search computes lamp products; the independent replay computes orders by cycle traversal. [Periodic tuple](../results/round22_ac_proof_exponent.json), [order receipt](../results/round22_ac_proof_verify.json).

### What the same fibre test permits

As a check on the reach of this construction, evaluate the entire free $C$ fibre at all $12^3$ assignments of $(u,v,w)$ in $A_4$ simultaneously. In the positive integral orientation $V=u^{-1}vw$ times a derived word. Abelianizing $kV^n=A_0\Psi(k)$ fixes the abelianization of $k$ to $n[w]$, since $I-T$ is invertible. For each signed $n$ below the corrections to the two base words can be taken in the derived subgroup. Their evaluations lie in products of Klein four groups. Multiplication of translations is binary addition, and conjugation on translations depends only on the cyclic quotient of order three. Consequently the outer residual with the two base words fixed is affine linear in both derived corrections, including for negative powers.

Generate the possible corrections to $(k,\Psi(k))$ by the three generator commutators and repeated bracketing with the paired generators. Closing their span this way gives the image of the derived subgroup by normal generation. The same list projected to the first coordinate gives all corrections to $V$, chosen independently here. The solver represents $A_4$ as the affine group $z\mapsto rz+t$ over the four-element field. For each positive result a second checker evaluates the resulting two word expressions at every assignment, using permutations of four objects. These witnesses concern the outer equation alone. [Constructive outer solutions](../results/round22_ac_proof_a4.json), [independent evaluation](../experiments/round22_ac_proof_outer_check.py).

| Signed exponent | Simultaneous outer equation on all 1,728 assignments | Shared middle test below |
| --- | --- | --- |
| $\pm6$ | Impossible, already separated on 104 points | Excluded before lifting |
| $\pm2$ | Pass | Both binary survivor classes represented |
| $\pm3$ | Pass | Both candidates pass the ternary coordinate filter |
| $\pm1$ | Pass | Same two candidates |

## Two shared middle lifts in deletion images

Keep $s=+1$, $a=x^{-2}yx^2$, $b=x^{-1}yx$, $c=y$, $Z=XV$, and $S=[W,b]$ on evaluation at $W$. Write $D_i=b^{-i}Sb^i$ and $[g,h]=ghg^{-1}h^{-1}$. In both rows below use exactly the same word on the two sides of each individual test,
$$
\eta=S\prod_{(i,j)\text{ in row order}}[D_i,D_j].
$$
For compact, literal wing words put $U_i=b^{-i}(ab^{-1})b^i$, $H_i=b^{-i}(cb^{-1})b^i$. A row list $(i,e)$ specifies $X=\prod U_i^e$, $Z=H_1\prod H_{i-1}^{-e}$, $V=X^{-1}Z$. These prefixes keep $X,Z$ at height zero and pair opposite Laurent contributions, leaving $V$ with the coordinate of $H_1$, namely $T^{-1}(T-1)$ in the original Laurent module and $(-1,1,1)$ in the $C$ fibre. Each commutator correction to $S$ has zero Laurent coordinate in the abstract intersection.

| Candidate | Ordered wing factors $(i,e)$ | Ordered correction pairs $(i,j)$ |
| --- | --- | --- |
| I | $(-1,-1),(1,-1),(2,-1)$ | $(0,6),(0,7),(0,9),(1,4)$ |
| II | $(1,-1),(0,1),(1,-1)$ | $(0,3),(0,4),(0,5),(0,6),(0,7),(0,12),(1,3),(1,4)$ |

| Candidate | Binary weight two | Binary weight three, Round 21 order | Ternary weight two | First binary middle failure in $C$ |
| --- | --- | --- | --- | ---: |
| I | 111 | 10100010 | 012 | 4 |
| II | 101 | 10010011 | 011 | 4 |

The indexed bits satisfy the earlier parity equation, and each ternary triple passes for both signed third-power residues. This uses the earlier degree-six *class* tests, which allow higher coefficients to vary. It does not certify an outer conjugator for either literal wing word at degree six. The middle equations themselves are independent of the exponent, so the displayed $\eta,V$ are witnesses at the stated middle depth for each remaining magnitude. [Round 20 ternary test](round-20-ac-proof.md), [candidate I wings](../results/round22_ac_proof_middle.json), [candidate I correction](../results/round22_ac_proof_joint.json), [candidate II including correction](../results/round22_ac_proof_refined.json).

With $L=f(X)$ and $R=f(Z)$, test $LR^{-1}B^{-1}$ in the $C$ deletion and $L^{-1}RC^{-1}$ in the $B$ deletion. The binary Magnus test uses the free $C$ kernel on three generators through degree three. Its finite series group, extended by the finite-order shift on it, gives an exact finite deletion image. The $B$ tests use actual permutation homomorphisms. To construct the correction, pair the left and right evaluations of each $D_i$ in the direct product of the $C$ series algebra and the selected $S_4$ images of the $B$ deletion. Their commutators start in degree two in the former, and lie in Klein four groups in the latter. These corrections commute and square to one at this depth. Close the span of pairwise commutators under bracketing with the paired atoms. Solving once in the resulting binary space selects a **single** product of corrections for both deletions. The two $S_4$ representatives with nonidentity opposite donor suffice for the construction. The literal replayer additionally tests all labelled assignments through five points and uses upper triangular path matrices to read Magnus coefficients independently. [Joint solver](../experiments/round22_ac_proof_joint.py), [literal replayer](../experiments/round22_ac_proof_check.py).

| Test on final words | I | II |
| --- | ---: | ---: |
| Binary $C$ middle residual through degree three | zero | zero |
| Nonzero degree-four coefficients out of 81 | 40 | 38 |
| Freely reduced exact $C$ residual length in $u,v,w$ | 56,142 | 529,786 |
| $B$ deletion into $S_3$, opposite donor nonidentity | 6/6 | 6/6 |
| Same into $S_4$ | 48/48 | 48/48 |
| Same into $S_5$ | 360/360 | 360/360 |

There are no tested $C$-killing assignments with $B$ nonidentity through five points. On the $B$ side the same words satisfy the middle equation in the infinite metabelian image with $xy$ a unit translation and $x$ acting by $1/2$. Indeed the $B$ relation gives $t_{i+1}=t_i/2$ additively. The labelled finite tests and both exact $C$ residual lengths are recorded separately. [First verification](../results/round22_ac_proof_check.json), [second verification](../results/round22_ac_proof_check_refined.json).

## Exact failures and a wing restriction

Candidate II also fails in a finite $B$ deletion quotient on 90 points. In this deletion the translated relation is $v^{-1}wu v^{-1}w^{-1}=1$, hence $u=w^{-1}vwv$. Backward iteration on permutation pairs gives an 18-periodic sequence in $S_5$. The same block construction as above kills $B$, and the lifted middle residual has order ten on the 90 points (its recorded block has order two). The receipt supplies the tuple and nonidentity block value. [Periodic $B$ witness](../results/round22_ac_proof_periodic.json), [independent point replay](../results/round22_ac_proof_verify.json).

There is a stronger failure for these **fixed wings**. In the original free middle equation $LC=BR$, evaluate $x=(2\ 3)$, $y=(0\ 1\ 2)$ on four points. Both wings take values in $A_4$. Their commutators with $b$ and all $b$-translates lie in the abelian Klein four group. Every normalized derived correction therefore vanishes in this marking. Both signs of $s$ give the same middle test
$$
[X,b] C=B [Z,b].
$$
The two maps from wings to commutators each have four values with three preimages apiece, since $C_{A_4}(b)=\langle b\rangle$. Here $BC^{-1}$ is in the Klein four group, so each left commutator determines one right commutator. Exactly 36 of the 144 ambient ordered wing pairs pass. Their nine values of $V$ are exactly $A_4\setminus\langle b\rangle$. In particular $V\in\langle b\rangle$ would give identical commutators, whereas $B$ is a four-cycle and $C$ a transposition. This necessary restriction applies at arbitrary word length for both signs. Candidate I violates it. Candidate II was selected after imposing the full 36-pair test. [Wing image table](../results/round22_ac_proof_cosets.json).

For candidate II another marking, $x=(2\ 3\ 4)$ and $y=(0\ 2\ 1\ 3)$, excludes **every** replacement of $\eta$ with zero $b$ exponent for those same wings. Generate the paired subgroup from all $b$-translates of $([X,b],[Z,b])$. Its ten elements contain no pair $(l,r)$ satisfying $lC=Br$. Independently, act by $z\mapsto lzr^{-1}$ on $C$: the orbit has size five and omits $B$. The replay accepts manufactured targets obtained by a nonempty common word in the paired generators. The corresponding subgroup and orbit sizes for candidate I at its four-point marking are four and two. These are obstructions to the original free middle equation. A marking used here can have both donors nonidentity. [First fixed-wing witness](../results/round22_ac_proof_fixed.json), [second fixed-wing witness](../results/round22_ac_proof_fixed_refined.json).

## Open directions

The conjugated-overlap branch stays open at magnitudes 1, 2 and 3. Vary both wings before extending the conjugator. The mixed four-point marking gives an inexpensive 36-pair filter, and the five-point orbit test rejects the second pair even with unbounded conjugator length. A next test is to impose the full two-variable middle Alexander identity when generating wings, then couple the 18-periodic $B$ deletion with degree four in the $C$ fibre. The cyclic-power branch remains separate. Neither candidate supplies a strict elementary ledger or an ordinary trivialization.

## Reproduction

Base revision `9621baff303ff225233fad2294de8cc722cdfb58`. Round 21 reproduced byte for byte, SHA-256 `9587ade3bef1722d80f16462646e023941281aa5d0cc0a68250d9af55e7286dd`, about 8 seconds and 25,008 KiB sampled peak RSS. The guard samples every 0.20 seconds and can undercount short-lived peaks. The commands below use one worker per job and the standard Python library. Run from the repository root. Each named receipt can be regenerated separately.

~~~sh
set -eu -o pipefail
guard() { python3 experiments/round21_memory_guard.py 110 "$@"; }
guard python3 -B experiments/round21_ac_proof_wirtinger_even.py |
  cmp - results/round21_ac_proof_wirtinger_even.json
p=round22_ac_proof_
for part in middle joint check cosets fixed refined check_refined fixed_refined \
            periodic exponent verify a4 outer_check; do
  case "$part" in
    check_refined|fixed_refined) script=${part%_refined}; arg=--refined ;;
    *) script=$part; arg= ;;
  esac
  guard python3 -B "experiments/$p$script.py" $arg | cmp - "results/$p$part.json"
done
~~~

The combined Round 22 receipt replay took 67 seconds with sampled process-group peak 67,808 KiB and maximum RSS 88,608 KiB reported by GNU time. The second literal wing check dominated at about 60 seconds. The 104-point verifier also independently recounts the small permutation tests by simultaneous-conjugacy orbits.
