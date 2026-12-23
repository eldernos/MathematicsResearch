# Removing the depth loss for badly approximable numbers

**Paper proof.** The [blind reconstruction](../../../reviews/phase87/A-blind.md)
introduced an earlier sample for the rational approximation. Here we
apply that choice at exponent two, where it removes a logarithmic term
in the [direct recurrence](Boundary.md). The conditional last section
also improves the coefficient of the exponential tolerance under a
stronger denominator hypothesis. Neither refinement is a Lean claim.

For the levels $c_r$ and limit $\theta$ of [the waiting theorem](../Visits/README.md),
write $y_n=\|2^n x\|$. Suppose

~~~math
|x-P/Q|\ge c/Q^2 \quad(P\in\mathbb Z,\ Q\ge Q_0),\qquad 0<c\le1/2.
~~~

Put $a=\log_2(1/c)$ and $B=\log_2(9/(2c))$. If $p\ge0$ is integral
and $2^p\ge Q_0$, a string of misses $y_n<c_r$ for $p\le n\le t$ has

~~~math
t+1\le 2^r(2p+a+B+1).
~~~

In particular, for **every integer $N\ge8$**, some $0\le n<N$ satisfies

~~~math
\|2^n\sqrt2\|>\theta-2^{-N/8},\qquad
\|3\cdot 2^n\sqrt2\|>3\theta-1-3\cdot 2^{-N/8}.
~~~

The sample can depend on $N$. This improves the guaranteed tolerance,
while the earlier logarithmically moving lower limit on the start
is a different requirement.

## The earlier denominator

Use the finite descent and the retained return in the waiting theorem.
At depth $i$ put $u=2^i$, $b=2^u$, $f=b/(b+1)$,
$d_b=(b-1)/(b+1)$ and
$D_i=\prod_{j<i}d_{2^{2^j}}$. Suppose a sample $z$ at original index
$v$ is retained at this depth. The two identities we need are

~~~math
2y_v=\tfrac12+(-1)^i D_i(z-\tfrac12),\qquad
2y_{v-u+1}=L_i(z).
~~~

Here $L_0$ is the identity and $L_{i+1}=L_i\circ H_b$ with
$H_b(z)=f+d_bz/b$. For the first identity compose the inverse
changes $g_b(z)=f-d_b z$. For the second, each retained parent
sample $g_b(z)$ has a right predecessor one parent spacing earlier.
The first is preceded by the last sample of the removed right run,
and all others by the intervening right samples. The predecessor is
$1-g_b(z)/b=H_b(z)$. Induction therefore moves back $u-1$ indices
in total, never before $p$.

The slope of $L_i$ is $2D_i/b$. At $f$ its value is $2c_i=1-D_{i+1}$,
by the height recurrence and product formula. Indeed, putting
$T_i=\prod_{j<i}(2^{2^j}-1)$ gives $D_i=T_i/(b-1)$ by the difference
of squares, and $D_{i+1}=T_i/(b+1)$. Thus
$c_i=(b+1-T_i)/(2(b+1))$ has denominator dividing $b+1$, since
$T_i$ is odd. With $q=v-u+1$ replace $y_q$ by $c_i$ in
$2^q x=J\pm y_q$. We have an integer $P$ with

~~~math
Q=2^q(b+1)=2^v(2+2/b)\le 3\cdot2^v,\qquad
|x-P/Q|=2^{-v-1}D_i|z-f|.
~~~

No reduction is necessary. The upper bound $3\cdot2^v$ is independent
of the depth.

## Charging the right runs

Let $v_i$ be the start of the right run when reached. Before the
first right run, the original left branch doubles. Replacing $x$
by the nearest integer to $2^p x$ divided by $2^p$ costs at most
$2^{-v_0-1}$, so $v_0\le2p+a$. If the string is all left the error
is below $2^{-t-2}$, giving $t+1\le2p+a$ directly.

At a return after $m$ right samples the deviation at the start
of the run is at most $b^{-m}$. Substitution gives
$c\,2^{-2v_i}/9\le 2^{-v_i-1-um}$, hence the new time obeys

