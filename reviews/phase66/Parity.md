# Parity contrast and interval discrepancy

Internal review draft. Let $b=2m\ge4$ and let $\mu$ be invariant under multiplication by $b$ modulo one. Write $p$ for the probability of an even first digit minus that of an odd first digit, using the half-open radix cells. Let $D$ be the supremum over half-open intervals of the absolute difference between their mass and length. The sum of the even cell errors is $p/2$, so $D\ge p/b$ for $p\ge0$.

## All invariant laws

Let $P=(m-1)/(b-1)$ and let $\eta(\delta)$ be the least possible discrepancy in the sense of infimum at $p=P+\delta$, less $p/b$. The [Phase 65 sharp law](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase65SharpParity.lean#L1880-L1930) is **Kernel-verified**.

$$
\lim_{\delta\downarrow0}
\frac{\eta(\delta)\log_b(1/\delta)}{\delta}=\frac{1}{bm}.
$$

The proof compares two inverse functions. Put $S(t)=\sum_{n\ge1}\min(b^{-n-1},t)$. The lower and upper comparisons invert $bmS(t)+b(m-1)t$ and $bmS(t)-bt$, respectively, with the second restricted to $[0,b^{-2}]$. The first comes from the excess of the rightmost intervals. An invariant construction by contraction gives the other direction. Splitting the series at the last term at least $t$ gives $S(t)=t\log_b(1/t)+O_b(t)$, so both inverses have the same leading asymptotic. The [full proof by the Phase 65 W team](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/notes/phase65/w1-w-sharp-parity-opus.md) treats atoms and gives a more precise paper expansion.

## Stationary one-step Markov laws in base four

Here $P=1/3$. Requiring a one-step transition law changes the largest positive contrast compatible with equality $D=p/4$. The maximum is the positive root of

$$
23265p^4+59734p^3+41985p^2-2496p-5096=0.
$$

It lies between 0.306303494012352 and 0.306303494012353. In particular the earlier necessary quadratic bound has an unattainable upper endpoint. The stationary masses are $(1+p,1-p,1+p,1-p)/4$. The outer columns are forced at the optimum and transition 13 is forbidden. There is a segment of maximizing matrices. A classification of all remaining middle columns is open.

The decisive extra constraint uses the prefix 0303 on row 3 together with 03 on row 1. The [full proof](D-proof.md) derives the scalar and function hypotheses of [the Lean reduction](D-Markov.lean). The algebraic upper bound is **Kernel-verified** under those hypotheses and the application is a **Lean-supported paper proof**. For attainment, upper and lower piecewise linear bounds on the conditional distribution functions enclose the diagonal by concavity and convexity. Every branch preserves the bounds. Induction on finite base-four fractions followed by continuity gives the estimate on all intervals. This is a **Paper proof** with a [finite certificate](D-certificate.py). The [affine check](affine.py) verifies that no nonlinear dependence on the free parameter enters a branch image, justifying interpolation between the two tested matrices. See the [referee report](Referee-D.md) and [standalone replay](gate.log).

The unrestricted limit and the Markov maximum concern probability laws. For a named arithmetic orbit, invariance of a subsequential limit does not establish a one-step Markov property. The same one-digit histogram can give different interval discrepancies, as the examples at the end of the full proof show.
