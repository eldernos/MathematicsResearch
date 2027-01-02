# What averaging over splits identifies

**Paper proof.** Use the [component conventions](README.md). At a common horizon N use the complex inner product $E_N f\bar g$. Unit vectors $v_1,\ldots,v_K$ with off-diagonal Gram entries of modulus at most $\eta$ satisfy
~~~math
\sum_{j=1}^K|\langle z,v_j\rangle|^2
\le(1+(K-1)\eta)\|z\|_2^2 .
~~~
Indeed expand the squared norm of a linear combination and bound each cross product by half the sum of two squares. Apply Cauchy–Schwarz with the coefficients given by the inner products. Use zero for the empty off-diagonal maximum. The [common-horizon Lean bound](../../../NormalityChecker/Phase105Gram.lean) specializes [the earlier finite Gram inequality](../../../NormalityChecker/Phase75Gram.lean) to actual binary character averages.

For consecutive tails $R_j=x-\sum_{i\le j} A_i$ take $z=e(h2^n x)$ and $v_j=e(h2^n\sum_{i\le j} A_i)$, $h\ne0$ integral. The left side is exactly the sum of the squared moduli of the tail averages. Each off-diagonal inner product tends to zero by normality of the intervening sum. Thus the limsup of that sum of squares is at most one, uniformly over x for fixed K. This is sharp at a finite partial sum used as x. Separate limsups would be a different assertion.

For disjoint pairs write $U_j=A_{2j-1},V_j=A_{2j},W_j=x-U_j-V_j$. This is generally not $R_{2j}$. A triple frequency $(a,b,c)$ gives
~~~math
e(c2^nx)\ e\big(2^n((a-c)U_j+(b-c)V_j)\big).
~~~
If $(a,b)\ne(c,c)$ the conjugates of the second factors have off-diagonal Gram maximum $\eta_{a,b,c}\to0$ for fixed K by the four distinct axes. Thus the mean over j of the absolute time averages is at most $\sqrt{(1+(K-1)\eta_{a,b,c})/K}$. The same argument permits different characters at different j with a **common** last frequency c and nonzero difference pair at each j. If $a=b=c$ the answer is exactly the empirical character of x for every j. For instance at total zero and $c=1$ it is one.

For a continuous test f put $G_f(t)=\int f(u,v,t-u-v)\,du\,dv$ against independent length. This operation keeps exactly the diagonal frequencies. Approximate f uniformly within d by a trigonometric polynomial with off-diagonal absolute coefficient sum B, and let $\eta$ be the maximum of the corresponding Gram errors. Then
~~~math
\sup_x\left|\frac1K\sum_{j\le K} E_N f(T^n U_j,T^n V_j,T^n W_j)
-E_N G_f(T^nx)\right|\le 2d+B\sqrt{K^{-1}+\eta}.
~~~
For desired accuracy s choose $d<s/8$, $K>8B^2/s^2$, then take N large at this K to make $\eta\le1/K$. This proves zero in the order $\lim_{K\to\infty}\limsup_{N\to\infty}$. For products of arcs, continuous upper and lower functions differing only within distance d of the six coordinate faces have fiber integral gap at most $12d$ uniformly in t since each coordinate is uniform. Squeeze first at fixed d and then let d decrease. This handles closed, half-open and reflected boxes and finite disjoint unions. See [a quantitative variant](Growing.md).

All proper projections have product length after averaging because each fiber does. For a single split this need not hold: taking $x=U_1+V_1$ makes $W_1=0$. Nor can one take K first. At fixed N and total zero the actual components tend to zero and so do their remainders on the circle. The average first-coordinate cosine then tends to one, while its fiber integral is zero. This is a limitation of the experiment even if every tested component is known exactly.
