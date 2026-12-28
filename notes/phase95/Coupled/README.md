# Two continuing records with a biased parity driver

Phase 95 [F1](../../../docs/phase95-dispatch.md#f1-nonfair-parity-drivers).
Base `76e855a872779cce7d218b7ae7ef26040db4c1df`.
**FULL_ENTROPY_PROVED**. The limit results are **Paper proof**.
The [checker](verify.py) gives a **Finite certificate**. No Lean claim.
Cross-model review is not independent human peer review.

## 1. First decision and model

Sample the first parity row $E=E^{(1)}$ with independent bits of
probability $p=1/4$ for one. The outputs are the common digit row $B$
and the other parity row $F=E^{(2)}$. The multipliers are $a=3,d=5$
respectively for $E,F$. Both odd-branch constants are one.
At **every stationary random-cut limit** the outputs are two independent
fair streams independent of the driver. On fixed starting slope cosets
the slope pair is product Haar, independent of the three future rows.
In particular, writing $U_r=(M_1,M_2)\bmod 2^r$, its Shannon entropy
in bits is exactly

~~~math
H(U_r)=2r-4\qquad(r\ge3).
~~~

The key is to use the **relative slope**. It suffices to prove positive
entropy per bit along a subsequence of precisions, even on each
positive-mass invariant restriction. One uncertain lift of this slope
can be tested against arbitrarily many successive predictions by
moving the position of a single driver flip. Sections 3–5 prove this
without a mixing assumption. Section 6 checks the carry correction.

### Forward time, inverse choice of digit

Read all rows in increasing time, digits least significant first.
At each step write $e=E_i$, $b=B_i$, $f=F_i$. Use the incoming state
$S=(C_1,M_1,C_2,M_2)$, with arbitrary 2-adic intercepts and odd
2-adic slopes. Write $[w]=\sum_{j<|w|}2^j w_j$ and use superscripts
for prefixes. The genuine inverse transducer is

~~~math
b=e\oplus(C_1\bmod 2),\qquad f=b\oplus(C_2\bmod 2),
~~~
~~~math
M'_1=a^eM_1,\quad 2C'_1=a^e(C_1+M_1b)+e,
\qquad
M'_2=d^fM_2,\quad 2C'_2=d^f(C_2+M_2b)+f .
~~~

For constants $c_1,c_2$ odd, replace the final summands by $c_1e,c_2f$.
Each choice of driver permutes length-$n$ words in each other row,
by the one-bit XORs and induction. The inverse choice uses the
**current** carry, including all earlier updates. Time never reverses.

For multiplier $a$ and constant $c_1$ let $q_1(w)$ be the initial
residue modulo $2^{|w|}$ with itinerary $w$. Start at final value zero
and undo letters in reverse order by $y\mapsto(2y-c_1 e)/a^e$.
The result modulo $2^{|w|}$ is independent of the final value.
Define $q_2$ likewise with $d,c_2$. These compatible maps preserve
the first differing bit position, by oddness and the factor two
at each common letter. In particular they are isometries on streams
identified with 2-adic integers. Iterating the updates gives

~~~math
q_1(E^n)=C_1+M_1[B^n],\qquad
q_2(F^n)=C_2+M_2[B^n]\pmod {2^n}.
~~~

Put $R=M_2/M_1$, $T=C_2-RC_1$. Elimination gives
$q_2(F)=T+R q_1(E)$, with the following closed **2-adic** dynamics

~~~math
f=e\oplus(T\bmod2),\quad R'=d^f a^{-e}R,\quad
2T'=d^f T+c_2 f-R'c_1 e .
~~~

At every fixed precision $r$ write $R_r=R\bmod 2^r$ at the **initial
cut**, reserving time shifts for the moving state. The finite pair
$(T,R)\bmod 2^r$ does not define a closed update for arbitrary lifts.
For example $T=0$ and $T=2^r$ with $R=1,e=0$ give different next
residues. To advance $n$ steps and retain
$l$ bits, $l+n$ bits of both coordinates suffice. In the original
variables the same budget suffices for all four coordinates. Each
division consumes one bit. For stationary i.i.d. driving, the
projection to $l$ bits equals the mixture of these longer-precision
pushforwards weighted by the actual driver word probabilities.
For dependent driving, push forward the joint state and word law.

### Quantifiers and stationarity

For every length $N$ choose any predetermined state, possibly varying
with $N$, including $(0,1,0,1)$. Random starts are allowed with the
stated driver hypothesis conditional on that start. Extend the driver
after $N$ by independent fair bits. Advance to an independent uniform
cut in $0,\ldots,N-1$ and retain the current state and future rows.
Take **any** subsequential weak limit as $N\to\infty$ in the compact
product space. The equations persist by continuity. Stationarity
follows by telescoping with error at most $2\|g\|_\infty/N$ for each
bounded continuous test $g$. Padding changes at most $k-1$ cuts for
a $k$-letter test. In the first case the future driver is i.i.d.
of bias $1/4$ independent of the incoming cut state, by conditioning
on each pre-cut past. All subsequent growing-precision arguments
are inside a fixed limit.

For starting slopes $m_1,m_2$, the invariant cosets are
$m_1\overline{\langle a\rangle},m_2\overline{\langle d\rangle}$.
For odd integer $|a|\ge3$, write $h_a=v_2(a^2-1)$. The order modulo
$2^r$ is $2^{r-h_a+1}$ for $r\ge h_a$, since squaring above the
first square increases the valuation of the difference from one by
one each time, and $a\not\equiv1\bmod 2^{h_a}$. Thus there are only
finitely many cosets, determined at precision $h_a$. Likewise for $d$.
Pass to convergent coset weights and condition separately on each pair
with positive limiting mass. Vanishing weights contribute nothing.
Haar means uniform at every finite projection. Mixtures retain the
row conclusion and the entropy lower bound by concavity.

## 2. What the floor gives

In the first case, given the start and digit past, the chance of $b=1$
is $1/4$ or $3/4$ according to $C_1\bmod2$. The analogous rule for
$f$ uses $T\bmod2$. In general fix $0<\alpha\le1/2$ before $N$ and
require each driver bit, given the start and **all other driver bits**,
to have both probabilities at least $\alpha$. Averaging gives the
past-only bound. Every output past recovers the driver past given the
start, so both outputs inherit this past-only bound and every next
$k$-word has conditional probability at least $\alpha^k$. These
inequalities survive averaging over less information and passage to
cut limits on cylinders, including the incoming state.

The two-sided floor need not transfer. At the origin, the digit
words with zero suffix from index one represent 0 and 1. Under
$3x+1$ with the odd branch divided by two, 1 alternates with 2.
The parity weights are 0 and $\lceil N/2\rceil$, respectively. Thus

~~~math
\Pr(B_0=1\mid B_1=\cdots=B_{N-1}=0)
=\frac{1}{1+3^{\lceil N/2\rceil}} .
~~~

This rules out every uniform positive two-sided digit floor for this
finite family. It does not conflict with a fair digit row after cutting.

What survives in the sampled direction is stronger than a past bound.
Fix any $i\ge0$. Flip $E_i$ at the cut, keeping all other driver bits
and the incoming state fixed, and recompute the outputs. For
$\gamma=\alpha/(1-\alpha)$ the new law lies between $\gamma$ and
$\gamma^{-1}$ times the old one. Indeed this holds for finite words
conditional on the pre-cut past and start by the two-sided inequalities.
Take cylinder limits and then extend to measurable events. This
argument applies also after projection to $(R,E,F)$, where the flip
is the involution

~~~math
E^*=E^{\oplus i},\qquad
q_2(F^*)=q_2(F)+R\big(q_1(E^*)-q_1(E)\big).
~~~

The first case has $\gamma=1/3$. For that case the density is a
function of $E_i$ alone. Below we allow the general bounded density
throughout to make clear exactly where dependence matters.

## 3. A supply of uncertain relative slope bits

**Return bound.** Let $L_r$ be the minimum of $\max(x,y)$ over
nonnegative integers $x,y$, not both zero, with
$a^x\equiv d^y\bmod 2^r$. For $3,5$, and more generally whenever
$|a|,|d|\ge3$ have no equal positive powers in absolute value,

~~~math
L_r\ge 2^{r/3}\quad\text{for infinitely many }r .
~~~

Otherwise choose minimizing vectors at successive large $r,r+1$.
Eliminating $d$ from their congruences at level $r$ shows that the
order of $a$ divides their determinant. Its magnitude is at most
$2L_r L_{r+1}<2^{r-h_a+1}$ eventually, so all these vectors lie on
one fixed primitive ray $(u,v)$. Put $z=a^u/d^v\ne\pm1$. For the
multiple $k(u,v)$ one needs $z^k\equiv1\bmod 2^r$. Odd $k$ gives
$v_2(z^k-1)=v_2(z-1)$ and even $k$ gives
$v_2(z^k-1)=v_2(z^2-1)+v_2(k)-1$ by the same squaring argument.
This contradicts $k<2^{r/3}$ for large $r$.

In any $L_r$ consecutive times there is at most one visit to a given
relative residue $s$ **with $e=1$ at that visit**. Between two such
visits the counts of the two parity rows would give a forbidden
return with first count positive. Thus stationarity and the driver
floor imply

~~~math
\alpha\Pr(R_r=s)\le\Pr(R_r=s,E_0=1)\le 1/L_r .
~~~

In particular on any event $A$ of mass $\beta>0$ the entropy under
the restricted law satisfies $H_A(R_r)\ge\log_2(\alpha\beta L_r)$.
No floor after conditioning on $A$ is assumed.

**Information cost.** Write $P_j=(E_j,F_j)$, and let $V$ denote
any fixed finite slope projection, relative or joint. Under any
stationary law of these variables with their stated updates,

~~~math
h(P)\le H(P_t\mid P^t,V)\le H(P_t\mid P^t)\longrightarrow h(P).
~~~

Indeed the middle term decreases with $t$. Replace the initial
projection by its current value using the observed counts, drop the
oldest letter and shift. The mean of the first $n$ terms tends to
the entropy rate $h(P)$ since a fixed $V$ costs at most $H(V)$ bits.
This [GF-659, Proposition 2.4](../../phase92/Partners/README.md)
argument gives bounds uniform in the precision. In particular
$I(V;P^n)=o(n)$, and for each fixed $l$,

~~~math
I(V;P_t,\ldots,P_{t+l-1}\mid P^t)=o(1)
~~~

uniformly in $V$, by summing the entropy gaps. These facts hold again
under restriction to any positive-mass invariant event in the two-sided
stationary extension, using its own entropy rate. Such an extension
is obtained by consistency of the shifted finite-dimensional laws.

Let $K_n$ be bit $n$ of the initial $R$ (bit zero is the units bit).
For each positive-mass invariant event $A$, the chain rule gives

~~~math
\sum_{n=1}^{r-1} H_A(K_n\mid P^n,R_n)
\ \ge\ H_A(R_r\mid P^r)
\ \ge\ \log_2(\alpha\beta L_r)-o_A(r).
~~~

Bit zero is fixed. In particular these conditional entropies cannot
tend to zero. The subsequence in the return bound is sufficient.

## 4. Moving the flip to test consecutive predictions

We prove that $F_0$ is fair given the entire past of $P$ and all
present and future $E$. The argument works even if the stationary
law is a mixture. All probabilities until the last contradiction
use the unrestricted stationary law on the fixed cosets.

Fix $l\ge1$ and $i\ge0$. Let $n\ge1$ tend to infinity, $t=n+i$, $K=K_n$,
$Y=(-1)^{F_t}$. Define the information sets

~~~math
\mathcal D=(P^t,E_t,\ldots,E_{t+l-1}),\quad
\mathcal G=(\mathcal D,R_n),\quad \mathcal H_n=(P^n,R_n).
~~~

Regard tuples as generating sigma fields. By §3 and the chain rule,
$I(K;Y\mid\mathcal G)=o(1)$ and
$I(R_n;Y\mid\mathcal D)=o(1)$, since the disclosed driver letters
and $Y$ belong to the same fixed block. Also
$I(K;\mathcal G\mid\mathcal H_n)=o(1)$ using a block of length $i+l$
and $V=R_{n+1}$. We use the elementary consequence of Pinsker's
inequality that vanishing conditional information gives vanishing
mean absolute changes in bounded conditional predictions. In particular
the conditional covariance of $K,Y$ given $\mathcal G$ tends to zero
in $L^1$.

### The bit tested by the involution

Flip at **position $i$**. The difference $q_1(E^*)-q_1(E)$ has
valuation exactly $i$. Thus $R_n$ suffices to compute $F^{*t}$ from
$\mathcal G$ and the mapping on $\mathcal G$ is an involution.
One more lift bit toggles bit $t$ of the changed argument and
therefore of its itinerary. With $\sigma$ a sign measurable in
$\mathcal G$,

~~~math
Y^*=(-1)^{F_t^*}=\sigma\,(-1)^K Y .
~~~

Indeed working modulo $2^{t+1}$ one may first set the original
$F_t$ and the lift bit to zero. Changing either gives a toggle by
the isometry property, including for the inverse itinerary. This is
the carry calculation that allows a **single** bit $K_n$ to be used
at times $n,n+1,\ldots$ by separate experiments.

We also have $\|\mathrm{Cov}(K,Y^*\mid\mathcal G)\|_1=o(1)$.
Here is the change-of-law detail. Work on the one-sided projection
$(R,E,F)$ and write $\mu^*=D_i\mu$ for its flipped law. For fixed
$i,l$ the increasing fields $\mathcal G$ exhaust this projection.
Thus $D_i-\mathbb E_\mu[D_i\mid\mathcal G]\to0$ in $L^1$ by
martingale convergence. For any variables $|Z_n|\le1$ the two
conditional expectations given $\mathcal G$ under $\mu^*,\mu$
differ in $L^1(\mu)$ by at most

~~~math
\gamma^{-1}\|D_i-\mathbb E_\mu[D_i\mid\mathcal G]\|_1 .
~~~

Apply this to $K,Y,KY$ and use the bounded density to pass the
small covariance of $K,Y$ to $\mu^*$. Pull back by the involution,
which preserves the field and $K$, to obtain the assertion. This
avoids assuming that the flip preserves ergodic components.

Put $q=\Pr(K=1\mid\mathcal G)$ and $m_j=\mathbb E[Y\mid\mathcal G,K=j]$
with arbitrary bounded versions on null cells. The magnitudes of the
two covariances are $q(1-q)|m_1-m_0|$ and $q(1-q)|m_1+m_0|$.
Consequently $\mathbb E[q(1-q)|\mathbb E[Y\mid\mathcal G]|]\to0$.
By the other two information bounds we may replace the prediction
by its version given $\mathcal D$ and $q$ by
$q_n=\Pr(K_n=1\mid\mathcal H_n)$ in this estimate. Since
$\min(q_n,1-q_n)\le2q_n(1-q_n)$, we have proved

~~~math
\mathbb E\left[w_n\,|\mathbb E[Y\mid\mathcal D]|\right]\to0,
\qquad w_n=\min(q_n,1-q_n).
~~~

### Why the uncertain bits cannot avoid all biased predictions

On the two-sided extension let $S$ now denote the time shift and put

~~~math
b_l=\left|\mathbb E[(-1)^{F_0}\mid (P_j)_{j<0},E_0,\ldots,E_{l-1}]\right|.
~~~

By stationarity and convergence of finite-past predictions in $L^1$,
the last estimate gives $\mathbb E[w_n b_l\circ S^{n+i}]\to0$ for
**each fixed** $i$. Average over $0\le i<m$ at fixed $m$. By the
mean ergodic theorem the $m$-term averages of $b_l$ approach an
invariant nonnegative function $\bar b_l$ in $L^1$, with error
unchanged by shifting by $n$. Since $w_n\le1$, first taking the
limsup in $n$ and then sending $m$ to infinity gives
$\mathbb E[w_n\bar b_l]\to0$.

If $\bar b_l$ were positive on a set of positive mass, take an
invariant $A=\{\bar b_l\ge\delta\}$ of mass $\beta>0$ for some
$\delta>0$. Then $w_n\to0$ in probability on $A$. Predict $K_n$
by its more likely bit given $\mathcal H_n$ under the original law.
For any $\eta>0$ its error probability on $A$ is bounded by

~~~math
\Pr_A(w_n>\eta)+\eta/\beta ,
~~~

since the unconditional error on $\{w_n\le\eta\}$ is at most $\eta$.
Hence the restricted error tends to zero. Encoding its binary error
indicator forces $H_A(K_n\mid P^n,R_n)\to0$, contradicting §3.
Thus $\mathbb E b_l=\mathbb E\bar b_l=0$. Letting $l$ increase proves
the claimed fairness.

## 5. Joint slopes and both outputs

For any fixed precision, we may include the **current pair** of slopes
in the conditioning for $F_0$ in §4. Indeed at time $t$ this pair is
interconvertible with the initial pair given $P^t$. The fixed-block
information estimate in §3 makes the extra prediction cost tend to
zero, exactly as for $R_n$. Shift and take finite past lengths to
infinity, then $l$ to infinity. By the chain rule at consecutive times
$F$ is therefore a fair stream independent of $(E,U_r)$ for every $r$.
The earlier slope residues can always be recovered from the current
ones and the intervening letters.

Advance $m$ steps. Conditional on $(E,U_r)$, the second slope
multiplies by $d^J$ where $J$ has the binomial law with parameters
$m,1/2$. Modulo the order of $d$ this count tends to the uniform law
since each nontrivial cycle character has one-step factor
$(1+\zeta)/2$ of modulus below one. The first new slope and shifted
driver are functions of $(E,U_r)$. By stationarity the second slope
is Haar on its coset independent of the first and the future driver.

In the initial $p=1/4$ case the first slope mixes by the same argument
with factor $3/4+\zeta/4$, since the driver is fresh. Even for general
floored laws, the probability of being at a given first slope and
moving is constant around its cycle by one-step stationarity.
Hence the maximum atom is at most $1/(\alpha\,\mathrm{ord}_{2^r}(a))$.
This already proves $H(U_r)\ge2r-O(1)$.

For exactness under dependence let $X$ denote the first exponent
on its finite cycle and $\zeta$ any nontrivial root for that cycle.
Write $g(E)=\mathbb E[\zeta^X\mid E]$. Stationarity gives
$g(\mathsf s E)=\mathbb E[\zeta^{E_0}g(E)\mid\mathsf s E]$ for
the one-sided shift $\mathsf s$. Both sides of the underlying
orthogonal projection have equal $L^2$ norm, so
$g(\mathsf s E)=\zeta^{E_0}g(E)$ almost surely. Iterate through
time $i$ on the original and the flipped stream, legal by domination.
The tails after $i$ agree, giving

~~~math
|g(E^{\oplus i})-g(E)|=|1-\zeta|\,|g(E)|.
~~~

The left side tends to zero in mean as $i\to\infty$ by approximation
by finite-prefix functions and the **uniform** density bound.
Thus $g=0$. Finite Fourier inversion proves first-slope Haar
independent of $E$. The joint entropy on fixed cosets is exactly the
sum of the two log orders, as announced.

Finally apply [GF-659, Lemma 2.5](../../phase92/Partners/README.md)
in the parity direction. In detail, for the triple $W=(E,B,F)$
the same information bound gives $H(U_r\mid W^r)=2r-o(r)$.
Flipping $E_0$ changes the inverse argument by an odd amount and
hence changes $[B^r]$ by a unit. Subtracting the two itinerary
identities recovers both slopes from $W^r$ and the changed outputs.
Their conditional entropy given the changed driver is at least
$2r-o(r)$. By domination it is at most
$1+\gamma H(B^r,F^r\mid E^r)+(1-\gamma)2r$, by encoding the
mixture component. Subadditivity forces $H(B^r,F^r\mid E^r)=2r$
for every length. Conditioning additionally on $U_s$ at any fixed
precision $s$ costs only $H(U_s)$ bits and preserves subadditivity
by updating the slopes at a split. Taking longer prefixes and then
marginalizing proves independence of the output pair from the future
driver and slopes. Inverting the itinerary equations now also gives
independent additive Haar intercepts conditional on the slopes and
$E$ (use the independent uniform words $B^r,F^r$ successively).

**Extensions and boundary.** This proves the same result for $E^{(2)}$
as driver by relabeling the two records, for $|p-1/2|\le\delta<1/2$
with $\alpha=1/2-\delta$, and for arbitrary length-dependent driver
laws with the fixed two-sided floor of §2. More generally the proof
requires odd branch constants, odd integer multipliers of magnitude
at least three, and $\limsup_r r^{-1}\log_2 L_r>0$. The no-equal-powers
condition of §3 is a sufficient arithmetic test. Failure of this test
alone decides nothing. Identical maps with identical states keep
identical parities and give only one slope's entropy. No general
claim for dependent powers is made here.

For the indicated pairs [GF-659, Lemma 2.6](../../phase92/Partners/README.md)
now applies in both parity directions. For each fixed width $k$,
tolerance $\epsilon>0$ and floor $\alpha$, for all sufficiently large
$N$ uniformly over the allowed starts and laws, except with probability
at most $\exp(-bN)$ for some $b>0$, each output pair frequency differs from
$4^{-k}$ by at most $\epsilon$ and each triple frequency differs
from $4^{-k}$ times the corresponding empirical driver frequency by
at most $\epsilon$. Frequencies use all complete overlapping windows.
Indeed the cut identity gives uniform convergence in expectation by
compactness, and past-conditioning of a subblock preserves the floor
by averaging. These are exactly the hypotheses for the cited
block argument. No efficient onset or endpoint convergence rate
is asserted. Nothing here concerns a specified positive-integer
Collatz orbit or the Collatz conjecture.

## 6. Carry correction and controls

**Why the old drift cannot just be reused.** Let $J_E,J_F$ be the
counts in a block. At bias $1/4$, the conditional one-step mean of
$e-f$ is zero for even $T$ and $-1/2$ for odd $T$. Its stationary
mean is $-1/4$ by §5. No integrable stationary coboundary can center
this difference. Use instead $J=2J_E-J_F$, corresponding to the
invertible torus coordinates $(X_1,2X_1-X_2)$ for the two exponents
modulo $M=2^{r-2}$. The one-step mean is now $\pm1/4$.

The relative state needed for the multi-step correction is **joint**
$(T,R)$. Separate single-record marginals do not supply it. Sections
3–5 establish that in the actual fixed-coset limit $T$ is additive
Haar independent of $R$, and $R$ is Haar on the quotient coset
(the translate of the product of the two unit subgroups).
For the main pair this subgroup is all odd units, since 3 and 5
generate all four odd residues modulo 8 and have all higher lifts.
This identifies the feedback law without assuming it in the
entropy proof.

For the original i.i.d. driver define $g_t(T,R)$ to be the expected
$f_t-1/2$ from this state under a fresh driver word, and
$\chi=-\sum_{t\ge0}g_t$. Averaging the last letter gives a factor
$1-2p$. Square using two independent length-$t$ prefixes with
last bit set to zero. If their first difference is at $v<t$,
the corresponding $q_1$ difference has valuation $v$. Given the
first argument $T+Rq_1(w0)$, the slope $R$ is still uniform odd.
Its bit $t-v$ toggles the second argument's bit $t$ without changing
lower bits. This kills the cross term exactly, leaving only equal
prefixes. Therefore

~~~math
\|g_t\|_2^2=\frac1{16}(5/8)^t .
~~~

For each fixed driver letter the relative update preserves this
Haar law. Given $R$, the parity of $T$ selects a fair $f$, and
the remaining quotient is uniform after the odd affine change.
The new slope is again uniform odd. Hence the series converges
absolutely in $L^2$ and almost surely, and conditioning on the first
letter gives $\chi=\mathbb E[2e-f+\chi(T',R')\mid T,R]$.
The corrected jump $D=J+\chi_{\rm end}-\chi_{\rm start}$ has zero
conditional mean given the full start, since the i.i.d. driver is fresh.

For clarity this correction also passes the block test of
[GF-681, §3](../../phase94/Coupled/README.md). Under a fair comparison
word, $\mathbb E_0 J=n/2$ at every start by bijectivity. The stationary
average of $\chi_{\rm start}^2+\mathbb E_0\chi_{\rm end}^2$ is
$2\|\chi\|_2^2$. Outside mass $O(n^{-2})$ the latter sum inside the
average is at most $n^2/32$. There
$\|D-J\|_{2,0}\le n/4$. Zeroing $D$ beyond $|D|>4n$ cannot
increase this distance since $|J|\le2n$. Thus the truncated second
moment is at least $n^2/16$. The comparison probability of
$J_E>0,|D|\le4n$ is at least $1-2^{-n}-1/64$ by the same norm bound.
Transfer both lower bounds by the single word
factor $2^{-n}$. Convolving the horizontal and vertical jump measures
of GF-681 §3.2 with a density bounded below by $c/n^2$ on
$[-6n,6n]^2$, their densities on a good site's unit square dominate
constant multiples of $2^{-n}p_g/n^2$ and $2^{-n}p_g$ respectively,
where $p_g$ is good mass at that site. The flux identity there
bounds their integrated product by $O(n^3/M^2)$, since the horizontal
mass is at most $n$ and the vertical mass is $\mathbb E D^2/2=O(n^2)$.
Thus $\sum p_g^2=O(4^n n^5/M^2)$ and $n=\lceil\sqrt r\rceil$ recovers
$2r-o(r)$ by conditioning on goodness and using collision entropy.
This is a consistency check after identifying the relative law.
The initial proof of full entropy does not depend on this check.

**Fair and common-digit replications.** For a fresh fair driver in
any direction the common digit is fresh fair by prefix bijectivity.
At every mod-8 start the fair three-step difference $J_E-J_F$ has
mean zero and both signs occur, with $\Pr(J_E>0)=7/8$. This is the
escape test of [GF-668, §3](../../phase93/Coupled/README.md). Its
Theorem 3.4 gives $2r-26$ for $r\ge4$ before the product argument.
For an actual sampled common digit of bias $1/4$, the first and second
parity rows are now both outputs. At the origin the two-step count
differences by increasing digit value are $0,-1,0,1$, with mean
$-1/8$. Each single slope has entropy $r-O(1)$ by the cycle move
bound, and the single-output flip argument of GF-681 §2.1 yields
Haar single states. With independent fresh digit prefixes in the
square calculation, replace $q_1(w0)$ by $[w0]$ and use the
individual slope coset. Cancellation holds when $t-v\ge3$, giving
$\|g_{j,t}\|_2^2\le(5/8)^{(t-2)_+}/16$. The difference of the two
prediction sums centers $J_E-J_F$. Fair comparison has second moment
at least $\lfloor n/3\rfloor/4$ by martingale orthogonality and
three-step escape. These are the hypotheses and bounds of GF-681
§§2–3, giving $2r-o(r)$ and then the exact product law and $2r-4$
on fixed cosets. Its §5 covers two-sided digit laws. The
[Phase 94 review](../../../reviews/phase94/F-review.md) distinguishes
this direction explicitly.

## 7. Exact finite replay

Run with Python 3.10 or later in a scratch directory containing just
[verify.py](verify.py).

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Both should exit zero with empty standard error and LF output equal
to [expected.txt](expected.txt). Add `--tables` to either command
to print every positive mass in integer form. At each $r$ the digest
covers the ASCII `mass` lines including LF in order. Their fields
after `mass` are precision, driver, observation, first and second
slope residues, numerator and denominator. Missing atoms have zero
mass. The script uses integer arithmetic and exact fractions, writes
bytes directly and never reads the transcript.

* Enumerate the 1,024 mod-8 starts, with all eight digit words and both
  inverse directions. Compare direct itineraries, the relative update
  at decreasing precision and the fair escape test. Check the biased
  common-digit drift. Sum out suffixes in the actual biased parity
  law to test all past-only probabilities through length 16. Reject
  the same two-sided floor for every length from 3 to 16. For every
  $1\le r\le10$, $C_2=0$ and $C_2=2^r$ with the other coordinates
  as at the origin and $e=0$ give equal incoming residues and different
  outgoing residues modulo $2^r$. Reject the rule that discards this
  extra bit.
* For $1\le t\le5$ test every $i<t$, every length-$(t+1)$ driver and
  other itinerary, every lower odd slope modulo $2^{t-i}$ and both
  lifts. Verify the exact toggle of §4. Check the relative prediction
  norms and one-step recursion through $t=5$ by enumerating Haar
  residues and weighted driver words. Exhaust $L_r$ through the smaller
  cycle order, an upper bound by using a zero count.
* Check the **stationary candidate** at $r=1,\ldots,10$ on starting
  cosets of 1. Its distribution is uniform on the product of the two
  power cycles. For every fixed driver letter in all three directions,
  uniform intercepts modulo 4 map bijectively to the two output bits
  and two new intercept parities, for every pair of odd slopes modulo
  4. For each parity pair the slope update permutes the product
  cycles. These factored tables give exact one-step transport with
  one lost intercept bit, including when $r=1$ where slope lifts
  modulo 4 are tested separately. This tests the proposed projection
  law. Its identification with the actual limit rests on the proof.
* Separately take $N=16$ from the origin. Compare uniform cuts
  $0,\ldots,15$ and the endpoint 16 under fair input and under
  independent $1/4$ input in each of $B,E,F$. For prefix length $j$
  enumerate digit values $x<2^j$ and compute both itineraries directly.
  A driver prefix of weight $u$ contributes $3^{j-u}4^{16-j}$ units
  out of $4^{16}$, or $2^{16-j}$ out of $2^{16}$ in the fair case.
  The cut denominator has another factor 16. Independently traverse
  all three biased driver trees by the full integer recurrence and
  compare the count tables before reduction. No truncated carry is
  recycled or refreshed.
* For positive integer $x$ extract the binary exponent to leave a
  mantissa $1\le m<2$. With $z=(m-1)/(m+1)$ sum the first 24 terms
  of $2\sum_{k\ge0}z^{2k+1}/(2k+1)$, rounding down each scaled
  term in units $2^{-60}$. The tail is at most
  $2z^{49}/(49(1-z^2))<2^{-60}$ even for $m=2$, used for $\ln 2$.
  Thus adding 25 units suffices for the upper bound. Divide outward
  by the enclosed $\ln 2$, restore the exponent and use
  $H=\log_2 D-\sum_w(w/D)\log_2 w$ for counts $w$ of total $D$.
  The printed bounds are integer multiples of $10^{-9}$ bits.

For example the $E$-driven cut at $r=10$ has only 170 atoms and
entropy in $[4.908502406,4.908502407]$ bits. Its endpoint has
194 atoms and entropy in $[6.149306862,6.149306863]$. The fixed-coset
stationary entropy is 16 bits. Indeed at fixed $N$ the two counts
allow at most $(N+1)^2$ atoms at **any** precision. Such a finite
plateau cannot refute a result taking the cut limit first.
