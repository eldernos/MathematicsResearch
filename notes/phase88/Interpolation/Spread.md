# Paying for codimension with the full spread of bases

**Paper proof. See the [independent reconstruction](../../../reviews/phase88/B-spread.md).** The normal-space comparison
in [Frequency §3](../../phase87/Visits/Frequency.md) holds for every
transverse pair. [Darling's Lemma 2](https://hexagonmath.org/pdf/2612.03143v1#page=3)
uses a basis exchange to work with successive ratios. We compare
opposite greedy bases, exploiting the special logarithm flow. There is
no assertion of priority for the underlying exchange, interpolation
method or matroid facts.

## Linear algebra

Order a list $e_0,\ldots,e_m$ of vectors spanning a space of dimension
$k>0$. Suppose the positive indices span it and no vector is a coloop
(deleting that vector does not lower the rank). Let $A$ be the basis
greedily selected from right to left and $B$ the basis selected from
left to right, accepting a vector exactly when it increases the rank.
Then $0\notin A$, and

~~~math
\sum_{i\in A}i-\sum_{i\in B}i\ge k.
~~~

Indeed at cut $j$ between $j$ and $j+1$ the prefix count of $B$ is
the rank of the prefix, whereas the prefix count of $A$ is $k$ minus
the rank of the suffix. The excess is nonnegative. It is strictly
positive whenever $j\in B$. To see this, the vector at $j$ is a sum
of an earlier span vector and a later span vector by deletion. The
latter vector is nonzero by acceptance and lies in both the prefix
and suffix spans. Also $m$ cannot belong to $B$. Thus there are at
least $k$ distinct paying cuts. Summing the excess proves the inequality.
This works even with loops and repeated vectors. Consecutive identical
pairs of distinct basis vectors give equality.

If $u_0,\ldots,u_m$ are positive with $u_{j+1}/u_j>R>1$,
write each $\log u_i$ as the initial log plus successive increments.
The same cut sum gives

~~~math
\frac{\prod_A u_i}{\prod_B u_i}>R^k .
~~~

## Why the logarithm frame has no coloop

Use the notation of Frequency §3. Take a general smooth point of a
reduced irreducible component $Z$ where $Y\ne0$ varies on $Z$, and
take the images of $D_0=Y\partial_Y+\sum\partial_{X_i}$ and
$D_i=\partial_{X_i}$ in the quotient by its tangent space.
The positive images span because $dY$ does not vanish identically
on the tangent space in characteristic zero. This eliminates index
zero as a coloop. All ranks of sublists can be taken at once at their
generic values since there are finitely many.

If a positive $i$ were a coloop, the covector dual to that frame
element would annihilate the tangent space. Indeed any relation
modulo the tangent space would have zero coefficient there. The
covector is $dX_i-dY/Y$. Its restriction would vanish on a dense
open subset of $Z$. On a small connected analytic chart with $Y$
one of the coordinates, $X_i=\log Y+c$ for a local branch. But
$X_i,Y$ are algebraically dependent on $Z$: their differential rank
is one, by the characteristic-zero differential criterion for
algebraic independence (extend an independent pair to a transcendence
basis, then extend the associated derivations over the finite separable
function field extension). A nonzero polynomial relation on the chart
would therefore give a nonzero polynomial $P$ with $P(e^z,z+c)=0$
on an open disc. By analytic continuation this holds on the whole
plane. Taking real $z$ to infinity after dividing by the largest
exponential power forces its nonzero polynomial coefficient to tend
to zero. This is impossible.

This argument uses a property of the actual differential frame. For
an arbitrary constant frame a coordinate hyperplane may have a coloop.
The single-exchange argument alone does not imply the spread bound.

## Substitution in the jet lemma

In (5) of Frequency let the coordinate basis be $A$, which uses only
positive indices, and take the frame basis $B$. Use $u_0=v_0$ and
$u_i=w_i$ for $i>0$. Costs are $v_i=u_i/\theta$ at positive indices.
It is enough to require

~~~math
R=\frac{2m(m+2)}{\sigma\theta},\qquad
w_1>R\max(w_0,v_0),\qquad w_{i+1}>Rw_i.
~~~

Indeed $\prod_A w_i/\prod_B v_i>(R\theta)^k$ contradicts
$k!((m+2)/\sigma)^k$ for every $1\le k\le m$.
This is exactly where the old exponential separation factor in (3)
entered. The contradiction excludes every varying-$Y$ component
needed by the curve argument. The constant-fibre argument, the two
strict volume margins, the blow-up and the passage to jets use no
other separation assumption. The degree still tends to infinity
**after** fixing all the centres and weights.

## Quantitative consequence

Keep the parameters and estimates (8)–(12) in
[Frequency §4](../../phase87/Visits/Frequency.md) unchanged. In its
display for $R_d,U_d$ replace $L_*$ by $R$ above. In particular keep
$10R(1+w_0+v_0+K)t_0^{-10}$ for $U_d$. Rounded weights
$\lceil v_i\log 2\rceil$ satisfy the strict ratios by the same factor
ten. The lower cutoff for the first shift therefore keeps the same
small errors involving $\log D,\log K$. The new parameters obey

~~~math
m=O(d^2\log d),\qquad
\log R_d=O(\log d),\qquad
\log U_d=O(d\log d).
~~~

The last estimate follows since $\log w_0,\log K,|\log v_0|=O(mt_0)$
and $t_0=1/(100d)$. All constants are independent of $D$.
Thus the common exceptional cover costs $O(d^2(\log d)^2)$ in
logarithmic length. Include the cutoff crossing only once, at cost
$O(\log U_d+1)$ for a fixed multiplier. Formula (14) now reads

~~~math
\sum_{j\le J}(\ell_j-17/d)_+\ll_x d^2(\log d)^2.
~~~

Here $x$ is the natural logarithm of a fixed positive rational other
than one. For the extension from ln 2, the [rational-centre changes](../../phase87/Visits/RationalLogs.md)
affect neither the frame nor the codimension estimate. The proof
uses the first-order logarithm flow at each centre regardless of the
sign of the logarithm.

Take $L=\log N$ and $d=\lfloor\lambda\sqrt L/\log L\rfloor$ with
fixed sufficiently small positive $\lambda$. The budget is less than
any prescribed positive fraction of $L$ for small enough $\lambda$,
and $\log U_d=O(\sqrt L)$. The packing proof on a terminal interval
of logarithmic length proportional to $L$ now gives at least order
$L^{3/2}/\log L$ fixed-level hits, and bounds the number of gaps with
relative length above $e\in(0,1]$ by $O_x(e^{-3}\log^2(2/e))$
by taking $d$ of order $1/e$ sufficiently large. At depth $r$ with
$2^r\le N^\rho$ for fixed $0<\rho<1$, use the same $P=\lceil
N^{(1+\rho)/2}\rceil$ as in RationalLogs. The two lower cutoffs are
at most $N^{\rho+o(1)}$. The small-run charge is at most
$4(r+1)(H_r+1)/d$ for $H_r$ hits, giving a lower bound of order
$L^{3/2}/((r+1)\log L)$ after absorbing the one. For tolerance
$N^{-A}$ this gives order $L^{3/2}/(\log L)^2$. For tolerance
$2^{-N^\delta}$ it gives order $\sqrt L/\log L$ when
$0<\delta<\rho<1$. Neither a linear tolerance exponent nor a
positive frequency follows from this calculation.

The binary levels have a useful classical description. Write
$P_{r+1}(z)=\prod_{i=0}^r(1-z^{2^i})$. Its coefficient at $z^j$,
$0\le j<2^{r+1}$, is minus one to the power of the binary digit sum
of $j$. By the finite product formula,
$c_r=1/2-P_{r+1}(1/2)/(4(1-2^{-2^{r+1}}))$. Expanding the geometric
denominator shows this is the periodic repetition of the first
$2^{r+1}$ binary Thue–Morse digits. For example $c_3=106/257$.
The levels converge to the Thue–Morse constant. The arithmetic
count concerns visits near these levels, not their construction.

## Short terminal windows

Write $T=L^{2/3+\eta}$ for fixed $0<\eta<1/3$. Take
$P=\lceil N e^{-T}\rceil$, $y=N e^{-2T}$, and the least depth $r$
with $2^r\ge y$ so the product error is below $2^{-2\cdot2^r}\le2^{-y}$. The [moving-level argument](Packing.md) has
$r=O(L)$ and $\log D=O(2^r)$ for its common multiplier.
Choose $d=\lfloor\lambda\sqrt T/\log T\rfloor$. Then
$U_d(1+\log D)\le\exp(O(\sqrt T))O(y)=o(P)$, and the other
cutoff of order $d(2^r+r+1)$ is also $o(P)$. The logarithmic
length is $T-o(1)$, of which the common enlarged cover consumes
at most $T/2$ for small enough fixed $\lambda$. The short strings
therefore give $H_r+1\gg Td/(r+1)\gg L^{3\eta/2}/\log L$.
This diverges, so the same order holds for the hit count alone
with tolerance $2^{-y}$. The proof needs the smaller first cutoff
as well as the smaller separation. It applies unchanged with
[Gaussian centres](../Radices/SharedFibre.md), since fixed affine
denominators add only constant logarithmic losses.
