# Quadratic exceptional loss in collision transfer

Let $D$ be a true word, $A$ an arithmetic reading of it, and $E$ an exceptional event of probability $\epsilon$. Assume that off $E$ each true word admits at most $K$ arithmetic readings. For the with-replacement collision probability $Q(X)=\sum_x\Pr(X=x)^2$,

~~~math
\sqrt{Q(D)}\le \sqrt K\sqrt{Q(A)}+\epsilon .
~~~

This strengthens the additive pair-count bound of GF-95–96 when collision probabilities are small. It applies to any common finite sample, including overlapping starts.

Write $g(d,a)$ for the nonnegative good joint subprobability. The good true marginal $g_D$ obeys $\sum_d g_D(d)^2\le K\sum_{d,a}g(d,a)^2$ by Cauchy–Schwarz on each row. Nonnegativity gives $\sum_{d,a}g(d,a)^2\le\sum_a g_A(a)^2$, and $g_A\le p_A$ pointwise. The bad true marginal has total mass $\epsilon$, so its Euclidean norm is at most $\epsilon$. Apply the triangle inequality to the sum of the good and bad true marginals. The exceptional-mass inequality is formalized for arbitrary finite alphabets. [Lean statement](../../NormalityChecker/InnovationInformation.lean)

## Common clock marks

For a mark $Z$, define the conditional collision norm

~~~math
C_2(X\mid Z)=\sum_z\Pr(Z=z)\sqrt{Q(X\mid Z=z)} .
~~~

This is the norm appearing in order-two Arimoto conditional entropy, $-2\log C_2$. Assume the row lists are bounded by $K$ given each mark, with the same global exceptional event $E$. Apply the finite bound on each positive-mass mark and average. The result is

~~~math
C_2(D\mid Z)\le \sqrt K C_2(A\mid Z)+\epsilon .
~~~

If there are at most $J$ marks then $\sqrt{Q(X)}\le C_2(X\mid Z)\le\sqrt J\sqrt{Q(X)}$. The first inequality is the triangle inequality on the joint slices $p_{X,Z}(\cdot,z)$. The second is Cauchy–Schwarz in $z$, then nonnegativity of the pairwise scalar products. Conditioning thus permits separate arithmetic estimates by clock cell without paying a linear entropy loss when $J$ is subexponential in the width.

## Exponents and sharpness

Suppose the empirical arithmetic collision probability is at most $\exp(-\kappa L+o(L))$, the list size is $\exp(o(L))$, and the exceptional fraction is at most $\exp(-\gamma L+o(L))$. Then the true collision exponent is at least $\min(\kappa,2\gamma)$. The same inference holds from the conditional collision norm bounds when the mark count is subexponential. All statements may be used for a fixed-width prefix limit before the width increases, or for specified simultaneous finite cutoffs.

The coefficient of $\gamma$ cannot be increased. Choose $A$ uniform on $M$ labels and use a good flag independent of $A$. On the good flag put $D=A$. On the bad flag set $D$ equal to one fixed label, distinct from the $M$ original labels. There is one good reading per good true label, and $Q(D)=(1-\epsilon)^2/M+\epsilon^2$. When $M$ grows exponentially this achieves the stated exponent. If $\epsilon$ vanishes only subexponentially, this example preserves the Shannon rate while the collision exponent collapses. The example is a family of finite laws, which is enough for sharpness of the finite estimate.

## Application to factorial block windows

The actual factorial comparison has at most $2L B_N$ exceptional starts, where $B_N=O_b(N/\log N)$ is the number of stage portions. On good starts the true and rational words have lists of size at most two in both directions, independently of the corrected suffix mass. At growing widths $L=\lfloor c\log\log N\rfloor$, a rational-source collision estimate $\exp(-\kappa L+o(L))$ would transfer an exponent at least $\min(\kappa,2/c)$ to the true window laws. The previous estimate with linear loss in collision probability only yields $\min(\kappa,1/c)$ at these widths. The error is charged to actual block boundaries and first corrected digits. The rational-source collision estimate itself remains open. [Exact factorial boundary structure](../phase32/factorial-information.md#good-windows-and-exact-finite-losses)
