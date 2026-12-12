# Research round 23

2026-12-02. Four track reports were published. No report exists for the stable-disproof track, and Round 22's open stable cuts (the 36 one-padding schedules of width 11 to 18) remain open. The ordinary AK(3) trivialization and both Andrews–Curtis conjectures remain unresolved. This synthesis was written on 2026-12-12 by the Round 24 coordinator from the four reports; it adds no new results.

## Track reports

| Target | Result |
| --- | --- |
| [Ordinary AK(3) trivialization](round-23-ak3.md) | **All nine energy-17 minima need at least six ordinary products to expose a primitive row.** Both remaining five-product equations on minimum 7, ABAB-07-02 and ABAB-07-05, have no solution. Conjugators are arbitrary, inversions and conjugations between products are free, and intermediate energy is unrestricted. At six products the receiver families AAAAAA, AAAABB, AAABBB and ABBBBB are complete. |
| [Constructive AK(3) search](round-23-ak3-search.md) | 93,962,304 distinct forward cyclic pairs from the complete distance-four layer of minimum 7 were compared with 2,066,830 known-trivial pairs, up to ambient automorphism, row inversion, cyclic conjugacy and row exchange. No match was found. No forward pair has a primitive coordinate or exposes one in a further product with an unrestricted conjugator. All 3,564 first rows have double-replayed strict entries. Coverage is sampled. |
| [Proof of ordinary AC](round-23-ac-proof.md) | The conjugated-overlap branch of the aligned width-two Wirtinger repair is empty: the exact free middle equation excludes magnitudes 1, 2 and 3 at arbitrary wing and conjugator length. The cyclic-power branch remains open. An ordinary repair there needs at least eight extreme occurrences on its even side and three on its odd side, and a three-extreme wing has radius at least 8,822. |
| [Disproof of ordinary AC](round-23-ac-disproof.md) | **Every ordinary trivialization of literal AK(3) uses at least nine single-generator conjugations.** The first ambient primitive in the row subgroup needs at least seven, and simultaneous unimodular primitive slopes need at least eight. Independently of length, each axis needs at least two conjugations. At nine conjugations at least seven multiplications and six occupied internal gaps are required. |

## Joint results

- The nine-conjugation bound and the six-product bound at all nine minima are independent necessary conditions on any ordinary path through those minima.
- Both bounds constrain path shape. Neither is an invariant of the AC class, so neither can by itself show that AK(3) is not AC-trivial.

## Open directions at the end of the round

1. **AK(3) trivialization.** Test the six-product minimum-7 extensions ABABAA and ABABBB, and the complement-centred tree of the AAABAA profile.
2. **Constructive search.** Look for an adjacent exchange in the 93-letter complement of the two length-183 matches, and extend the receiver-changing two-product test.
3. **Ordinary AC proof.** Decide the remaining cyclic-power branch, starting with the three-extreme case through residue conditions at infinitely many primes.
4. **Ordinary AC disproof.** Test mod 4 at the second block of mask `11111001`, which would force seven occupied gaps at nine conjugations.
5. **Stable AC disproof.** The Round 22 one-padding schedules of width 11 to 18 are still open.

From Round 24 on, all five tracks are aimed at disproof. See the [Round 24 plan](round-24-plan.md).
