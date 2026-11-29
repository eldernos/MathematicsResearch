# Convergence frontiers

The [frontier records](convergence-frontiers.toml) identify an expansion **and its choice of summation stage**. Two clocks for the same series can give different corrections. The [expansion atlas](expansions.toml) identifies representations and the [barrier atlas](barriers.toml) records limits on the conclusions drawn from them.

Each record contains a stable `CV-NN` identifier, a name, the orientation of its approximation, a definition of its partial sum, a tail bound, a stage rule, links to applicable expansion records, an evidence label and a repository reference. The file-level radix is the observation radix. It can differ from the radix used to write the series. An empty expansion list denotes a control or a series without a dedicated expansion record. A `probe_label` names one of the original experiment’s seven streams. The evidence label gives the scope of the recorded result, and the cited source supplies its hypotheses.

The stage alias `probe` has two uses which must be distinguished. Starting with zero terms, take the first stage whose certified upper bound on the scaled tail is at most **one** to measure a natural next-term crossing. Use **one half** to decode binary innovations. At shift *n* the decoded digit has position *n* + 1. The source term indexed by *m* is the **next** summand after the first *m* terms in this convention.

| Observable | Exact meaning |
| --- | --- |
| Temporal crossing | Change in the integer part of the scaled partial sum when adding a stated term or block at fixed shift |
| Visible change | Change of the specified radix digit of the approximant; multiple integer crossings may cancel modulo the radix |
| Residual | Scaled difference between the limit and the selected partial sum |
| Outstanding correction | Integer part of the scaled limit minus integer part of the scaled frontier |
| Innovation | Next frontier integer prefix minus the radix times its predecessor, allowing the stage to change |
| Disagreement | Difference of two approximant floors at the **same** shift; for ordered sub-unit residuals it is a half-open band indicator |
| Neutral delay | Number of future raw symbols examined before the next resolving anchor; report censored cases separately |
| Certified word count | Starting positions for which every admissible continuation produces the same target word |

In the supplied probe the natural crossing is computed from consecutive **rational partial-sum floors**. The printed uniform-phase baseline floors each scaled arrival to 40 fractional bits. It is a comparison value under a hypothetical uniform phase. A second, tighter enclosure of the completed number checks the output digits. Finite checks at shifts 2,048 through 4,095 do not estimate a theorem’s asymptotic density.

To use the method on a new series, first prove a computable tail enclosure and identify the shift indices to which it applies. Establish monotonicity before using the one-sided alphabet. Compute the rational input patterns and their endpoint errors. A digit-frequency conclusion then needs a lower count at unbounded scales, or matching upper and lower estimates for a frequency limit. [Original probe](../../scripts/phase29_convergence_dynamics_probe.py) · [Worked one-symbol transfer](../../notes/phase30/binary-low-innovations.md)
