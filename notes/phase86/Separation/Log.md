# An explicit coefficient bound at ln 2

**Paper proof.** This auxiliary Hermite argument handles the case where
[the recursion](README.md) leaves only a polynomial in ln 2. It is included
to make every constant reproducible. No optimality or novelty is claimed.
It requires no numerical search at $L=\ln 2$ and gives no conclusion on
normality.

For integers $D\ge0,H\ge1$ and every nonzero $P\in\mathbb Z[z]$ of
degree at most $D$ and height at most $H$, we have
$|P(L)|\ge2^{-\mathcal L(D,H)}$. Use zero for $D=0$. Otherwise set

$$
\begin{aligned}
 R&=D(H+1),\quad m=2^D,\quad V=(2HR)^{m+1},\\
 C&=R3^{D+R},\qquad t=4CV^2,\\
 n&=(m+1)(1+2tHV3^D),\\
 \mathcal L(D,H)&=\operatorname{bl}\bigl(2n! V^n 3^{(R+1)D}\bigr).
\end{aligned}
$$

For a smaller integer representation one can always replace the last
line by $2+n(\operatorname{bl}(n)+\operatorname{bl}(V))+2(R+1)D$
using $n!\le n^n$. The displayed factorial defines the default.

## 1. A nonzero distinguished coefficient

Assume actual degree $k\ge1$. Change the overall sign to make the leading
coefficient $s>0$ and list the complex roots $\alpha_i$ with multiplicity.
Each has modulus at most $1+H$ by comparing the leading term with the
geometric sum of lower powers outside this disk. Expand

$$
 \Pi=\prod_{i=1}^k(2e^{-\alpha_i}-1)
 =\sum_{S\subseteq\{1,\ldots,k\}} c_S e^{\gamma_S},
 \quad c_S=(-1)^{k-|S|}2^{|S|},\quad
 \gamma_S=-\sum_{i\in S}\alpha_i.
$$

Then $|\gamma_S|\le R$, $\sum|c_S|=3^k$, and
$c_0=\sum_{\gamma_S=0} c_S$ is **odd** because only the empty set has
odd weight. This survives repeated roots, zero roots and cancellation
among subset sums. Using the factors $e^{\alpha_i}-2$ instead loses
this immediate parity argument at zero.

Define $A(y)=\prod_{\gamma_S\ne0}(y-s\gamma_S)$, retaining repetitions.
Its coefficients are integers. Indeed the scaled roots $s\alpha_i$
are roots of the monic integer polynomial $s^{k-1}P(y/s)$.
The product over **all** subsets has integer coefficients by symmetry
in the scaled roots, then remove precisely the power of $y$ at zero.
Here the integral symmetric polynomial rule follows by eliminating the
largest lexicographic monomial with products of elementary symmetric
polynomials (successive differences of its weakly decreasing exponents),
degree by degree. In particular $0<|A(0)|\le V$.

## 2. A factorial and a congruence

Put $p=1+2t|s A(0)c_0|$ and

$$
 f(x)=(sx)^{p-1}A(sx)^p,\qquad
 F(x)=\sum_{j=0}^{\deg f} f^{(j)}(x).
$$

Thus $p$ is coprime to $s A(0)c_0$ and can be composite.
We have $\deg f\le(m+1)p-1\le n-1$. Both the coefficient one-norm
of $f$ and its supremum on $|x|\le R$ are at most $V^p$,
since every linear factor has coefficient norm and supremum
at most $2HR$. In particular $|F(0)|\le n! V^n$ by summing
$j!$ times the absolute coefficients.

The number $J=\sum_S c_S F(\gamma_S)/(p-1)!$ is an integer, and

$$
 J\equiv c_0 s^{p-1}A(0)^p\pmod p.
$$

Indeed derivatives of order below $p-1$ vanish everywhere on the list,
and order $p-1$ contributes only at zero. For each $j\ge p$,
$f^{(j)}(x)/j!$ is $s^j$ times an integer polynomial in $sx$ by the
binomial formula. Its weighted sum over
**all** subsets is integral by the same symmetry as above.
The factor $j!/(p-1)!$ is divisible by $p$. The residue is a unit,
so $|J|\ge1$. There is no integrality claim for a single nonreal root.

## 3. Analytic remainder

By $F'-F=-f$ integrate on the straight segment from zero to $\gamma$,

$$
 e^\gamma F(0)-F(\gamma)=
 \int_0^\gamma e^{\gamma-x} f(x)\,dx.
$$

The sum of absolute weighted errors divided by $(p-1)!$ is at most
$CV^p/(p-1)!$ since $|e^{\gamma-x}|\le e^R\le3^R$.
With $h=(p-1)/2\ge t$, the last $h$ factors give
$(p-1)!\ge h^h\ge (4CV^2)^h$.
Since $p=2h+1$, the bound simplifies to

$$
\frac{CV^{2h+1}}{(4CV^2)^h}=\frac{CV}{(4C)^h}
\le\frac{V}{4^h}<\frac12.
$$

Here $C\ge1$, $h\ge4V^2$ and $4^h>2V$. It follows that
$|\Pi|\,|F(0)|\ge(p-1)!/2$.

Finally each factor of $\Pi$ has modulus at most
$3^{R+1}|L-\alpha_i|$ by integrating the derivative of
$2e^{-x}$ along the segment from $L$ to $\alpha_i$.
Consequently $|\Pi|\le3^{(R+1)D}|P(L)|/s$.
Combining gives the stated bound. Constant nonzero polynomials
already have absolute value at least one.
