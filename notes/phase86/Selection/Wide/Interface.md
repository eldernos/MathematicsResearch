# B2–B3 interface

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. These are new zero-background
selectors. They do not read another selector's output. Names below denote
algorithms, with the proof obligations recorded here before verification.

* **Wide** uses $N=3^r$, $J=\mathrm{bitlength}(\mathrm{bitlength}(r))$,
  $w=\max(1,\max_{1\le i\le r}\lfloor i/J_i\rfloor)$ and $K=3w$.
  Target the full deterministic [LS-47 §6](../../../phase85/Mixed/README.md)
  conclusion including the periodic lists. The row budget grows independently
  of the width. This aims beyond $X\log\log X/\log X$.
* **WideFast** uses $w=\max(1,\lfloor r/96\rfloor)$, $K=3w$.
  Target $X/\log X$ for ordinary radices through 239 with a restriction
  count budget, including all proper unions on each of the three ordinary
  sources, finite singleton tuples and their rational images.
* Both use LS-47's odd slots, tail, minimum assigned radix clock,
  $s=\lfloor\log_q N\rfloor$, even center $B$, inclusive cuts
  $l=B-2L,u=B+L$ with $L=K$ or $MK$ for periodic tests. Whole blocks
  starting by a cut define its field. The selector exposes **one slot**
  at a time, choosing the smallest unused label minimizing the sum of
  squared conditional forecasts. Use a product surrogate with lower-cut
  intercept and shell-start slope. Average by remaining column counts
  separately for each fresh block, including unused upper slots. Account
  for all tests and all prefix losses together.

Counts refer to positive odd indices through numerical $X$. Times include
all earlier shells. No identity with LS-44/47/50 streams, no onset for
arbitrary adaptive rows and no original-digit conclusion are presumed.
