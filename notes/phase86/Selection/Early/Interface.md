# Two initializations of the zero-background odd logarithm partition

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. The reference is
[LS-44 §§1–3](../../../phase85/Efficient/README.md). Slots are positive
odd integers in increasing order. Stage *r* ≥ 1 covers [*N*, 3*N*) with
*N* = 3ʳ. Label 1 as a slot by 0. Each weight is 2/(*m*·3ᵐ).

* **Seed** computes LS-44 with its own past and then overwrites slots
  (1,3,5) by (0,1,2) in the output only.
* **Early** forces 0 through slot 7. At stage 2 set *K* = *w* = 3.
  Run LS-44 cuts, rounding, uniform conditional forecasts, grid, quadratic
  potential and lexicographic choice with just the projection, columns
  (0,1,2), base 3 and frequency +1. Use all three blocks.
  Resume LS-44 from stage 3 on the **actual** past. For width 1 the only
  choice is forced. At width 2 test three columns, keeping the old label
  2 readable but permuting only 0 and 1. At every stage from 729 onward
  the unmodified LS-44 rule reads every earlier label.

Both use an inclusive upper cut, a whole block disclosed at its first slot
and the deterministic LS-44 remainder outside stage 2. No claim that their
tails coincide. The transfer for Seed uses rational translation in the
column-difference space. Early needs the estimate for every frozen history.
Neither construction assumes the wider-block proposal or the joint selector.
