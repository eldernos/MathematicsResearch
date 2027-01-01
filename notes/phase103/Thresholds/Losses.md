# Loss ledger before the small-tolerance checks · 1 January 2027

Fix 0 < ε ≤ 1/1000 first. Write m for a local horizon, n=m−2 and T for the retained prefix through time T+1. Only the tilt, band, constants in the error and onsets may depend on fixed parameters as specified. The decay coefficient is independent of ε and of the rate slack in this interval.

| Route | Independent test | Fourier cost to pay | First issue |
| --- | --- | --- | --- |
| Full active row | Absolute scan error on the exponential scale | B√(mT) against c ε√(mT) | Sufficient c of order 1/ε from this budget |
| Spread subsets | All k specified hits and up to four extra indices | O(ε√(mT)) plus powers of log m | Preserve a fixed fraction of subsets of every h-set and divide by the actual family size |
| Positive tilt expansion | Weight each selected coordinate by exp(t)−1 | O(εL) per dyadic block starting at L plus powers of log m | Average over subsets before bounding the Fourier mass. Later blocks contribute their exact means. |
| Progressions | Discard only the first two local sites | Require log effective base at least a constant times ε²m and polynomial bandwidth dominance | Count all blocks and all local arc choices, retaining the start multiplier |
| Upper score | Fourth centered moment with repeated indices, or adjacent tilts | Good pairs use the untruncated product. Other pairs pay one maximum only. | The band may narrow with slack. A second moment at scale m gives only reciprocal loss. |
| Opposing measure | Positive exceptional limsup mass for one limit law | At the last frequency layer the known floor supplies only order ε^(3/2)m | No signed correction preserving positivity, decay and earlier events is known |

Do not infer a shrinking-tolerance theorem. A failure of a particular absolute-coefficient estimate does not prove a lower bound on the true threshold.
