# The conjugated-overlap branch of the aligned width-two repair is empty

2026-12-02. **No magnitude in the Round 22 menu survives the exact free middle equation.** This excludes 1, 2 and 3 at arbitrary wing and conjugator length. The obstruction uses only the middle equation, so it also covers either orientation and does not need an exponent bound. It applies to the conjugated-overlap branch of the aligned, same-row, Schreier-width-two Wirtinger repair. The cyclic-power branch, greater widths and the ordinary AC status of AK(3) require separate arguments. In the cyclic-power branch at least one common power has magnitude one. An ordinary repair there requires at least eight individual extreme occurrences on its even side and at least three on its odd side. An eight-extreme wing has signed charge zero or of magnitude two, and both wing radii are at least sixteen. For a wing with exactly three extreme occurrences the radius is at least 8,822. Extreme occurrences count individual letters, including repetitions of a conjugating stem. [Round 18 branch reduction](round-18-ac-proof.md), [Round 22 exponent menu](round-22-ac-proof.md).

Write AK(3) as $\langle x,y\mid x^3 y^{-4},xyxy^{-1}x^{-1}y^{-1}\rangle$. The marked sources are $(A,B)$ and $(A,C)$, where $A=$ `XXYYxyyyxYY`, $B=$ `XXYxyXyxYY` and $C=$ `XXYYxyXyyxYY`. In this notation capitals in words are inverse letters. The first source is in the AK(3) component and the second has a verified ordinary route to a basis. The aligned template is $(A,B)\to(h,B)\to(h,C)\to(A,C)$ with $h$ of exponent vector $(0,-1)$. Its middle block requires the two donors to be conjugate after killing $h$. The two Howie intersection cases at Schreier width two in this template are the conjugated-overlap and cyclic-power branches. [Verified endpoints](round-10-stable-proof.md#the-frozen-repair-and-its-ordinary-endpoints), [aligned template](round-13-ac-proof.md).

## Comparing both ends in the free group

Work after shifting the right subgroup, in the free group on $a,b$. Write $P=$ `AbaBB`, $Q=$ `AAbaaBB`, with capitals denoting inverses. The required equality is $LQ=PR$. In the abstract basis $(u,t)$ the two substitutions that give $L,R$ from a **single reduced word** are
$$
(u,t)\longmapsto (b,XbX^{-1}),\qquad
(u,t)\longmapsto (a,YaY^{-1}).
$$
Here $Y$ is the shifted right wing. Round 18 gives $\exp_t\eta=s=\pm1$ and $\exp_u\eta=-s$. Strip overlap powers, writing $X=b^p U b^i$ and $Y=a^q V a^j$. Howie’s exceptional representatives lie outside the overlap subgroup, so both stripped stems are nonempty. The reduced stems $U,V$ start and end in $a^{\pm1},b^{\pm1}$ respectively. The terminal powers play no role. Write
$$
\eta=u^{d_0}t^{e_1}u^{d_1}\cdots t^{e_m}u^{d_m}.
$$
All $e_i$ and all interior $d_i$ are nonzero. In $L$, each $t$-run becomes $U b^{e_i} U^{-1}$, with interior runs $b^{d_i}$ and end powers $b^A,b^C$ where $A=d_0+p$, $C=d_m-p$. In $R$ the corresponding expressions are $V a^{e_i}V^{-1}$, $a^{d_i}$ and $a^D,a^F$ where $D=d_0+q$, $F=d_m-q$. These displayed forms are reduced even when either end power vanishes. In particular $A+C=D+F=h$, and
$$
|L|-|R|=2m(|U|-|V|)+|A|+|C|-|D|-|F|.
$$

First suppose both stems have length at least eight. $A,D$ cannot both be nonzero. In that event $L$ starts with a $b$-letter, whereas $PR$ starts with $P$ intact since $P$ ends in a $b$-letter. Appending $Q$ cannot consume $L$. Applying the same comparison to $L^{-1}P=QR^{-1}$ shows that $C,F$ cannot both be nonzero.

If $h\ne0$, the nonzero ends must therefore be on opposite sides. When $A=F=0$, both $LQ$ and $PR$ are reduced at their joins. Since $|Q|-|P|=2$, the length formula gives $2m(|U|-|V|)=-2$. When $D=C=0$, use the reduced joins in $P^{-1}L=RQ^{-1}$ to get $+2$. Both cases give $m=1$.

If $h=0$ and only one side has nonzero ends, the zero-ended side has the same stem prefix in the word and its inverse. If that side is $L$, the prefix must agree with both $P$ and $Q$, which differ in their second letter. If it is $R$, it must agree with both $P^{-1}$ and $Q^{-1}$, which differ in their fourth letter. The other side's nonzero end powers prevent cancellation at the joins used in this comparison.

It remains to compare four zero ends. Let $i,j$ be the common prefix lengths of $V$ with $P^{-1},Q^{-1}$. These inverses begin `bbABa` and `bbAABaa`. Reduction of $PRQ^{-1}$ now gives
$$
2m(|U|-|V|)=12-2(i+j).
$$
The surviving prefixes of $PV$ and $QV$ must both be prefixes of $U$ through their first two letters whenever available, by using the equation and its inverse. If $i\le3$ and $j\le5$, the remaining prefixes begin `Ab` and `AA`, which disagree. If $i=5$, the letter after $P^{-1}$ in $V$ cannot be `A`, while $QV$ starts with `A`. The same argument excludes $j=7$, interchanging $P,Q$. The two remaining prefix pairs are $(4,3)$ and $(3,6)$. The first gives $m=1$. In the second $m$ divides three. If $m=3$, $|U|=|V|-1=|\operatorname{red}(PV)|$. The first complete stem then ends at the same position on the two sides of $LQ=PR$. The next letter is a $b$-letter in $L$ and an $a$-letter in $PR$. This excludes $m=3$. Exhausting all eight-letter reduced prefixes of $V$ gives exactly the same two possible overlap pairs and the same successor conflict. [Prefix and positive-control receipt](../results/round23_ac_proof_long.json).

For $m=1$, the exponent conditions make $\eta$ a conjugate by a power of $u$ of $(tu^{-1})^s$. The exact rotation test of Round 18 excludes this case for all wings. The new verifier independently checks that for both signed length-fourteen targets no rotation beginning with `B` and having `a` at the midpoint has inverse intervening halves. [Round 18 derivation](round-18-ac-proof.md#the-shortest-lift-of-that-term-is-impossible), [rotation replay](../results/round23_ac_proof_verify_branch.json).

For the positive sign, moving the two conjugating wings to opposite sides forces $b^{-1}QaP^{-1}$ to be a product of conjugates of $b^{-1}$ and $a$. The negative sign exchanges $P,Q$. A product of those conjugates has a cyclic rotation $b^{-1}ZaZ^{-1}$ after stripping an initial $b$-power and a final $a$-power from $Z$. The complete rotation test is small enough to inspect. At each eligible zero-based rotation index the two displayed strings would have to agree.

| Cyclic target | Rotation | First half after `B` | Inverse of second half after `a` |
|---|---:|---|---|
| `BAAbaaBBabbABa` | 6 | `BabbAB` | `AABaab` |
| `BAAbaaBBabbABa` | 12 | `aBAAba` | `aBBAbb` |
| `BAbaBBabbAABaa` | 5 | `abbAAB` | `bABabA` |

## Short stems with an unrestricted opposite wing

For a fixed left stem $U$, form the folded graph for $H=\langle b,UbU^{-1}\rangle$. Its segment labelled $U$ connects two vertices carrying $b$-loops. Attach paths from the root labelled $P,Q$ by reading existing edges and adding missing edges with their inverses. A right value $R$ must label a path from the $P$ endpoint to the $Q$ endpoint. On closing it with the marked paths, the far $b$-loop winding must be odd, since its signed winding is $s$. Conjugating the far generator by a root $b$-power preserves this winding.

The opposite stem $V$ induces a partial injective map on the marked graph, recording also the far winding modulo two on each path. Enumerate these maps by extending reduced prefixes that begin in a $b$-letter. Record the last letter to enforce free reduction. When a prefix also ends in a $b$-letter, test it as a complete stem. Between root $a$-steps, its excursions are $V a^k V^{-1}$ for nonzero $k$. They connect vertices whose images under the map are connected by an $a$-path, adding $k$ to the right far winding and the difference of the two stored voltages to the left winding. There is no $a$-cycle in the fixed graph since every closed path in its core has zero $a$ exponent. Consequently a map of rank less than two cannot support an excursion and neither can an extension of that map. Reachability with both windings odd is necessary even for independent left and right words. This finite calculation exhausts **all lengths** of the opposite stem. To fix the right stem instead, invert the two constants and exchange $a,b$. [Partial-map enumeration](../experiments/round23_ac_proof_wild.py), [two orientations](../results/round23_ac_proof_short.json).

| Fixed stem length | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reduced stems per orientation | 2 | 2 | 10 | 26 | 82 | 242 | 730 |
| Passing in either orientation | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

A second implementation uses a different finiteness argument. If either stem is at most seven, neither need exceed thirteen in a solution. Indeed, if both $L,R$ have length greater than seven, the two end incompatibilities above still hold. Equal sums of absolute end powers give $||U|-|V||\le6$ by the length formula and $||L|-|R||\le12$. Unequal sums require $h=0$ with both ends zero on just one side. That side's stem is at most one or three by the prefix comparison (when the fixed prefixes extend past the stem, this is already the asserted bound). The side with extra end powers then has stem at most six longer. If either substituted word has length at most seven, the other has length at most nineteen, and each word contains its own stem at least twice. The same bound of thirteen follows.

For each short stem the independent checker builds literal two-sheeted graphs in which only its far loop changes sheet. It enumerates opposite stems through thirteen that can be read in the fixed marked graph and tests the ordinary product graph for an odd-to-odd path. There are 1,745,262 literal tests fixing the left stem and 1,527,702 fixing the right. None passes. Three manufactured free equalities with nontrivial wings and odd winding pass. This, together with the long-stem proof, yields the following scope. [Independent graph construction](../experiments/round23_ac_proof_verify_branch.py), [replay](../results/round23_ac_proof_verify_branch.json).

| Magnitude | Original free middle equation, conjugated-overlap branch | Word-length restriction |
| ---: | --- | --- |
| 1 | Impossible | None |
| 2 | Impossible | None |
| 3 | Impossible | None |

## Why coupling the deletions does not close this branch

For the finite census take the normalized Laurent coordinate $G(t)=s$ from Round 18 and impose zero total exponent on each wing. Generate both wings by meeting their **integral** Fox derivatives on the full abelian lattice, $\partial_a X+B_0^{-1}\partial_bY=sA_0^{-2}$, before taking finite images. At reduced wing length at most eight, 26 ordered signed pairs pass the full identity (including both signs), all 26 pass the 36-pair mixed four-point marking and 17 pass the five-point orbit test. At length at most twenty on each wing these counts are 48,872,531, 48,872,531 and 38,244,098. All integral Fox matches pass the four-point test because the shifted $a,b$ marking lies in the metabelian group $A_4$, where the integral Alexander identity already gives the word equality. [Small literal join](../results/round23_ac_proof_wings.json), [larger join](../results/round23_ac_proof_box20.json).

Two explicit positive-orientation pairs from the length-fourteen search meet the earlier necessary outer-coordinate conditions for all three magnitudes. Each has a single straight-line correction word satisfying the entire 18-periodic $B$ action, the mixed four- and five-point equalities, all permutation markings of degrees three, four and five with $B=1$ and $C\ne1$ (6, 48 and 360 labelled assignments), and binary degree six in the free $C$ fibre. The middle equations do not involve $\alpha$. These are coordinate tests for the outer equation, not literal outer conjugacies. The construction sifts paired series values, then uses powers of commutators which vanish at the chosen binary depth to adjust permutation values. The independent checker reads all $3^6$ degree-six coefficient paths as upper unitriangular matrices and also checks all lower degrees and both word-coordinate menus. [Wings and programs](../results/round23_ac_proof_finite.json), [independent evaluation](../results/round23_ac_proof_verify_finite.json).

There are even wings with **exact simultaneous equality in both infinite deletion groups**, with $\eta=S=tu^{-1}$ and the full Fox identity. They pass both mixed markings. This second construction concerns the middle constraints alone. In left coordinates choose the following target values for the two wings, re-expressing the right wing in the left generators separately in each deletion.

| Deletion | $X$ | $Z$ | Exact test |
| --- | --- | --- | --- |
| $C$ | `Ab` | `AAbb` | $[X,b][Z,b]^{-1}=B$ |
| $B$ | `BAAbab` | `BAAbbb` | $[X,b]^{-1}[Z,b]=C$ |

In either wing basis the two deletion maps have relations $r_P=PaP^{-1}b^{-1}$ and $r_Q=QaQ^{-1}b^{-1}$ respectively. This follows by eliminating $x=P$ or $x=Q$ and using $xax^{-1}=b$. Conjugation by $x$ changes the left wing basis to the right one and preserves $x$. The common quotient **on the wing generators** is infinite cyclic. The proof obtained by weighted coset enumeration consists of a straight-line product of $b$-powers and conjugates of $r_P,r_Q$ that freely reduces to $a$, with net $b$ exponent one outside the relator factors. The independent replayer literally free-reduces every node. Thus deleting the $r_Q$ factors gives a word $a_*$ with images $b$ in the $B$ deletion and $a$ in the $C$ deletion. The unweighted GAP coset table for the common quotient modulo $\langle b\rangle$ independently had index one. [Typed section certificate](../certificates/round23_ac_proof_section.json.gz), [construction](../experiments/round23_ac_proof_coset.py).

For the exact lift, start with the two-variable Fox solution at signed left extreme exponent zero. Writing $D=[a,b]$, prepend matching variations $[a,D]$ and $b[b,D]b^{-1}$, with matching translates and integer powers. Their integral Fox contributions cancel. Four translates suffice here to set the left wing's three $C$ abelian coordinates and its dyadic $B$ coordinate to the values in the table. The receipt gives the resulting base words and the checker evaluates their two-variable Fox derivatives directly.

Correct the $B$ image first. Rewrite its residual in a far Schreier pair using $t_i=t_{i+2}^{-1}t_{i+1}t_{i+2}t_{i+1}$. The resulting word is balanced in both generators. To lift each generator to the derived subgroup of the wing, express $x$ by $P$ and then multiply by a suitable power of $r_P$ to cancel the two exponent coordinates. Substitution gives a correction in the second derived subgroup. For the remaining $C$ residual use the three free kernel generators. Lift each to a balanced word using $Q,r_Q$ and apply $a\mapsto a_*, b\mapsto b$. This realizes the generator in $C$ and the identity in $B$. The residual is again balanced in these three letters. Its substitution preserves the full Alexander identity and the corrected $B$ value. A final second-derived correction killed by both deletions imposes the mixed five-point equality. The replayer checks the structure of the actual exported word programs, not just their target values. [Compressed ordinary wing words](../certificates/round23_ac_proof_wings.json.gz), [exact lift receipt](../results/round23_ac_proof_exact.json), [independent free reductions and marking replay](../results/round23_ac_proof_verify_exact.json).

The resulting equalities explain the limitation of tests internal to the two deletion groups. Their free middle lift is impossible already by the $m=1$ rotation obstruction. None of these words is an ordinary repair ledger.

The exact pair uses 58,041 wing-program nodes. Its two unreduced expansion lengths have 60 digits each. For comparison, the short pairs used for the finite coupled tests are below. Capitals denote inverse letters, and the right wing is shifted to the left alphabet.

| $X$ | $Y$ | Admissible magnitudes in the outer-coordinate test | Coupled depth in $C$ |
|---|---|---|---:|
| `BAABabABAbaabb` | `AbAABaBAbabb` | 1, 2, 3 | 6 |
| `AbaBBAbabABaBa` | `AAbbaBABabaB` | 1, 2, 3 | 6 |

## The cyclic branch reduces to a two-block relator

Here the substitutions on $(u,t)$ are $(b,T_L)$ and $(a,T_R)$, with $T_R$ shifted to the same alphabet. Put $(A,D)=\operatorname{ab}T_L$, $(E,C)=\operatorname{ab}T_R$. Round 18 gives $T_L=X^m$, $T_R=Y^n$ (before removing stable end powers), $|A+D-E-C|=1$, and an abstract conjugator with both exponent sums zero and commutator coordinate $I=-(A+C)=\pm1$.

Use $z,w$ for the abelian images of $a,b$, and $f$ for the Laurent coordinate of $\eta$ on $[u,t]$. The left image of this basic commutator is $[b,T_L]$ with coordinate $-\partial_a T_L$. The right image has coordinate $\partial_b T_R$. The lifted equation requires
$$
 -(\partial_a T_L)f(w,z^Aw^D)-w^{-1}(\partial_b T_R) f(z,z^Ew^C)=z^{-2}. \tag{1}
$$
In particular the ideal generated by the two displayed Fox derivatives is the unit ideal. Write $[m]_v=(v^m-1)/(v-1)$ for signed $m$. The derivatives have respective factors $[m]_{\bar X},[n]_{\bar Y}$.

Suppose $|m|,|n|>1$. Neither root has zero abelianization, since the other extreme would have to be $\pm1$. If the abelianization vectors are independent, the two monomials $\bar X,\bar Y$ can simultaneously be set to primitive $|m|$-th and $|n|$-th roots of unity on the complex torus. Indeed the two rational angle equations have invertible coefficient matrix. This kills both derivatives in (1). Otherwise write the two vectors as $p(i,j),q(i,j)$ for a primitive integer pair $(i,j)$. If $|j|>1$, set $z=1$ and take $w$ a primitive $|j|$-th root. Now $\bar X=1$, so the first term is divisible by $m$ in the cyclotomic integers. The other derivative is $[nqj]_w=0$. A nonunit integer cannot divide the resulting unit. If $|i|>1$, set $w=1$ and use $n$ in precisely the same way. Thus $|i|,|j|\le1$. But $(mp-nq)(i+j)=\pm1$, so exactly one of $i,j$ is zero. Then $|A+C|=1$ forces one of $mp,nq$ to have magnitude one. This contradiction proves that **at least one of the two common powers has magnitude one**. [Exact torus and quotient-ring checks](../experiments/round23_ac_proof_power.py).

In Howie's two-generator quotient from Round 18, equality of the common powers now expresses one generator in terms of the other. Its abelianization is infinite cyclic with relation vector $\pm(m,-n)$, so the group is infinite cyclic with this kernel in the free group on the two roots. Killing $X^mY^{-n}$ gives exactly the same kernel. The Magnus normal-closure theorem makes the original relator conjugate, up to sign, to this two-block word. Thus a cyclic survivor has a representative $T_L\,\sigma^{-1}(T_R)^{-1}$ up to cyclic conjugacy and inversion, where $\sigma$ denotes the index shift. The equality of the common powers was in the subgroup quotient supplied by Howie's theorem. The free middle equation is tested in a different group. [Round 18 statement and sources](round-18-ac-proof.md#the-cyclic-power-branch).

There is also a one-wing restriction from (1). Set $z=1$. For $|C|\ge2$, reducing modulo $[|C|]_w$ kills $\partial_bT_R=[C]_w$, and forces $\partial_a T_L(1,w)$ to be a unit in the integral quotient ring. For $C=0$ it must be a Laurent monomial with coefficient $\pm1$. Interchanging the variables gives the reverse restriction. For example, if the cyclic core of the stripped left generator is $a^m$ with an arbitrary conjugating stem, the specialization is $m$ times a monomial. Thus $|m|\ge3$ is excluded at arbitrary stem length. At $|m|=2$ the opposite charge must have magnitude one. The quotient-ring replay uses determinants of integral multiplication matrices and accepts the monomial unit controls. [Replay](../results/round23_ac_proof_power.json).

## Repeated paths in a cyclic wing

If the individual $t$-letters of $\eta$ alternate in sign, their prefix heights lie in $\{0,\epsilon\}$, $\epsilon=\pm1$. Then $\eta$ is a word on $u,t^\epsilon u t^{-\epsilon}$. Its zero $u$ exponent and area $\pm1$ imply opposite exponent sums of magnitude one on these two generators. Applying the conjugated-overlap exclusion just proved, with wings $T_L^\epsilon,T_R^\epsilon$, is impossible. Thus a survivor uses at least four $t$-letters and their signs do not alternate.

Strip the two stable end powers of $T_L$, and write its remaining reduced word $SDS^{-1}$ with $D$ cyclically reduced and nonempty. Call $r=|S|+|D|$ its radius. The fixed subgroup $H$ has a root $b$-loop, a path labelled $S$, and a circle labelled $D$ at its far end. Orienting the circle by inversion and stripping stable end powers amount to replacing $t$ by $u^p t^{\pm1}u^q$ in the source. These changes preserve zero exponent sums, absolute area, and alternation of the individual $t$-letters. In particular one can fix the sign of the left generator and allow both signs on the right. The same description with stable letter $a$ applies to the shifted right generator $VJV^{-1}$. Both normalized words have at least two extreme occurrences by Round 17 and the two-block description. The parity of the number of extreme letters is the parity of their signed sum. Since $A+C=\pm1$, precisely one side has even count. [Singleton exclusion](round-17-ac-proof.md).

Attach $P,Q$ paths to $H$. The right word must go between their endpoints, and the resulting left closure must be zero in $H_{\rm ab}$. **Both $V$ and $J$ must each be readable from at least two distinct vertices of this marked graph.** To see this, view paths as sequences of root $a$-steps and remote excursions $V J^e V^{-1}$. The partial action of each word on vertices is injective. If $V$ has only one start, every excursion is closed there and all the $J^e$ paths cancel as chains since their exponents sum to zero. The base $a$-steps then form a closed chain of total exponent zero in a single $a$-component, and cancel as chains too. The same argument applies if $J$ has only one start and acts as a loop. If its single edge in the partial action has distinct endpoints, the only excursions use this edge with exponents $\pm1$. Transporting the edge back by $V$ yields one bridge between vertices of the base layer. When they lie in distinct $a$-components the excursions alternate in sign. If they are in the same component, the paired uses of the bridge cancel as chains. The remaining $a$-steps have total exponent zero and boundary just the two path endpoints. On a line this forces equal endpoints, and on a circle it forces equal endpoints by reduction modulo the circle length. The chain then vanishes in either case.

In every zero-chain case, $P,Q$ have the same endpoint and the closed path $PQ^{-1}$ has zero homology, since the left closure does. This is impossible in a proper subgroup graph. The word $PQ^{-1}$ is conjugate to $[a,b]$. In its four-edge closed lift, zero chain makes opposite $a$-edges identical and opposite $b$-edges identical. This forces both loops at a single vertex. A connected folded graph containing the entire two-petal rose there is that rose itself. The excluded singleton case is the only canonical graph here that equals the rose. One may make this argument in the complete Schreier graph so that the conjugating path is always defined. Attached trees do not change the fundamental group.

Consequently, if $M(H)$ is the maximum length of a reduced path with two distinct starts (infinite if there is no maximum), then $r_{\rm right}\le2M(H)$. Interchange sides by replacing $P,Q$ with their inverses and swapping $a,b$. In particular **the shorter wing has a repeated path of length at least half its own radius, rounded up**. This restriction is independent of word length.

## Checking an unrestricted opposite cyclic wing

The off-diagonal product of the marked graph with itself recognizes exactly its repeated paths. For every fixed graph used below, the programs check that each component is a tree or has one circuit. In a spanning tree of such a component a reduced path is either simple or crosses the omitted edge repeatedly in one direction. Its words are therefore isolated words and families $e v^k f$, $k\ge1$. For stems, keep the induced partial maps and the endpoint letters. For cycles also keep the clipped count of extreme letters and the exact extreme exponent $C=\pm1-A$. A nonzero exponent slope along $v$ determines $k$ for a specified $C$. At zero slope the powers of the partial map are eventually periodic. This exhausts arbitrary opposite lengths. For recognizing a lower length cutoff, saturate the length at one past that cutoff before detecting repetition.

For a stem and circle map, use two copies of the marked graph's vertices. In the base layer an $a$-edge contributes abstract $u$, the stem joins the two layers, and a complete circle action in the remote layer contributes $t$. Read the path from the $P$ endpoint to the $Q$ endpoint. In the integral Heisenberg group it must have coordinates $(0,0,-(A+C))$. The program tests the spanning-tree path coset against that target using integer subgroup elimination. A pass is only a necessary condition. This construction can discard the left winding and the equality of the two abstract words. [Circuit families and two-layer test](../experiments/round23_ac_proof_periods.cpp).

The independent implementation extends reduced words directly as partial maps. For cycles it tracks the exact $b$-exponent. If the largest off-diagonal component has $N$ vertices, every prefix of a reduced word ending at charge $C$ has absolute charge at most $|C|+2N$. Indeed the entry and exit paths have total effect bounded by $2N$, a partial lap costs at most $N$, and the charges at complete laps are monotone between the entry and exit levels. Using the spanning-tree cut at a repeated crossing, each prefix inside a lap lies within $N$ of some crossing, whose charge lies between the first and last crossing charges. The first and last crossings are within $N$ of the corresponding endpoint charges. For each surviving pair this verifier builds the ordinary graph product with the literal right graph and uses a determinant test for the Heisenberg path coset. Both implementations accept the target manufactured from $T_L=$ `aabA`, $T_R=$ `baB`, $\eta=$ `bbaBAB` in abstract letters $a=u,b=t$. [Independent counter and product graph](../experiments/round23_ac_proof_verify_periods.cpp).

## A subgroup test after killing powers

In a free product $G=\langle a\mid a^d\rangle *\langle b\mid b^e\rangle$, with each order at least two or infinite, a conjugate of $[a,b]$ can belong to $K'$ only when $K=G$. Use the Schreier graph of $K$ in $G$ with the lifts of the power relations attached as 2-cells. If the four-edge commutator loop is zero in homology, its two positive-oriented $b$-edges, taken with opposite coefficients, must be the same edge. Indeed a boundary on a $b$-cycle of length $l$ is an integer multiple of $e/l$ times its whole cycle. Two distinct edges with opposite coefficients on the same cycle cannot have that form. If they are on different cycles, a single edge cannot have that form either, including when $l=1$ and $e\ge2$. For infinite order the boundary has no $b$-edges at all. Apply the argument also to $a$. The resulting loops at one vertex make the transitive coset action trivial.

For a cyclic solution in any of these free products, $L\in\langle b,T_L\rangle'$ and $R\in\langle a,T_R\rangle'$. Hence the join of $\langle b,T_L\rangle$ with $P\langle a,T_R\rangle P^{-1}$ must be the whole group, since its derived subgroup contains $PQ^{-1}$. More particularly, when the left wing reduces to a power of $b$, $L=1$ and $P^{-1}Q\in\langle a,T_R\rangle'$. It follows that $\langle a,T_R\rangle=G$. In this event $T_R$, after stripping end $a$-powers, is one $b$-syllable generating $\langle b\rangle$. In free-product normal form, if the remaining word begins and ends in the $b$-factor, so does each of its nonidentity powers, since cyclic reduction either retains the outside conjugation or joins the two end syllables without cancelling them. In an expression of $b$ by this word and $a$, the intervening nonidentity $a$-syllables therefore cannot cancel. Some power of the stripped word must equal $b$. Its centralizer condition puts it in the $b$-factor.

For example, with an arbitrary stem conjugating the pure extreme square, set $a^2=1$ and keep $b$ infinite. The opposite stripped projection must literally be $b$ or $B$. The two orientations give respective targets `bbaBaB` and `BaBabb` in $C_2*\mathbb Z$, writing $a=a^{-1}$. A separate finite check uses that a nontrivial excursion reads the entire canonical generator in the target. It enumerates through the target length six. A second implementation evaluates the short words projectively using $a:z\mapsto-1/z$, $b:z\mapsto z+3$ and compares matrices. Both return just $b,B$ with their abstract preimages. [Free-product parsing](../results/round23_ac_proof_torsion.json), [matrix and resultant replay](../results/round23_ac_proof_verify_power.json).

## A monomial opposite derivative at determinant two

Orient the cyclic generator so $A=2,C=-1$. If $\partial_b T_R$ is a Laurent monomial, its specialization at $z=1$ gives $\partial_b T_R=-z^h w^{-1}$. In either orientation the free equation then forces
$$
             \partial_a T_L=w^l(1+zw^{-1})\qquad(l\in\mathbb Z).
$$
In particular a conjugated extreme square with arbitrary stem and stable end powers cannot occur opposite a wing with monomial extreme derivative. Its own derivative is divisible by $1+z$.

Here is the descent that restricts the source coordinate $f$. The right substitution on the Laurent ring is invertible. Relative to it the left substitution has integral matrix $M$ with determinant two and trace $(D-E)/C=2$ or $4$, using $|2+D-E-C|=1$. After absorbing Laurent units from the target and the right derivative into $F$, equation (1) requires $\sigma(F)\mid 1+F$ where $\sigma$ is the ring substitution of $M$. Its exponent lattice has index two. Let $\chi$ be the nonidentity character of the quotient lattice, acting on monomials by signs. If $F-\chi F\ne0$, it is divisible by $\sigma(F)$ and its Newton polygon lies in the polygon of $F$. A two-dimensional polygon for $F$ is impossible since the area of its image under $M$ doubles and Newton polygons add under multiplication. A segment is also impossible because the segment in the product must contain a translate of its $M$ image, whereas neither characteristic polynomial $x^2-2x+2$, $x^2-4x+2$ has a rational eigenline.

Thus if $F$ has at least two terms, $F=\chi F$ and $F=\sigma(G)$. The quotient of $1+\sigma(G)$ by $\sigma^2(G)$ is invariant under $\chi$ as well, giving $\sigma(G)\mid1+G$. Iteration puts every support difference in $\bigcap_j M^j\mathbb Z^2$. This subgroup is carried bijectively to itself by $M$. Rank two would give determinant of magnitude one and rank one would give a rational eigenline. Hence $F$, and also $f$, have just one term. Its sign is $f(1,1)=-1$.

Write that term $-u^v t^j$. In the original orientation, specializing (1) at $w=1$ gives the exponent pair $\{-2-2j,h+v+(E-2)j\}=\{0,1\}$. Thus $j=-1$, $v=E-h-1$, and substitution gives the claimed shape. In the reversed orientation the target is $zw^{-2}$ and the multiplier on the right is $z$. The exponent pair is $\{1-2j,1+h+v+(E-2)j\}$. This gives $j=0$, $v=-1-h$ and the same shape. The factor $1+zw^{-1}$ does not vanish identically on $z=-1$. [Literal area controls](../results/round23_ac_proof_monomial.json).

## Cyclic radius census

The following are cumulative counts of normalized, oriented-circle representatives in *each* orientation. A fixed word is counted once up to inversion. An admissible pair must pass in both directions. The preliminary test allows an unrestricted opposite wing. Running it again with the additional requirement that the opposite radius exceed ten eliminates every preliminary survivor through radius fifteen. Radius ten itself has no preliminary survivor in either orientation. These two statements together exclude either wing having radius at most fifteen, with no upper bound on the other wing, the stable end powers or the abstract word.

| Maximum radius | Fixed words per orientation | Preliminary, original | Preliminary, reversed |
|---:|---:|---:|---:|
| 10 | 143,931 | 0 | 0 |
| 12 | 1,561,107 | 3 | 1 |
| 13 | 5,081,904 | 7 | 2 |
| 14 | 16,441,455 | 7 | 7 |
| 15 | 52,911,594 | 10 | 12 |

The radius-fifteen shell adds 36,470,139 words per orientation. Its three original and five reversed preliminary survivors all fail refinement. A separate transfer count agrees with the streamed domain size, and the two graph implementations return identical lists of words. [Cumulative radii through fourteen](../results/round23_ac_proof_radius.json), [radius-fifteen shell and refinement](../results/round23_ac_proof_radius15.json).

Here and below “reversed” means interchange the wings, invert the offsets and rename the letters. The resulting marked words are `aaBAb` and `aaBBAbb`. In that orientation the two terms in (1) have relative multiplier $z$, and the target is $zw^{-2}$. In a radius shell where all smaller wings have already been excluded, one can first discard any fixed graph lacking two reads of a word of length $\lceil r/2\rceil$. This uses the repeated-path theorem with the other radius at least $r$.

## Unbounded gaps between extreme letters

Write the stripped fixed wing as $a^{e_1} b^{k_1}a^{e_2}\cdots b^{k_{n-1}}a^{e_n}$ with $e_i\in\{-1,1\}$. These $n$ individual extreme letters include both copies of a conjugating stem. An intervening exponent can be zero when the neighboring extreme signs agree. Invert to choose $A=\sum e_i\ge0$, keeping one of the two inverse patterns when $A=0$.

The fixed subgroup can be enlarged. Every genuine left word still lies in the derived subgroup of the enlargement, since it has zero winding in both abstract generators. For a signed pattern, a modulus $d$ and gap residues, give the root a $b$-loop, insert the signed $a$-edges in sequence, insert a $b$-circle of length $d$ at every internal gap, and leave that circle at the prescribed residue. Return to the root at the last edge. Fold and attach the $P,Q$ markings. This graph contains the actual wing for **all integer choices of the gaps in the cell**. The area required of the opposite abstract word uses the actual $A$, even if the graph accepts words of other charges.

On every proper such graph the two-read test and the two-layer path test apply. Track the opposite core's signed $b$-exponent modulo an integer, the first and last letters, presence of an $a$-letter and a clipped count of individual $b$-letters. This is a finite automaton for reduced paths of arbitrary length. A pure $b$-power core has its exact exponent prescribed by $C$ and is impossible at $|C|\ge3$ by the one-wing unit test. A graph equal to the rose is recorded as a pass. If more than two loop weights occur, the primary test may use the finite Heisenberg group modulo five, retaining a necessary condition. The independent computation folds loops for the reference word and conjugates of $b^d$ by its successive prefixes, extends words from the other end and builds the literal graph product. The two implementations use the same manufactured equality as a positive control. [Residue graph](../experiments/round23_ac_proof_skeleton.cpp), [independent graph and product](../experiments/round23_ac_proof_verify_skeleton.cpp).

| Extreme occurrences | Period | Tested orientation/residue cells | Preliminary passing cells, primary / independent |
|---:|---:|---:|---:|
| 2, equal signs | 4 | 8 | 0 / 0 |
| 3 | 4 | 128 | 31 / 31 |
| 4 | 3 | 540 | 22 / 22 |
| 4, refined survivors | 6 | 176 | 5 / 4 |
| 6 | 2 | 2,304 | 645 / 644 |

**Two extremes.** Opposite signs give $A=0$ and containment in $\langle b,a^\epsilon b a^{-\epsilon}\rangle$. This is the radius-two graph already excluded with the same $A$. More generally that argument excludes all alternating signs of even length, for arbitrary gaps. Equal signs are the eight tests in the table. Hence two extremes at either end are impossible. [Primary receipt](../results/round23_ac_proof_two_primary.json), [independent receipt](../results/round23_ac_proof_two_independent.json).

**Three extremes.** Monotone signs are excluded in all cells. For mixed signs take $A=1$, so $C=0$ or $-2$. When $C=0$ the signed profile $\partial_a T_L(1,w)$ is a monomial. Stable powers merely translate the profile. For signs $+-+$ the two nonzero gaps preclude cancellation of the negative term with either positive term. For $++-$ or $-++$ the two gaps must be $k,-k$, with $k\ne0$. For example in the first case the profile is $1+w^{k_1}-w^{k_1+k_2}$ and $k_2\ne0$.

For $|k|=1$ use the radius census. Otherwise write $d=|k|$. On a labelled path retain every $a$ and retain precisely those $b$-edges that go from height $h$ to $h+1$ with $h$ in a selected residue class modulo $d$. A negative edge traverses the same geometric edge backwards. Heights here measure $b$-exponent. Each copy of the stripped fixed wing has zero net height, and the gaps $k,-k$ compress to $\pm1,\mp1$ from *every* starting height. The stable end powers can first be removed in the left generating pair because the left path is in $\langle b,X\rangle'$ for stripped $X$. In a word in $b,X$ representing this path the $X$-winding stays zero. The surviving single $b$-steps have signed sum zero, since the original stable steps walk a closed line path and each $X$ returns to its starting level. Thus the compressed left path is still in $\langle b,X'\rangle'$. On the right both generators have height zero, so every copy of the right generator gives the same compressed word from its marked starting height, and the same abstract word gives the right path. Its stable pre- and post-powers can be stripped by a change of source generators preserving the required area. An opposite generator with no surviving $b$ would make the right word trivial and force a conjugate of the basic commutator into the proper fixed subgroup's derived subgroup. This is impossible by the edge argument.

Select the residue of zero in the original orientation and the residue of $-2$ in the reversed orientation. This gives compressed markings `AbaB, AAbaaB` and `a, aaBAb`, respectively after free reduction. Both offset differences are conjugates of basic commutators. The four unit-gap words and both orientations give eight fixed graphs. Both solvers reject all eight at $C=0$ with the relaxed opposite minimum of one extreme. Consequently any three-extreme survivor has mixed signs and $C=-2$ after this normalization. [Period-four cells](../results/round23_ac_proof_three_primary.json), [independent cells](../results/round23_ac_proof_three_independent.json).

For the remaining mixed three-extreme case, the opposite wing has at least eight extreme letters. At $C=-2$, specialize at $(1,-1)$ to require the signed sum of the three fixed steps at alternating $b$-heights to be $\pm1$. Both implementations retain 31 of 72 parity-compatible period-four cells and 95 of their 279 period-twelve lifts. All but one of those 95 have a sign-changing gap equal to zero modulo twelve. The exception is reversed $++-$ with gap residues $(0,10)$. Each test accepts a manufactured shared conjugator against an opposite wing containing eight extreme letters. [Primary three-extreme cells](../results/round23_ac_proof_odd_primary.json), [independent replay](../results/round23_ac_proof_odd_independent.json).

The remaining exception disappears when the opposite signed charge is tracked modulo the gap period itself. Repeat the proper-graph test with minimum opposite count eight, giving each opposite $b$-step its sign in $\mathbb Z/d$. This retest also removes the exceptional cells from the independent sweeps of odd gap periods. The graph for a sign-changing gap divisible by $d$ folds adjacent inverse extreme edges together, so the enlarged subgroup can equal the rose there. Both algorithms retain exactly these cells after refinement. The manufactured reversed control uses fixed wing `aaBBA`, internal gaps $(0,-2)$ and a genuine eight-extreme opposite word of charge $-2$. [Odd-period primary census](../results/round23_ac_proof_gap_primary.json), [independent odd-period census](../results/round23_ac_proof_gap_independent.json), [primary charge retests](../results/round23_ac_proof_gap_charge_primary.json), [independent charge retests](../results/round23_ac_proof_gap_charge_independent.json).

For each $d$ in $\{3,4,5,7,11,12,13,17,19\}$, at least one gap between opposite extreme signs must be divisible by $d$. Both implementations tested the full residue pairs at 13, 17 and 19 and repeated every noncollapsing exception with charge modulus $d$. The exact admissible set for these tests is determined by the position of a zero residue at a sign change. There are $8d-2$ admissible orientation/residue cells out of the full $6d^2$ domain. This count follows by choosing the only sign-changing gap for $++-$ and $-++$, and either sign-changing gap for $+-+$. [Primary larger periods](../results/round23_ac_proof_gap_large_primary.json), [independent larger periods](../results/round23_ac_proof_gap_large_independent.json), [full set equality and integer bounds](../results/round23_ac_proof_gap_summary.json).

| Gap period | 3 | 4 | 5 | 7 | 11 | 12 | 13 | 17 | 19 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cells allowed by all tests at that period | 22 | 30 | 38 | 54 | 86 | 94 | 102 | 134 | 150 |

All sign-changing gaps are nonzero integers by free reduction. For $++-$ or $-++$ the unique such gap is a nonzero multiple of **19,399,380**. The stripped length is at least 19,399,383, and the radius is at least 9,699,692 because $r=(|SDS^{-1}|+|D|)/2$ with nonempty cyclic core $D$.

For $+-+$ distribute the pairwise coprime moduli $12,5,7,11,13,17,19$ between the two nonzero gaps. If their two assigned products are $u,v$, the sum of the two absolute gap lengths is at least $u+v$. The smallest such sum is $4,199+4,620=8,819$. Enumerating all assignments and separately scanning divisors of the product give the same minimum. The stripped fixed word begins and ends in a positive $a$ and is already cyclically reduced. Hence **every three-extreme wing in a cyclic ordinary repair has radius at least 8,822**. The arithmetic minimum concerns the residue conditions alone.

**Four extremes.** Encode the three gap residues with the first gap as the least significant base-$d$ digit. After the period-six step the primary survivors $(e,\mathrm{code},o)$ are $(++-+,41,1),(++-+,181,1),(+-++,146,0),(+-++,41,1),(+-++,181,1)$. The checker eliminates the orientation-zero row already. The alternating-count refinement below retains only $C=-1$ in both calculations. In all five cells $A=2$ and the stripped left word equals $a^2$ in $\langle a\rangle * C_6(b)$. Write the raw right word there as $a^p W a^q$ with stripped $W$. For even $A$, (1) at $z=-1,w=1$ requires $\partial_bT_R(-1,1)=\pm1$. Impose this signed alternating count modulo six along with the ordinary charge. To read $W$, take the subgraph of the reduced-word automaton that can reach each accepted state. Starting at the identity, assign each reached vertex its path product in the free product, checking every edge, including all revisits. A consistent assignment makes the endpoint value exact for all words in that state. Join the resulting stem, core and inverse stem and strip the stable ends. The independent calculation prepends letters and propagates any ambiguity to descendants. It keeps the signed opposite charge modulo six, the same period as the projected syllable. [Primary action pairs and projections](../results/round23_ac_proof_projection.json), [independent projection](../results/round23_ac_proof_verify_projection.json).

| Orientation | $W$ in the free product | $E\bmod6$ | Final obstruction |
|---|---|---|---|
| Original | $b^2a^{-1}b^{-1}ab^{-2}$ | 2, 4 | Alexander character modulo 2 |
| Reversed | $b^{-1}$ | 4 | Alexander character modulo 9 |
| Reversed | $b^{-1}$ | 2 | Eight-point outer donor |

To use the projection on derivatives impose $z^6=1$, $1+w+\cdots+w^5=0$. Both $b^6-1$ and the abelian $b$-derivative of $b^6$ vanish here. For the stripped left word, $D=0\pmod6$ and $\partial_a=1+z$. The raw left word can carry stable end powers, a point that requires a simultaneous change in both source substitutions. Replace $t$ by $u^{-i}tu^{-j}$ to remove the two ends $b^i,b^j$ of the left word. This preserves the common free equations, $A,C$, and $D-E$. Its effect on the raw right word is multiplication by stable powers, already allowed by $p,q$. The two-block relator changes only by conjugacy, since left and shifted right stable letters are the same. Now $|A+D-E-C|=1$ gives $E=2,4\pmod6$. For the reversed and original rows respectively the raw right derivatives are $-z^pw^{-1}$ and $z^p(w-w^{-1}-z^{-1}w)$. The unknown source coordinate has 36 coefficients after reducing its two exponents modulo six. The target ring has rank 30. Adjoin the augmentation $f(1,1)=-1$ as a separate integer equation before solving. The receipt gives an explicit linear functional annihilating every column but separating the target in each of the 18 excluded systems. The independent verifier obtains columns from lattice walks for the individual translated commutators, checks all 648 columns, and tests reachable targets. [Separating characters](../results/round23_ac_proof_residual.json), [independent replay](../results/round23_ac_proof_verify_residual.json).

For the last row use the donor with $x=(2,5,0,1,3,6,7,4)$, $y=(0,1,3,4,2,6,7,5)$ in zero-based one-line notation. The fixed Wirtinger relator $B$ evaluates to the identity and $y^6=1$. In indexed letters $a=x^{-2}yx^2,b=x^{-1}yx,c=y$, the possible cyclic relator, up to conjugacy and inversion, evaluates as $b^p a^{-1} b^{2-p}c^{-2}$. All six values have cycle partition different from the wrong donor $A$. The independent replay computes both permutations literally and accepts the conjugacy controls. Thus **four extreme occurrences at either end are impossible for an ordinary repair in the cyclic branch**, allowing arbitrary gaps, stems and abstract conjugator. The last row uses the required outer donor equivalence. [Primary period cells](../results/round23_ac_proof_four_primary.json), [independent period cells](../results/round23_ac_proof_four_independent.json).

**Six extremes of high signed charge.** Put $q=|A|\in\{2,3,4,6\}$. At every nonidentity $q$th root of unity $z$, the left derivative at $(z,1)$ vanishes and the opposite derivative must be an algebraic unit. The nonidentity roots have order two, three, four or six. Their cyclotomic integer rings are the integers, the Gaussian integers or the Eisenstein integers, whose units all have absolute value one. Let $v_i$ count signed right $b$-steps at prefix $a$-height congruent to $i$ modulo $q$. Subtract the constant vector with entries $-\operatorname{sign}(A)$ from $v$. This changes only its trivial Fourier coefficient, which now equals $A+C=\pm1$. Parseval gives squared norm one. Thus the full residue profile is constant $-\operatorname{sign}(A)$ except for a single correction $A+C$ at one position. At $A=0$ specialization forces a single signed monomial even before imposing a period. For example the one-variable unit test alone on monotone six-extreme wings admits 720 of 3,125 gap assignments modulo five and 2,340 of 16,807 modulo seven. [Integral multiplication test](../results/round23_ac_proof_axis.json), [independent resultant check](../results/round23_ac_proof_verify_axis.json).

Impose the profile modulo two on the accepting stem/core states. Track the current $a$-phase modulo $q$ and toggle the corresponding bit at each $b$-letter. Concatenation rotates the second mask. The independent construction propagates masks by prepending letters. At period two, 8 of 64 cells of charge six and 111 of 384 cells of charge four survive the initial subgroup test. The profile leaves respectively 1 and 16, with the very same cells in both implementations. Subdividing each of their five gap coordinates modulo four gives 544 cells. **Both subgroup tests reject all 544**. This excludes all six-extreme wings of absolute charge four or six, for arbitrary integer gaps and unrestricted opposite wing and conjugator. Consequently the even side of a cyclic repair must have at least six extremes, and if it has six its signed charge must have magnitude zero or two. The odd side has at least three. [Six-extreme stages](../results/round23_ac_proof_six_stages.json).

## A square in the period-six quotient

There is a stronger obstruction that has **no restriction on the number of extreme occurrences**. Suppose a fixed wing has signed extreme charge two and, in $G=\langle a\rangle*C_6(b)$, its value is $b^i a^2 b^j$. Invert to cover charge minus two. Then this wing cannot occur in a cyclic ordinary repair. In particular this subsumes all five terminal four-extreme cells above and covers longer wings with the same projection.

Normalize the stable ends simultaneously in the source, as in the four-extreme test. Put $H=\langle b,a^2\rangle$. The projected left word belongs to $H'$. The projected right generator is still unknown. Represent its stripped nonempty normal form by $SJS^{-1}$. Use individual $a,A$ and single nonzero $b$-syllables $1,\ldots,5$ in normal forms. First strip inverse end $a$-letters and inverse end $b$-syllables until the ends cease cancelling. When both remaining $b$-syllables are in the same factor and have nonzero sum modulo six, successive copies join there with no loss of any $a$-letter. Retain the special case of a core consisting of a single $b$-syllable. A projection with no extreme letter would give $C=0\pmod6$, whereas here $C=-1,-3$.

Start with the two-cycle of $a$ and the root $b$-loop. Attach the marked tails and complete each $b$-component to its cyclic action. The coset graph contains all reduced normal forms of $P^{-1}HQ$. In one construction this follows by folding the word loops for $b,X$ and the two marked paths, adding the relations $b^6$ at their vertices. Every vertex in the resulting graph has its entire $b$-orbit. Thus reduction of a path label preserves its endpoints, including deletion of powers of $b^6$. A reduced representative of the marked coset has a path because each $H$-word can be read before reduction. The second construction compares cosets by free-product normal forms. For $X=a^2$ membership in $\langle b,a^2\rangle$ is exactly evenness of every $a$-syllable.

Enumerate the partial maps of $S,J$ on this finite graph using the syllable transitions. Keep end letters, $b$-charge, presence of each factor, and the alternating signed $b$-count modulo six. An elliptic core $b^j$ has order $k=6/\gcd(6,j)$. Normalize the right word on the two generators $a,SJS^{-1}$, removing powers of order $k$ if necessary. This removal and free reduction preserve the abstract abelian sums and area *modulo $k$* because the map to the Heisenberg group modulo $k$ kills $t^k$ and all its conjugates. The stripped generator and all its nonidentity powers begin and end in the $b$-factor. Hence intervening nonzero stable $a$-runs survive. The path of a reduced excursion $SJ^e S^{-1}$ is readable along its factors. Any combining of same-factor $b$-syllables can be undone on a complete $b$-orbit. For a hyperbolic core there is no torsion reduction, and testing the area modulo six suffices as a necessary condition. No two-read cutoff is used in this projected calculation. The test allows every stable end power on the right through a change of the abstract stable powers, preserving area and exponent balance.

For each pair test the finite Heisenberg target from the marked endpoints. One implementation collects weights of cotree cycles and tests their subgroup. The second forms all readable signed excursions between the original vertices and walks in the finite Heisenberg cover. Both accept three explicit paths for manufactured offset words. The tests give a single state pair in each orientation, with $C=-1$, empty stem and core consisting of the single syllable $5=b^{-1}$. This state represents just one stripped word because the core has no $a$-letter and adjacent $b$-syllables are combined. Every original right generator therefore projects to $a^p b^{-1} a^{E-p}$. [Relative graph and weighted paths](../experiments/round23_ac_proof_square.cpp), [independent coset parsing and excursion walks](../results/round23_ac_proof_verify_square.json).

The height condition gives $E=2,4\pmod6$. Both indexed outer images have all letters of order dividing six when $y^6=1$. Alongside the eight-point donor above, use a sixteen-point $B$-killing marking. Its two permutations and all separating cycle partitions are in the receipt. For example in the original orientation at $p=3,E=2$ the two-block word is $a^2 b c b^{-3}$, where $a,b,c$ now denote the three indexed conjugates of $y$. The sixteen-point marking separates it from $A$, whose partition is $(2,2,6,6)$. Together the two markings eliminate 23 of the 24 orientation/phase pairs. The remaining reversed pair $p=3,E=4$ has the modulo-nine separating character already checked above. This proves the projected-square obstruction for both orientations and arbitrary ordinary wing lengths. [Donor markings and character](../results/round23_ac_proof_square_donor.json), [independent pointwise verification](../results/round23_ac_proof_verify_donor.json).

## Six extreme occurrences are impossible in a cyclic repair

For the two lower signed charges, intersect residue conditions on the *same five gaps*, the same orientation and the same remaining $C$. A pair of residues lifts to the least common multiple of the two periods exactly when they agree modulo the gcd, coordinate by coordinate. Equal marked graphs in one batch are identified by the full labelled transition table in breadth-first order from the $P$ endpoint, together with the $Q$ endpoint and $A$. The independent implementation constructs its own tables. The primary calculation uses the flow profile at period two. The independent calculation here starts the lower charges from its unrefined period-two subgroup test.

| Stage | Primary $A=0$ | Primary $A=2$ | Independent $A=0$ | Independent $A=2$ |
|---|---:|---:|---:|---:|
| Period two, initially passing | 186 | 340 | 186 | 339 |
| Period two, entering CRT join | 176 | 340 | 186 | 339 |
| Period three, passing | 81 | 396 | 75 | 396 |
| Period four, passing | 30 | 240 | 27 | 190 |
| Period six, compatible input | 1,184 | 4,723 | 1,126 | 4,707 |
| Period six, subgroup test passes | 26 | 387 | 26 | 309 |
| After the projected-square obstruction | 26 | 1 | 26 | 1 |
| Period twelve, compatible input | 65 | 1 | 67 | 1 |
| Period twelve, subgroup test passes | 38 | 1 | 38 | 1 |

The two surviving lists at period twelve have 43 distinct orientation/residue cells in their union. Both subsequent implementations check the union. [Cell lists](../results/round23_ac_proof_low.json), [checkpointed CRT and subgroup computation](../experiments/round23_ac_proof_low.py).

For each fixed cell read its wing normally in $\mathbb Z(a)*C_d(b)$, for $d=6,12$, and strip its newly exposed stable end powers. This gives 19 distinct oriented fixed words at six and 21 at twelve. Apply the marked subgroup construction of the preceding section to $H=\langle b,X\rangle$ for the resulting fixed $X$. For the independent coset test, every nonidentity power of $X$ starts and ends in the $a$-factor. Between such powers any nonidentity $b$-separator survives. One can therefore parse membership in $H$ by trying paths consisting of whole powers and intervening $b$-syllables. The cyclic syllable length of a hyperbolic power grows at least linearly in the absolute exponent, and a finite elliptic power has period at most $d$. For a conjugate of an $a$-power, the number of individual $a$-letters grows at least linearly as well. These facts justify the parsing bound in the verifier. Neither graph solver bounds original word length.

In every projected case that passes a charge, the right stem is empty and its core has only the single syllable $b^C$, $C=\pm1$. Use the literal projected derivative of $X$ and $z^p[C]_w$ in the ring defined by $z^d=1$ and $[d]_w=0$. The source coordinate has $d^2$ coefficients, with augmentation $-(A+C)$. The possible $E$ satisfy $|A+D-E-C|=1$ modulo $d$. The same height condition is imposed separately for each orientation and each choice of stable ends. Test the two-block relator in five explicit donor markings. If the phase still survives, also test the coupled action $v\mapsto L v R^{-1}$ on five-point permutations, requiring the abstract Heisenberg tag modulo six. The independent verifier reads donor permutations point by point, evaluates each separating character on literal translated-commutator paths, and walks the five-point orbit with its tag. It accepts the corresponding manufactured targets and donor conjugacy controls.

| Projection period | Phase triples | Donor exclusions | Fox character exclusions | Mixed orbit exclusions | Left for next test |
|---:|---:|---:|---:|---:|---:|
| 6 | 444 | 415 | 9 | 5 | 15 |
| 12 | 984 | 965 | 7 | 2 | 10 |

Here a phase triple consists of $C,E,p$ for a specific oriented fixed projection. Before comparing different periods, account for the change of source generators. Removing $b^i,b^j$ from the fixed ends subtracts $i$ from the raw opposite $p$ and $i+j$ from its raw $E$. Applying the two lists jointly leaves 36 raw phase triples in 28 period-twelve cells. All ten remaining normalized period-twelve cases have reversed orientation and $A=0$. [Phase decisions and dual characters](../results/round23_ac_proof_images.json), [independent orbit and winding checks](../results/round23_ac_proof_verify_phases.json).

### Finite markings killing the middle relator

For a remaining reversed case the projected middle relator is
$$
 h=b^p a^C b^{E-p} X(c,b)^{-1},\qquad
 (a,b,c)=(x^{-2}yx^2,x^{-1}yx,y).
$$
A marking killing $h$ must give conjugate images of the two middle donors $B,C_{\rm donor}$ for a repair to exist. To distinguish them, take blocks indexed by $j\bmod N$. Let $x$ move a point to the next block unchanged and let $y$ act in block $j$ by $g_j\in\mathrm{PSL}_2(\mathbb F_q)$. Thus $c,b,a$ act there by $g_j,g_{j+1},g_{j+2}$. Choose a periodic orbit of
$$
 g_{j+2}=\left(g_{j+1}^{-p}X(g_j,g_{j+1})g_{j+1}^{p-E}\right)^C .
$$
Since $C=\pm1$, this kills the displayed relator. Every $g_j$ has order dividing twelve, so the same marking kills every actual relator with that projected phase. This search for periodic seeds need not be exhaustive. Each seed is a complete positive certificate of a separating marking.

Both donor words shift the blocks by minus one. Their $N$th powers act separately on the blocks. At different starting blocks these lap products are cyclic permutations of the same list of matrices, hence conjugate. Conjugating a donor in the projective matrix wreath product can only conjugate and permute its lap products. The square of the trace of a determinant-one representative is therefore a conjugacy invariant, also invariant under inversion.

| Reversed $X$ | $C$ | $E$ | $p$ | Field $q$ | Blocks $N$ | Trace squares for $B,C_{\rm donor}$ |
|---|---:|---:|---:|---:|---:|---:|
| `aaBAA` | 1 | 9 | 10 | 13 | 14 | 4, 3 |
| `aaBBBBBAA` | −1 | 9 | 7 | 13 | 14 | 4, 3 |
| `aabAA` | −1 | 3 | 1 | 13 | 14 | 4, 3 |
| `aabbbbbAA` | 1 | 3 | 10 | 13 | 14 | 4, 3 |
| `aBabbAA` | −1 | 3 | 0 | 193 | 64 | 1, 162 |
| `aaBBAbA` | 1 | 9 | 9 | 193 | 64 | 1, 162 |
| `aBabbAA` | 1 | 1 | 1 | 241 | 242 | 240, 4 |
| `aaBBAbA` | −1 | 11 | 0 | 241 | 242 | 240, 4 |
| `aBabbAA` | −1 | 3 | 8 | 47 | 8 | 1, 32 |
| `aaBBAbA` | 1 | 9 | 5 | 47 | 8 | 1, 32 |

The matrix implementation replays every block of $h$, the order constraint, both donor laps and a conjugacy control. The independent implementation treats the blocks as fractional-linear maps on $0,1,\infty$. It checks both identities at all three points in each of 684 blocks and reconstructs each lap's projective trace invariant from the three images. The ten markings cover the whole remaining period-twelve list. Therefore **a cyclic ordinary repair cannot have exactly six extreme occurrences in either wing**, at any signed charge, gap length or conjugator length. For $A=0$ some terminal obstructions use the required middle conjugacy modulo $h$, and some other exclusions use an outer donor. [Seeds and trace invariants](../results/round23_ac_proof_periodic.json), [block certificate](../certificates/round23_ac_proof_projective.json.gz), [independent projective-line replay](../results/round23_ac_proof_verify_periodic.json).

## Eight extreme occurrences of signed charge four, six or eight

For $A=6$ use the six-residue flow profile. For $A=4,8$ use four residues. More generally if $q$ divides $A$ and $q$ is two, three, four or six, subtract the constant vector with entries $-A/q$ from the signed opposite flux vector. Its trivial Fourier coefficient becomes $A+C=\pm1$. Each other coefficient has absolute value one by the same cyclotomic unit argument used for six extremes. The integral vector therefore has squared norm one. Reducing this necessary profile modulo two gives the acceptance mask for the opposite stem/core states.

| Normalized $A$ | Sign patterns | Period-two cells | Passing primary / independent | After flow, primary / independent | Period-four lifts per implementation | Passing either |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 28 | 7,168 | 2,021 / 2,021 | 205 / 205 | 26,240 | 0 |
| 6 | 8 | 2,048 | 312 / 304 | 22 / 22 | 2,816 | 0 |
| 8 | 1 | 256 | 32 / 32 | 32 / 32 | 4,096 | 0 |

Each retained cell has $2^7$ lifts, covering every choice of seven integer gaps with the specified parities. For charge four, both implementations keep both possible opposite charges $-3,-5$ in all 205 period-two cells. Subdivision modulo four eliminates every lift even with this choice of charge. [Primary charge-four profile](../results/round23_ac_proof_eight_four_primary.json), [independent profile](../results/round23_ac_proof_eight_four_independent.json), [primary refinement](../results/round23_ac_proof_eight_refine_primary.json), [independent refinement](../results/round23_ac_proof_eight_refine_independent.json). Thus **an eight-extreme wing in a cyclic repair has signed extreme charge zero or of magnitude two**, with arbitrary gaps, opposite wing and conjugator. As a check on the monotone case, at period three the separate censuses reject all 4,374 cells even before imposing the flow profile. [Period-three primary](../results/round23_ac_proof_eight_three_primary.json), [period-three independent](../results/round23_ac_proof_eight_three_independent.json). The flow tests accept manufactured equalities at charges two, six and eight. [Primary cells](../results/round23_ac_proof_eight_primary.json), [independent cells](../results/round23_ac_proof_eight_independent.json), [positive controls](../results/round23_ac_proof_controls.json).

## Reproduction of Round 22 and computational scope

All 13 Round 22 ordinary-proof receipts reproduced byte for byte in a fresh checkout at `d2dc355ab7a86351e3e74e38af177f585643e6a9`. This includes the refined fixed-wing tests, the 18-periodic marking, the exponent menu, the mixed four-point check and the independent outer replay. [Digests and paths](../results/round23_ac_proof_replay22.json).

The prefix and short-stem certificate was also replayed on a clean overlay of the checkout along with the length-twenty Fox join and both deletion certificates. At each wing limit in the Fox census the two reduced lengths are bounded separately. Counts include both values of $s$. The independent length-twenty implementation first specializes one variable and then matches the full signed edge multisets. It checks both finite markings independently. A second version retains the right words in each bucket and tests the double coset by adjoining the readable conjugates of $a$-powers to the marked left graph. It accepts three manufactured positive double-coset controls and gives the same four counts as the primary program. [Double-coset replay](../results/round23_ac_proof_verify_double.json). The primary program confirms an actual Laurent polynomial equality after every hash match and tests subgroup double-coset membership after both markings. No pair passed this last test in its box. [Independent Fox counts](../results/round23_ac_proof_verify_fox.json), [literal implementation](../experiments/round23_ac_proof_box.cpp).

Two complementary computations bounded the length of the reduced right-hand word $R$ directly. One enumerates balanced ambient words and reconstructs possible generators from their first complete excursion. The other enumerates reduced circuits in the right subgroup graphs and tests possible left substitutions. Both give zero at every even length 8 through 24 and accept an explicit two-wing equality after changing the target. At length 24 the literal enumeration considered 4,786,740,112 balanced words. The circuit enumeration continued through 34, visiting 227,670,016 eligible circuits and making 911,623,266 substitution checks at length 34 alone. The radius bound independently excludes this full length range. In fact two opposite-sign excursions and at least four $t$-letters give $|R|\ge4r_R+2$. Every excursion round-trips the stem, each $t$ traverses the core, and the balanced abstract word has at least two stable letters. The two-block representative has at least $r_L+r_R$ letters in the three indexed generators and has odd length, since its exponent sum is $\pm1$. With both radii at least sixteen these bounds give $|R|\ge66$ and at least 33 indexed letters in that representative. [Direct counts by length](../results/round23_ac_proof_lengths.json), [literal circuits](../experiments/round23_ac_proof_cyclic_cover.cpp).

Wall times below include concurrent activity elsewhere in this session. RSS is the peak sampled for the indicated process tree by the repository guard. It can miss short-lived allocations. For the main length-twenty join the timed process also reported a high-water mark of 16,781,212 KiB. The independent literal replay of the unbounded conjugated-overlap certificate took 34.23 seconds with a process high-water mark of 12,392 KiB. The table gives measurements of individual jobs, without summing overlapping wall times. The larger-period gap censuses shared checkpoints across several guarded queues. The resource receipt records each queue separately. [Main-job runtimes and peak RSS](../results/round23_ac_proof_resources.json).

| Calculation | Wall seconds | Guard peak RSS, KiB |
|---|---:|---:|
| Round 22 reproduction | 138.00 | 68,044 |
| Full Fox join to 20 / independent | 272.32 / 69.85 | 16,465,004 / 65,760 |
| Exact deletion certificate replay | 6.44 | 58,876 |
| Radius 14 primary / independent | 3,978.12 / 3,000.05 | 95,632 / 57,004 |
| Eight extremes, monotone period-three check, primary / independent | 793.96 / 818.13 | 197,684 / 263,956 |
| Eight extremes, charge-four period-two census and flow, primary / independent | 236.29 / 305.91 | 114,468 / 941,536 |
| Three extremes, periods four and twelve with opposite minimum eight | 82.16 / 63.79 | 168,944 / 232,768 |
| Radius 15 shell, primary / independent | 7,138.49 / 5,769.43 | 98,852 / 65,056 |
| Independent Fox, both markings and double coset | 71.75 | 76,540 |
| Eight extremes, charge-four period-four refinement, primary / independent | 883.54 / 939.87 | 432,036 / 571,272 |
| Eight extremes, charge-six/eight profile and period-four refinement, primary / independent | 707.17 / 617.12 | 485,352 / 2,346,940 |
| Four extremes, period-six refinement, primary / independent | 625.33 / 723.51 | 89,208 / 86,688 |
| Six extremes, period-two baseline, primary / independent | 1,134.64 / 1,083.30 | 36,776 / 38,968 |
| Six extremes, high-charge period-four refinement, primary / independent | 47.03 / 98.56 | 103,192 / 112,256 |
| Six extremes, low-charge period-four cells, primary / independent | 2,330.63 / 1,036.90 | 86,588 / 205,244 |
| Six extremes, compatible period-six cells, primary / independent | 1,013.65 / 1,082.72 | 191,208 / 244,232 |
| Period-twelve image graphs, primary / independent | 18.17 / 143.23 | 1,245,752 / 2,635,432 |

## Open directions

The conjugated-overlap branch is closed. The aligned width-two cyclic branch still permits an even side with eight or more extreme occurrences and an odd side with three or more. At exactly eight the remaining absolute signed charges are zero and two. At three occurrences the signs must be mixed, the opposite charge must be $-2$ in the stated normalization, and the wing radius must be at least 8,822. The residue tests force a sign-changing gap to vanish modulo each tested period in this family. A proof that the same alternative holds for infinitely many primes would exclude three extreme occurrences, since a reduced three-extreme word has at most two sign-changing gaps and each is a nonzero integer. For larger even sides, the projective donor recurrence applies whenever the opposite projection is a single unit syllable. Its last two six-extreme witnesses required nonsplit matrices over the field of 47 elements. A proof of emptiness for this entire cyclic branch would still leave wider repairs and other ordinary AC paths to AK(3) open.

## Reproduction

From the checkout root, overlay this round's new files. For just the unbounded conjugated-overlap certificate, run `bash experiments/round23_ac_proof_reproduce.sh branch ../work/branch-replay 1`. This checks the long-stem prefixes, the exhaustive short-stem automaton and the separate literal checker against their published receipts. The driver takes a stage, a writable scratch directory and a worker limit. Python with NumPy and SymPy, a C++17 compiler and OpenMP are required. GAP is optional for checking the independent coset-table index. The driver uses the Round 21 guard with a 64 GiB cutoff for each long job. Run stages sequentially. The radius, residue and image computations cache completed cells or prefixes under the supplied scratch directory. Repeating the same command resumes a stage. The mathematical receipts are compared as JSON values and the Round 22 receipts are compared byte for byte. [Reproduction driver](../experiments/round23_ac_proof_reproduce.sh).

```bash
export PYTHON=dotce-python  # or a Python 3 with NumPy and SymPy
driver=experiments/round23_ac_proof_reproduce.sh
scratch=../work/round23-replay
bash "$driver" core "$scratch" 12
bash "$driver" families "$scratch" 12
bash "$driver" six "$scratch" 12
bash "$driver" radius "$scratch" 20
bash "$driver" lengths "$scratch" 20
bash "$driver" eight "$scratch" 12
bash "$driver" gaps "$scratch" 12

# Optional check of the common deletion quotient modulo <b>.
python3 experiments/round21_memory_guard.py 4 gap -q -b \
  experiments/round23_ac_proof_common.g
```

The `core` stage regenerates the new compressed word certificates and compares their evaluations. The periodic projective witness block is rebuilt from its seeds in the `six` stage. Every claimed exclusion is local to the repair or finite test specified above. This round supplies no ordinary AC trivialization, so there is no new elementary path ledger.
