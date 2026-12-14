# Phase 69 · Which ternary digit is missing?

Let $C_d(N)$ count a trit $d$ among the first $N$ fractional ternary digits of $x$, and let $H(N)$ sum the number of equal pairs minus two over all consecutive four-digit windows there. For example 1002 contributes $-1$ and 0022 contributes zero. If $x=\sqrt2$ or $x=(1+\sqrt5)/2$, then
$$
\liminf_{N\to\infty}\frac{H(N)+12\min_d C_d(N)}{N^{1/3}}\ge \sqrt[3]4.
$$

The [paper proof](Windows/README.md) uses the low bits of **actual integer prefixes**. It improves the exponent of a four-window test from the [earlier](../phase68/B/Lags.md) $1/6$ and $1/10$ to $1/3$. The signed square-root estimates there constrain sequences imitating uniform lag frequencies even more. A sufficient next step would be a strict upper bound below $\sqrt[3]4$ for the lower limit of $H(N)/N^{1/3}$. Nothing here establishes that step. No individual-trit benchmark changes.

For Euler's number the [doubling calculation](Euler/README.md) gives a joint count greater than $\log_2(N/12)$ for $2C_1(e;N)+C_1(2e;N)$. The same calculation with $e/2$ in place of $e$ is valid. The multiplier cannot be selected afresh to conclude a particular trit recurs. Run-length information alone permits the two alternatives.

## Standalone Lean results

[GoldCount](Formal/GoldCount.lean) treats integer series with $Y^2-D=(1-3z)U$, $5\mid D$, $25\nmid D$, the stipulated unit condition on $Y$ and divisibility of the carry coefficients by a positive integer $g$. Write $s$ for the number of nonzero coefficients of $Y$ through $n+K$, $v$ for the sum of $|U_j|/g$ there, $P_r=\binom{s+r-1}{r}$, and $c_K=\sum_{k=1}^K2k3^{k-1}$. Its finite conclusion is
$$
2\cdot3^K n\le2\cdot3^K(3+5v)+s(c_KP_5+P_3v).
$$
The declarations count distinct sums, including repeated support indices. A nonzero position in a triple convolution either has a nonzero square coefficient in one of the next $k$ columns, yielding a shifted five-term sum, or forces the underlying nonzero carry to triple $k$ times. The latter positions are paid for by $v$. [GoldCarry](Formal/GoldCarry.lean) supplies a second check of the abstract counting arithmetic. Neither file proves a new asymptotic constant for any individual number end to end. [Independent69](Formal/Independent69.lean) verifies elementary floor, finite recurrence and gap identities only. In particular an implication after a repeated state does not supply that repeat, and the last square identity does not bound all renewal regimes.

From a built checkout with the pinned Mathlib, run the [isolated driver](../phase68/Verification/lean.sh).

~~~bash
bash reviews/phase68/Verification/lean.sh "$PWD" C/Ramification.lean C/Golden.lean C/Changes.lean \
  ../phase69/Formal/GoldCount.lean ../phase69/Formal/GoldCarry.lean ../phase69/Formal/Independent69.lean
python3 -I -B reviews/phase69/Windows/check.py
python3 -I -B reviews/phase69/Euler/euler_check.py 20000
~~~

The proof sources are outside the default import graph. The standalone replays are separate from the full project build. Computations are finite checks. The research team used Claude, Gemini and a specialist Codex model for conjectures, proofs, implementation and criticism. Cross-model review is not independent human peer review.

## Provenance and scope

The research line continues the [Phase 67 review](../phase67/Report.md) and its Phase 62–65 ancestry. The [Phase 66](../phase66/README.md) and [Phase 68](../phase68/README.md) mathematical records were carried forward as separate evidence before this investigation. Their claims remain subject to the recorded corrections. The new Lambert publication has its own branch from main. Its registry changes are absent here pending reconciliation. No old standalone phase is automatically promoted to the main library by inclusion in this directory.
