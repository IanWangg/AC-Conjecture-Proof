# Research round 22

2026-12-01. Five researchers ran one at a time in a single 32 vCPU / 128 GiB workspace. The ordinary AK(3) trivialization and both Andrews–Curtis conjectures remain unresolved.

## Track reports

| Target | Result |
| --- | --- |
| [Ordinary AK(3) trivialization](round-22-ak3.md) | All 59 energy-19 and 16 energy-20 pairs of the cap-33 catalogue need at least five ordinary products to expose a primitive row. Eight of the nine energy-17 minima need at least six. On minimum 7 two ABAB equations remain open, and any realization reaches cyclic energy at least 36 on its first product. All bounds allow arbitrary conjugating tails. |
| [Constructive AK(3) search](round-22-ak3-search.md) | Bidirectional cap-52 walks from 41 strict AK(3) entries and 14,385 known-trivial Lisitsa–Vernitski pairs found no meet. None of the 51,696 retained forward pairs exposes a primitive in one further product. The pipeline rediscovers strict trivializations of AK(2) and of an archive control. Coverage is sampled. |
| [Proof of ordinary AC](round-22-ac-proof.md) | A 104-point permutation quotient of the $C$ deletion excludes every multiple of six in the aligned width-two Wirtinger repair. The exponent menu is now $1,2,3$. Explicit wing pairs satisfy both shared middle equations through binary degree three but fail the exact lift with those wings fixed. |
| [Disproof of ordinary AC](round-22-ac-disproof.md) | All 396 five-conjugation schedules are excluded by two successive parity splits of the source rows. Every ordinary trivialization of literal AK(3) needs at least **six** single-generator conjugations. |
| [Disproof of Stable AC](round-22-stable-disproof.md) | All 715 single-block degree-eight cuts at stable budget 20 are empty, closing the two-padding branch. The one-padding lifting cut excludes widths nine and ten; 36 interval placements of width 11 to 18 remain, with 12 to 14 Nielsen instructions. Every normalized free stable trivialization needs at least **four** original-letter conjugations, at any auxiliary rank. The distance bounds remain 20 stable and 21 ordinary. |

## Joint results

- The minimum-seven corridor is now the only five-product opening at energy 17. The obstruction track reduces it to two explicit free-group equations with six unknown conjugators ([ABAB-07-02 and ABAB-07-05](round-22-ak3.md#fixing-the-actual-first-product-on-row-7)). The constructive track enumerated all 3,564 first rows of that corridor at bridge distance four and found no primitive after five products along its sampled continuations ([corridor sample](round-22-ak3-search.md#the-surviving-five-product-corridor-from-minimum-seven)).
- The six-conjugation bound and the six-product bound at eight minima are independent necessary conditions. Any ordinary path through those minima must satisfy both.
- Conjugation counts now bound both settings: at least six single-generator conjugations ordinarily in the fixed generators, and at least four original-letter conjugations in any normalized free stable trivialization ([ordinary census](round-22-ac-disproof.md), [stable proof](round-22-stable-disproof.md#the-last-three-conjugation-schedule)).

## Open directions at the end of the round

1. **AK(3) trivialization.** Decide the two remaining ABAB equations on minimum 7, either by an exact exclusion or by solving them in $F(x,y)$ and compiling the five products. Then extend the product census to six products at the minima.
2. **Constructive search.** Branch from the complete distance-four first layer of minimum 7 with several retained continuations per row, and from the five normalized-row witnesses with receiver-changing products.
3. **Ordinary AC proof.** Impose the full two-variable middle Alexander identity when generating wings for magnitudes 1, 2 and 3, and couple the 18-periodic $B$ deletion with degree four in the $C$ fibre.
4. **Ordinary AC disproof.** Apply the two parity splits to six-conjugation schedules. Test a third split or a higher homology voltage on the branches that admit an integral primitive slope pair.
5. **Stable AC disproof.** Close the 36 one-padding schedules of width 11 to 18. Start with the literal width-eleven cut on the actual auxiliary row, and test the 12-Nielsen, six-conjugation programs in the instruction-count cut. Closing them raises the free stable bound to 21.
