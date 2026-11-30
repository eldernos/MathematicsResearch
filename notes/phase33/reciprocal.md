# Actual resonances and a new enclosure for reciprocal values

## A growing harmonic for the binary Stoneham reciprocal

Let $x=1/\alpha(2,3)$, $t=3^k$, and let $h_k=U_{k+1}$ be the positive odd numerator of the next Stoneham prefix $\alpha_{k+1}=U_{k+1}/(3t2^{3t})$. Then for every fixed $0<\epsilon<3$,

~~~math
\max_{0\le j\le(3-\epsilon)t}
\left\|h_k2^{3t+j}x\right\|_{\mathbb T}=O(2^{-\epsilon t}).
~~~

At each fixed integer offset $d$, the phases at $n=6t+d$ converge on the circle to $-2^d/(3\alpha(2,3))$. These are estimates on the actual reciprocal. They give an obstruction to a Weyl bound uniform through the growing harmonics $h_k$, while leaving every fixed-harmonic cancellation question open.

Indeed $h_k x=3t2^{3t}(1-R_{k+1}/\alpha)$, with $R_{k+1}=\alpha-\alpha_{k+1}\sim 2^{-9t}/(9t)$. After $n$ doublings the first term is an integer. The absolute residual is asymptotic to $2^{n-6t}/(3\alpha)$, with the estimate uniform in all nonnegative integer $n$ after dividing by $2^{n-6t}$. It follows that the normalized maximum of the character sums over the first $6t$ shifts from $3t$, at frequency $h_k$, has limit inferior at least $1/2$. Take the prefix length $\lfloor(3-\epsilon)t\rfloor$ first and then let $\epsilon$ decrease to zero. This demonstrates why fixed and growing frequencies must be kept distinct when using the inverse numerator relation in GF-108. [Original reciprocal window](../phase31/lambert-reciprocal.md#f5-reciprocal-stoneham-denominators-the-saturation-scale-and-a-coupled-correction)

## Denominator exclusion for C₃,₂

An independent finite certificate excludes every rational of positive reduced denominator at most $10^{2400}$ from an interval containing $C_{3,2}$. It evaluates the positive outer sum rather than the signed coefficient recurrence. No irrationality claim follows from a finite denominator cutoff.

Use GF-71's representation

~~~math
C_{3,2}=\sum_{3\nmid m}\frac{A(4^{-m})-1}{A(4^{-m})},
\qquad
A(4^{-m})-1=\sum_{j\ge1}\frac{2^{-m(3^j-1)}}{3^j}.
~~~

At outer cutoff $M$, set $S=2^{2M+32}$. In each inner sum include all terms with $m(3^j-1)\le\log_2 S$ and round them down to multiples of $1/S$. If $W$ is the resulting integer numerator and $r$ the number of retained terms, the upper integer numerator is $W+r+1$. Each rounding loses less than a unit, and the entire omitted inner tail is less than one unit since its exponents strictly exceed $\log_2 S$ and $\sum_j3^{-j}=1/2$. Apply $z\mapsto z/(1+z)$ to the two endpoints and round outward once more. The omitted outer tail is bounded by $4^{-M}/6$ since $A(4^{-m})-1\le 4^{-m}/2$. The script compares the resulting complete interval at $M=8192$ with an independent coarser interval at $M=512$ and applies the continued-fraction minimum-denominator algorithm from Phase 28. The exact minimum denominator for the finer interval has 2,467 decimal digits. The argument uses only integer division and rational comparisons. [Identity and minimum-denominator proof](../phase28/reciprocal-stoneham-periodicity.md) · [Reproduction](../../scripts/phase33_reciprocal.py)

The generating-function boundary and the geometric residue cycle of the normalized coefficients still supply no small real linear forms in the value. The normalization divides by $12^r$, with coefficients that grow exponentially on a subsequence. Increasing the coefficient-period precision therefore does not justify an infinite irrationality cut.