~~~math
v_{i+1}=v_i+um\le 2v_i+B .
~~~

For a terminal right run with final index $l=v_i+(m-1)u$ one
obtains $l\le2v_i+B$ using $m-1$ steps. If $i<r$, then
$t+1\le l+u$. At $i=r$ there is at most one sample and
$t+1\le v_r+2^r$. Thus $v_i\le 2^i(2p+a+B)-B$ yields the stated
bound in every case, including lower-depth termination.

For $\sqrt2$, take $Q_0=1$, $c=1/4$. When the error is below one,
$|\sqrt2+P/Q|<4$ and $|2Q^2-P^2|\ge1$, and otherwise the bound
is immediate. Take $p=0$. Since $B=\log_2 18<5$, a miss lasts
strictly fewer than $8s$ indices for $s=2^r$. Choose the greatest
dyadic $s\le N/8$. Then $2s>N/8$. The estimate
$0<\theta-c_r<2^{-2s}$ and the exact triple identity give the
two assertions. In fact the same mechanism gives a start at or
after any fixed admissible $p$ if the coefficient is made
sufficiently small in terms of $p,c$. It does not force positive
density, as the [Kempner control](../Visits/README.md) illustrates.

## Conditional refinement with the two-part of the denominator

Assume the [unrefereed denominator estimate](Sources.md#unrefereed-inputs)
$|x-P/Q|>2^{v_2(Q)}Q^{-2-\eta}$ for every fixed $0<\eta<1$,
every sufficiently large $Q$ and every integer $P$. For any fixed
$0<\kappa<1$, every sufficiently large $N$ has a hit with
$\epsilon=2^{-\kappa N}$. This claim does not include $\kappa=1$.

Here is the terminal accounting needed for this coefficient. In a
terminal run write $w$ for the last sample at $l$. At every depth
$2y_{l+1}=1-2D_i(w-1/2)=L_i(F_b(w))$ on the right by the first
identity. The two affine functions of $w$ have slope $-2D_i$ and
value $1-D_{i+1}$ at $f$. Let $h=h_b(r-i)$ be the current ceiling.
If $l<t$, then $L_i(F_b(w))<2c_r=L_i(h)$, hence $F_b(w)<h$
by the positive slope of $L_i$. At depth $r$ this is impossible
because $w<h=f$. At smaller depth $h-f<d_b/b$. Using both $w<h$
and $F_b(w)-f=-b(w-f)$ gives $-d_b/b^2<w-f<d_b/b$.
The [terminal counterexample](../../../reviews/phase87/D-boundary.md)
shows why the negative deviation cannot just be discarded.
Thus $|w-f|<1/b$. This pays for the entire last spacing
by expansion through the preceding $m-1$ samples. If $l=t$ only
one more original time unit is needed.

Fix $\lambda=1+\eta$. At every reached right start $v=v_i$,
$v_2(Q)=q=v-u+1$ exactly. Using $Q\le3\cdot2^v$ in the lower
bound shows that a return at $v+um$ satisfies

~~~math
v+um<\lambda v+u+(2+\eta)\log_2 3-2.
~~~

By the terminal analysis, $t+1\le\lambda v+u+5$ if the run is
terminal at $i<r$. At depth $r$ we use $t+1=v_r+1$.
The initial left run has a constant upper bound on its length
for fixed $p$ by the denominator estimate applied at $2^p$.
Take $p$ beyond its onset. Iterating the increasing upper
recursion, padding after early termination, gives

~~~math
t+1\le O_{p,\eta}(\lambda^r)+
\sum_{j<r}\lambda^{r-1-j}2^j
=O_{p,\eta}(\lambda^r)+\frac{2^r-\lambda^r}{2-\lambda}.
~~~

Choose $\eta<1-\kappa$ and the least dyadic $s\ge \kappa N/2$.
For large $N$, $s<\kappa N$, so the right side is at most
$\kappa N/(1-\eta)+o(N)<N$. A miss through $N-1$ is impossible.
Again $2s\ge\kappa N$ gives the desired strict margin.
