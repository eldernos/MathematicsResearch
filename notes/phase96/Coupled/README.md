# Coupled records with shared powers, several partners and feedback

Phase 96 F1–F3 · **Paper proof** for the limit theorems and obstructions.
[Exact checks](verify.py) and [transcript](expected.txt) are a **Finite certificate**.
No Lean claim. Cross-model review is not independent human peer review.

## 1. The three sampling directions for 3 and 5

Write $B$ for the common digit stream, $E,F$ for the continuing parity
records of $(3,1),(5,1)$. Choose **one** row $D$ to sample. For example,
a coin with probability $1/4$ of heads can supply $E$, in which case
the current first carry tells us whether to copy or reverse that coin
to get the digit. We retain all carries as we advance. At a uniform
random time in a long run the two other future rows converge in law
to independent fair streams, jointly independent of the sampled row.
For this coin each specified length-$k$ triple with $u$ heads in its
sampled word has limiting probability $4^{-k}(1/4)^u(3/4)^{k-u}$.

### Model and quantifiers

Take finitely many odd integer pairs $(a_j,c_j)$, $|a_j|\ge3$.
A state has intercepts $C_j\in\mathbb Z_2$ and slopes
$M_j\in\mathbb Z_2^\times$. At a letter, with $b$ the digit and
$e_j$ the parity letters, use

~~~math
e_j=b\oplus(C_j\bmod 2),\qquad
M'_j=a_j^{e_j}M_j,\qquad
2C'_j=a_j^{e_j}(C_j+M_j b)+c_j e_j .
~~~

Thus a sampled parity determines $b$ by the same XOR. Order words
from the low bit up. Put $[w]=\sum_i 2^i w_i$ and let $q_j(w)$ be the
initial residue of itinerary $w$, found by reversing its letters from
zero with $y\mapsto(2y-c_j e)/a_j^e$. A prefix of length $n$ fixes
the residue modulo $2^n$. The first different letter gives the first
different bit, so these maps and their inverses are isometries. Write
$q_B(w)=[w]$, $M_B=1$, $a_B=1$ for the digit coordinate alone.
With $J_j$ the count of ones in the prefix, the exact block identity
(using the reversed value before reduction) is

~~~math
C_j+M_j[B^n]=q_j(E_j^n)+2^n a_j^{-J_j} C_{j,n}.
~~~

This follows by undoing the $n$ steps. For infinite futures the last
term disappears. In particular if $D=E_i$, the relative coordinates
$R=M_j/M_i$, $T=C_j-RC_i$ satisfy

~~~math
q_j(E_j)=T+R q_i(D),\qquad R'=a_j^{e_j}a_i^{-e_i}R,\qquad
2T'=a_j^{e_j}T+c_j e_j-R'c_i e_i .
~~~

A fixed-precision carry chain alone is invalid. Even $T=0,2^r$ give
different next residues at precision $r$ with both letters zero.
Allow $n+r$ bits to advance $n$ times and retain $r$.

For each $N$ allow arbitrary predetermined incoming states, varying
with $N$. Given the start and **all other** sampled letters, each value
of each sampled bit must have probability at least a fixed
$0<\delta\le1/2$. This includes random starts with the same conditional
requirement. Pad by fresh fair bits and cut independently and uniformly
at $0,\ldots,N-1$. Take any subsequential weak limit of the current
state and future rows. Compactness gives limits, continuity preserves
the equations and shifting a bounded test costs at most twice its
supremum divided by $N$. Thus limits are stationary. We use their
two-sided stationary extensions, obtained by shifting finite windows.
A width-$k$ observation meets padding at at most $k-1$ cuts.

Write $H_a=\overline{\langle a\rangle}$ in the odd units. Fix the
incoming slope cosets $m_j H_{a_j}$, invariant under every step.
For $h_a=v_2(a^2-1)$, the order at precision $r\ge h_a$ is
$2^{r-h_a+1}$. Indeed $a$ has order two at $h_a$, and after the first
square each further squaring increases the valuation of the difference
from one by one. This works for either sign. The coset includes all
higher lifts of its projection at $h_a$. There are finitely many
choices. Separate positive limiting weights before applying the
theorems, then mix back for the row laws. Entropies below use **bits**,
equivalently multiply by $\ln 2$ for nats.

### Reconstruction and inputs

| Sampled row | Relative slopes from the sampled row to the others | Input and conclusion on fixed cosets |
|---|---|---|
| $B$ | $M_1,M_2$ | [GF-681, §§2–5](../../phase94/Coupled/README.md) gives fair $E,F$ and product Haar slopes |
| $E$ | $1/M_1,M_2/M_1$ | [GF-691, §§3–5](../../phase95/Coupled/README.md) gives fair $B,F$ and product Haar slopes |
| $F$ | $1/M_2,M_1/M_2$ | Same proof with 5 and 3 interchanged gives fair $B,E$ and product Haar slopes |
| Any fresh fair row | Prefix bijections make the common digit fresh fair | [GF-668, §3](../../phase93/Coupled/README.md) first gives $2r-26$ as a lower bound for $r\ge4$ |
| All rows | Flip information and conditional block estimates | [GF-659, §§1–2](../../phase92/Partners/README.md) supplies the bridge and [controls](../../phase92/Partners/Controls.md) |

In every row of the table the two remaining streams are jointly
independent of the sampled future. The slopes are independent of
**all** future rows and uniform on their respective cosets at every
precision. Hence $H(M_1,M_2\bmod 2^r)=2r-4$ for $r\ge3$, since modulo
8 the two power groups are $\{1,3\},\{1,5\}$. Their quotient group
is all odd units. The intercepts are independent additive Haar given
the slopes and sampled future, by recovering first the sampled
parity's intercept from fair digits if necessary, then the others
from independent itineraries. The proof below recovers the parity
directions, gives a common carry correction in §5 and specifies
concentration separately there.

## 2. Pair criteria and returns

**Pair theorem.** For common digits, GF-681 already covers distinct
multipliers, and equal multipliers on disjoint normalized cosets
$(m_j/c_j)H_{a_j}$. For either parity direction with driver multiplier
$a$ and partner $d$, the conclusions of §1 hold under either test below,
with entropy the sum of the two log orders.

1. No positive powers of $|a|,|d|$ agree.
2. Write $|a|=g^u, |d|=g^v$ with $g>1$ integral and $u,v>0$.
   Require $u\delta>v(1-\delta)$ or $v\delta>u(1-\delta)$.
   More generally it suffices in the cut law that the limiting
   frequencies $p_a,p_d$ satisfy $u p_a\ne v p_d$ almost surely.

The representation in test 2 for shared powers follows by factoring
and taking the primitive common vector of prime exponents. The strict
floor test is symmetric and uniform over starts. For instance
$(3,1),(-81,1)$ at $\delta=1/4$ works in **both** parity directions
even though $3^8=(-81)^2$. For i.i.d. parity of bias $p$ we can use
$p_a=p$ and $\min(p,1-p)\le p_d\le\max(p,1-p)$ by the causal XOR.
Thus $(3,1),(9,1)$ driven by the first parity works at $p=1/4$ too.
These applications fall outside the relative-return premise of GF-691.

**What is classified exactly.** Let $L_r$ be the least $\max(x,y)$
for nonzero nonnegative count pairs with $a^x=d^y\bmod 2^r$.
Exponential growth on a subsequence holds **iff** test 1 holds.
Shared powers give an exact return after doubling to clear signs.
Otherwise if $L_r<2^{r/3}$ eventually, adjacent minimizing vectors
have determinant divisible by the order of $a$ at precision $r$
by elimination. Its absolute value is at most $2L_r L_{r+1}$, hence
eventually zero. On the resulting primitive ray $(x_0,y_0)$,
$z=a^{x_0}/d^{y_0}\ne\pm1$. For odd $k$,
$v_2(z^k-1)=v_2(z-1)$ and for even $k$ it equals
$v_2(z^2-1)+v_2(k)-1$ by squaring. This rules out the required
small multiples. This argument is the return calculation of GF-691.

**Entropy supply.** Use any stationary law of the slopes and the rows
in question. For every invariant event $A$ of positive mass, write
$H_A$ for entropy after restriction. We need

~~~math
\limsup_{r\to\infty} H_A((M_d/M_a)\bmod 2^r)/r>0 . \tag{1}
~~~

Under test 1, visits to a residue marked by a one of the first
parity are spaced at least $L_r$ apart. Their restricted probability
per residue is at most $1/L_r$ by stationarity. The total marked mass
is $\mathbb E_A p_a>0$ by the ergodic theorem. Conditioning on the
mark gives (1). In the original law one also has the GF-691 bound
$\Pr(R_r=s)\le1/(\delta L_r)$ by averaging the floor given the
current state. Every row's limiting frequency belongs to
$[\delta,1-\delta]$ almost surely. Indeed the conditional bounds
given finite row pasts survive cutting by the causal XOR and averaging,
then pass to the full past. Bounded martingale differences have zero
time average (or use the exponential bound and summability).

For test 2 set $Z_n=vJ_d(n)-uJ_a(n)$. Under $A$, for some fixed $K$
the event $G$ that $Z_n\ne0$ for all $n\ge K$ has positive mass, by
the nonzero limiting drift. Mark visits by $G$ at the visit time.
Between equal residues the exponent difference must be divisible
by the order $Q_r$ of $g^2$ modulo $2^r$, by squaring. In an interval
of $\lfloor(Q_r-1)/\max(u,v)\rfloor+1$ successive times every
difference has size below $Q_r$. From the first marked visit to
any later equal residue in this interval there are thus fewer than
$K$ steps. At most $K$ marked visits occur per residue. Their mass
per site is $O(K/Q_r)$ by stationarity, giving (1) since
$\log_2 Q_r=r-O(1)$. This replaces the unrestricted return bound
by a return bound on a positive-mass set. No uniform convergence of
the drifts or floor after restriction is needed.

For a digit and a parity the corresponding ratio or its inverse
satisfies (1) by marking parity ones and using the order of its
multiplier. Multiplication of any ratio by a fixed nonzero 2-adic
integer only shifts the required precision by its valuation.

## 3. Moving a flip through several lift bits

Here is the step that goes beyond a single binary prediction. Use a
stationary law of the finite row vector $P$ and its updating slopes
$M$. Split the rows into a pivot $D$, active rows $O_j$ and possibly
other rows $Z$. Work on the one-sided projection with initial slopes.
Assume for every fixed $i$ that flipping $D_i$ while fixing $Z,M$
and changing the active futures by

~~~math
q_j(O_j^*)=q_j(O_j)+V_j(q_D(D^*)-q_D(D)),\qquad
V_j=\kappa_j M_j/M_D \tag{2}
~~~

gives a law with density bounded above and away from zero relative
to the original. Here $\kappa_j$ are fixed nonzero 2-adic integers.
Initially $Z$ is empty and $\kappa_j=1$ by the block identity. The
density lies between $\gamma=\delta/(1-\delta)$ and $\gamma^{-1}$,
by conditioning before each finite cut, flipping just one sampled
letter and taking cylinder limits. Any projection keeping the pivot
and a subset of active rows still has this property.

**Translation lemma.** Suppose $V$ satisfies (1) as a vector on
every positive invariant restriction. In almost every ergodic
component there exists a fixed vector $v\in\mathbb Z_2^{|O|}$ with
a unit coordinate such that the conditional law of the future
arguments $(q_j(O_j))_j$, given all row pasts, current slopes and
the entire future of $(D,Z)$, is invariant under translations by

~~~math
(M_j v_j z)_j,\qquad z\in\mathbb Z_2 . \tag{3}
~~~

The conclusion is conditional symmetry, with no assumption that the
initial flip preserves components.

**Information estimate.** For any finite initial slope projection
$U$ to a common precision, $H(P_t\mid P^t,U)$ decreases in $t$.
The observed prefix converts $U$ bijectively to the current slopes,
so dropping the oldest letter and shifting proves monotonicity.
The Cesàro limit is the entropy rate of $P$ since $U$ costs at most
$H(U)$ bits. Thus even for varying precisions the gap from
$H(P_t\mid P^t)$ is bounded by its excess over the entropy rate.
Summing gives $I(U;P^n)=o(n)$ uniformly, and for any fixed $l$,

~~~math
I(U;P_{t:t+l}\mid P^t)=o(1) \quad(t\to\infty).
~~~

End indices are exclusive. The estimates extend to full initial
slopes by increasing precision and hold anew in any invariant
restriction with its own rate.

**Conditional predictions.** Fix a block precision $d\ge1$, $l\ge d$
and flip position $i\ge0$. Put $t=n+i$, $V_n=V\bmod 2^n$ and
$K=(V-V_n)/2^n\bmod 2^d$, with least nonnegative representatives.
Write $M[d]$ for the initial slopes modulo $2^d$. Use fields

~~~math
\mathcal H_n=(P^n,V_n,M[d]),\qquad
\mathcal G_n=(P^t,(D,Z)_{t:t+l},V_n,M[d]).
~~~

Let $Y$ be the vector of $q_j$ on the length-$d$ active blocks at
$t$, modulo $2^d$. All distances of finite laws below are in total
variation. Given $\mathcal G_n$, the joint law of $(K,Y)$ differs
from the product of its conditional marginals by $o(1)$ in mean.
The conditional distribution of $K$ differs by $o(1)$ in mean from
$p_n=\Pr(K\in\cdot\mid\mathcal H_n)$. Both follow by the chain rule
and Pinsker from the fixed-block estimates, using length $i+l$ at
$n$ for the latter.

The same conditional independence estimate holds for $(K,Y^*)$.
Indeed (2) preserves $\mathcal G_n$ as a field, since the argument
difference has valuation $i$ and the changed prefix through $t-1$
needs only $V_n$. It fixes $K$. On the projection $(P,V,M[d])$
the fields increase to the whole projection. For the flipped
density $L$ there, $\|L-\mathbb E[L\mid\mathcal G_n]\|_1\to0$ by
martingale convergence. Thus changing measure changes any bounded
conditional test of norm at most one in mean by at most this error
divided by the lower density bound. Transfer the estimate for
$(K,Y)$ to that law using also the upper bound, then pull back by
the involution. This is why it suffices to control each fixed flip.

Write $A_j(t)=a_j^{J_j(t)}$ and $A_j^*(t)$ for its changed analogue.
Both are known given $\mathcal G_n$. Put
$\eta=(q_D(D^*)-q_D(D))/2^i$, an odd unit. The carry formula gives

~~~math
\frac{A_j(t)}{A_j^*(t)}Y^*_j
=Y_j+b_j+A_j(t)\eta K_j\pmod {2^d}. \tag{4}
~~~

Here $b_j$ and $\eta\bmod 2^d$ are known given $\mathcal G_n$.
Indeed, for $Q_j,Q_j^*$ the two exact reversed prefix values through
time $t-1$, subtract the two block identities. The known term is
$A_j(t)(Q_j-Q_j^*+2^i\eta V_{n,j})/2^t$ modulo $2^d$, computable
using the disclosed driver through $t+d-1$. Rescaling the changed
argument is a permutation given $\mathcal G_n$, so preserves the
preceding independence estimate. Omitting the rescaling can fail.

Let $\nu_n$ be the conditional law of $Y$ given $\mathcal G_n$.
For independent draws $k,k'$ from $p_n$ given the observations,
the mean distance of $\nu_n$ from its translate by
$(A_j(t)\eta(k_j-k'_j))_j$ tends to zero. To see this, first use
the actual conditional weights given $\mathcal G_n$. The conditional
laws given each $K=k$ are on average close to $\nu_n$ before (4)
and to one common law after (4). Compare two such translates by the
triangle inequality, then replace the weights by $p_n$. We can
discard $\eta$ since its inverse modulo $2^d$ needs at most $2^d$
repeated additions and translation preserves distance.

Replace $\nu_n$ by the prediction at $t$ given the entire row past,
current full slopes and future $(D,Z)$ through $t+l-1$. The error
is $o(1)$ in mean. Indeed adding full slopes to $\mathcal G_n$
costs $o(1)$ by the information estimate, then stationarity and
martingale convergence extend the finite past. Extending the
disclosed future to infinity costs a further error tending to zero
as $l\to\infty$, uniformly in $t$ by stationarity. The weights
$p_n$ never used $l$. Write $\nu$ for this last prediction at zero.

**A common direction.** For each vector $w$ modulo $2^d$ let $b_w$
be the distance from $\nu$ to its translate by $(M_j w_j)_j$.
Let $W_n(w)$ be the probability under $p_n\otimes p_n$ of
$((k_j-k'_j)/M_j)_j=w$ using the initial slopes. Since
$M_j(t)=A_j(t)M_j$, we have proved, with $S$ the shift,

~~~math
\mathbb E[W_n(w)b_w\circ S^{n+i}]\longrightarrow0
\qquad\text{for every fixed }i.
~~~

Average over $0\le i<m$, then take the upper limit in $n$, then
$m\to\infty$. The mean ergodic theorem in $L^1$ for these bounded
functions gives $\mathbb E[W_n(w)\bar b_w]\to0$ for the invariant
conditional mean $\bar b_w$. The averaging error is unchanged by
shifting $n$ times.

Call $w$ primitive if at least one coordinate is odd. Suppose on a
positive-mass set of components **all** primitive $\bar b_w$ are
positive. By finiteness restrict to an invariant subset $A$
of positive mass where they are all bounded below by a common
positive constant. The sum of primitive weights tends to zero in
probability there. This sum is the chance two draws disagree in
their first lift vector modulo 2. It bounds the error of the modal
first-vector predictor from $\mathcal H_n$, since
$1-\max p\le1-\sum p^2$ for any probability vector. Although the
predictor was formed before restriction, its error on $A$ tends to
zero. Where the sum is at most $\epsilon$ the restricted error
contribution is at most $\epsilon/\Pr(A)$, and the complement
has vanishing restricted mass. Encoding the error flag and the
vector on errors now gives $H_A(K\bmod 2\mid\mathcal H_n)\to0$.
Summing these first-bit costs for $1\le n<r$ bounds
$H_A(V_r\mid P^r,M[d])$ above up to the fixed first bit vector.
This contradicts (1) and the information estimate on $A$.

Thus almost every component has some primitive direction at each
$d$. Conditional laws here also serve as the component conditional
laws. Indeed the invariant field is measurable modulo null sets
from the past and current slopes, by backward averages of cylinder
tests (past slopes are recovered by division). A countable generating
family suffices for the ergodic decomposition. Zero invariant mean
of a nonnegative distance gives zero distance almost surely in the
component. The sets of primitive directions satisfying these
symmetries through precision $d$ are nonempty closed nested sets
in the compact vector space, since higher symmetries project down.
Take a common $v$. Repeated translations and passage to all finite
projections prove (3).

## 4. From one direction to all rows

**Pivot change.** Choose a unit coordinate $v_k$ in (3). Conditional
on the past, slopes, sides $(D,Z)$ and the differences

~~~math
q_j(O_j)-\frac{v_jM_j}{v_kM_k}q_k(O_k)\qquad(j\ne k),
~~~

the argument $q_k(O_k)$ is additive Haar. Indeed translations fix
the differences and act by all translations of the pivot, first
modulo every $2^d$ and then on the inverse limit. Consequently any
single flip of $O_k$ preserves this law with the differences held
fixed. This gives (2) again, now with density one, pivot $O_k$,
active indices $j\ne k$ with $v_j\ne0$, and constants $v_j/v_k$.
Put all other rows, including the old pivot, on the side. This
argument takes place **within** a component after the first lemma.
A nonzero even coefficient merely delays a flip and is allowed in
(2). If the active set is empty the last pivot is an entire fair
stream independent of all other futures in this component.

**Finite-family theorem.** The §1 conclusions extend to every fixed
finite number $s\ge1$ of parity partners under the following sufficient
conditions. The exact fixed-coset slope entropy is
$\sum_j\log_2\mathrm{ord}_{2^r}(a_j)$, with $s$ independent fair
remaining rows.

* For digit sampling assume each pair is distinct in multiplier or
  has disjoint normalized cosets at equal multiplier.
* For parity sampling assume each pair involving the sampled parity
  passes a test in §2. Among the other parities require pairwise
  distinct **absolute** multipliers. The limiting-frequency version
  is a condition on the particular limit. For uniform claims it must
  hold for every limit in the class under consideration.

Here are the details of the recursion. For each subset of nonsampled
rows project onto that subset and the sampled row, keeping their
slopes. Induct on the subset size to prove the product **row** law.
In size one the translation lemma with just the one active row gives
full conditional Haar by (1) and (3), hence a fair independent
stream. This also treats parity sampling with just the digit retained.
In greater size start the translation lemma with all retained
nonsampled rows active. At least one ratio supplies (1), in fact
each does. After passage to a component, repeat the pivot change
until no active rows remain. There are strictly fewer at every step.
The following checks supply (1) for the later steps.

* In the parity case each nonsampled parity has frequency $1/2$
  on almost every component by the size-one conclusion. Two such
  parities either have the return bound or have unequal powers
  $u\ne v$ of one $g$ and drift $(v-u)/2$. A digit and a parity
  use the single order bound. Components are ergodic, so this
  suffices on all positive invariant restrictions.
* In the digit case use GF-681 on each two-parity projection of
  the **original** law. At every finite precision the pair of
  slopes starts product uniform and is advanced by independent
  fresh fair parity bits independent of the starting slopes.
  This finite walk is irreducible on the product cycles, with a
  holding probability, so empirical slope-pair frequencies are
  product uniform almost surely (also by the finite character
  calculation below). Thus the same holds on almost every
  component at all precisions. Any ratio has entropy $r-O(1)$
  there, including for equal multipliers on disjoint normalized
  cosets. This use of a pair theorem supplies uncertainty only.

The terminal fair row may depend in its **choice** on the component.
For each possible omission, the remaining nonsampled rows are already
independent fair streams independent of the sampled row by induction,
also in almost every component. To verify the latter claim, for
any prescribed width-$k$ words subtract from the joint indicator
the sampled indicator times $2^{-mk}$ for $m$ remaining rows.
Under the projected product law these differences have zero
covariance at separations at least $k$, by conditioning on the
sampled stream. Time averages tend to zero in mean square and
therefore have zero invariant limit. Take countably many tests
and all omissions. Combining with the terminal independence proves
the full product law on components and after mixing. This completes
the induction, including the pair theorem of §2.

**Slopes.** Let $U$ be the full slope tuple at any fixed precision.
For length $n$, conditional entropy of the $s$ outputs given the
sampled word and $U$ is at least $sn-H(U)$. It is subadditive in
$n$ by updating $U$ at the split using all earlier rows and dropping
extra conditioning. Repeating a fixed length therefore forces the
exact value $sn$ at every length. Taking longer words proves
independence of the outputs from $(U,D)$. Each nonsampled parity
slope advances by an independent binomial count. At every nontrivial
cycle character $\zeta$ the factor $((1+\zeta)/2)^n$ vanishes in
the limit. Stationarity gives product Haar on these coordinates,
independent of the sampled future and its slope.

For a sampled parity let $X$ be its exponent on the finite cycle
and $g(D)=\mathbb E[\zeta^X\mid D]$. Stationarity gives
$g(SD)=\mathbb E[\zeta^{D_0}g(D)\mid SD]$. The two sides of this
projection have equal $L^2$ norm before and after projection,
so $g(SD)=\zeta^{D_0}g(D)$ almost surely. Iterate past a flip at
$i$ on both streams, legal by domination. The tails agree, hence
$|g(D^*)-g(D)|=|1-\zeta||g(D)|$. The left side tends to zero in
mean by finite-prefix approximation and the uniform upper density
bound. Thus every nontrivial coefficient vanishes. This last
GF-691 argument gives the remaining Haar factor independent of
the driver. Inversion gives the intercept assertion as in §1.

## 5. Carry correction and concentration

After identification of the product law, the following correction
works for the whole class. It is a consequence and a check on the
joint dynamics, independent of the proof of the translation lemma.

Given all row pasts let $\lambda$ be the conditional law of the future
driver. Its one-letter bounds after any prefix follow from the
past-only bound including row pasts. Under the two-sided product row
law it depends only on driver pasts. At the current time slopes are
independent of the entire two-sided rows, by moving back any fixed
number of steps and updating uniform slopes by the intervening
letters. Given pasts and driver future, reversing the independent
fair arguments gives product Haar intercepts independent of slopes.
Thus conditional on current state and pasts the driver still has law
$\lambda$. After observing a letter $b_D$ the forecast becomes the
conditional tail law $\lambda^{b_D}$, since the other current rows
are determined from state and that letter.

For each nonsampled parity $j$ use the single coordinates $(T,R)$
equal to $(C_j,M_j)$ under digit sampling and the relative coordinates
of §1 otherwise. Here $T$ is Haar independently of $R$, which is
Haar on its quotient coset, with all lifts above $h=h_{a_j}$.
For given $\xi=(S_0,\lambda)$, where $S_0$ denotes current state, let
$g_{j,t}$ be the expected value of $e_{j,t}-1/2$ from a fresh word
of law $\lambda$. Put $F_j=\sum_{t\ge0} g_{j,t}$. With
$q=\delta^2+(1-\delta)^2$,

~~~math
\|g_{j,t}\|_2^2\le q^{(t+1-h)_+}/4 .
~~~

Indeed square with two independent forecast words on the same Haar
coordinates. If they first differ at $v<t+1-h$, condition on the
first argument $T+R q_D(w)$. The slope remains uniform on its coset.
Its bit $t-v$ toggles bit $t$ of the other argument without changing
lower bits, cancelling that product. Agreement for the exceptional
prefix costs at most $q^{(t+1-h)_+}$ by successive conditioning.
For fresh bias $p$ take $\delta=\min(p,1-p)$ and gain the factor
$(1-2p)^2$ by first averaging the last bit. For 3 and 5 at $1/4$
this gives $(5/8)^{(t-2)_+}/16$ under digits. Under either parity
the relative slope is uniform odd, so only identical length-$t$
prefixes survive and the squared norm is exactly $(5/8)^t/16$.

The series is absolutely summable in $L^2$ and almost surely.
Condition on the first letter and telescope to obtain the genuine
multi-step carry correction

~~~math
\mathbb E[J_j(n)-n/2+F_j(\xi_n)-F_j(\xi_0)\mid\xi_0]=0 .
~~~

Under digits subtract two such equations to center $J_1-J_2$.
For fresh parity of bias $p$ subtract the partner equation from
the centered driver count divided by $2p$. At $p=1/4$ this centers
$2J_D-J_j$ with correction $-F_j$. Centering $J_D-J_j$ this way
is impossible at that bias because its mean is $-n/4$ and stationary
integrable endpoint differences have mean zero. The feedback
coordinates are essential here. The relaxed three-step example of
[GF-668, §4](../../phase93/Coupled/README.md) did not retain them.

**Finite word concentration.** For the uniform floor tests, any
fixed width $k$ and tolerance $\epsilon>0$, all sufficiently large
$N$ and all allowed starts and laws, except with probability at
most $\exp(-bN)$ for some $b>0$, every output tuple frequency is
within $\epsilon$ of $2^{-sk}$ and every full frequency within
$\epsilon$ of $2^{-sk}$ times its empirical driver frequency.
Use all complete overlapping windows. Compactness and the cut
conclusion give uniform convergence of expected differences, or a
violating subsequence would give a violating limit. Conditional on
a block past the subblock still satisfies the floor by averaging.
Choose one fixed large block length with small conditional mean
errors and seam fraction, each below $\epsilon/4$. Discard the
bounded final remainder and apply bounded martingale difference
concentration to the centered block averages, then a finite union
bound as in GF-659 Lemma 2.6. This is a random-input result. No
endpoint mixing rate, individual integer trajectory result or
conclusion about the Collatz conjecture follows.

## 6. Triple tests and sharp boundaries

For three partners with constants one take $(3,5,7)$ or $(3,5,15)$.
The first triple is multiplicatively independent by prime factors,
the second has $3\cdot5/15=1$. All pairs in either triple pass
test 1. For **each of the four** sampled rows and every fixed
coset tuple, at $r\ge5$ the three cycle orders are
$2^{r-2},2^{r-2},2^{r-h+1}$ with $h=4$ for 7 and $h=5$ for 15.
Hence the logarithmic sizes
are $3r-7$ and $3r-8$ respectively at $r\ge5$, with zero entropy
deficit relative to the product cycles. Each further lift has
three independent binary directions. A multiplicative relation
among the **bases** gives no relation among three independently
advanced exponents.

For an explicit attempted obstruction let $X_j$ be the exponents
modulo the three orders and $Q$ their minimum. The kernel of
$X_1+X_2-X_3\bmod Q$ has size product of orders divided by $Q$.
Its uniform law has full product projections on every pair by
counting the equally numerous completions. The mixed character
$\exp(2\pi i(X_1+X_2-X_3)/Q)$ is identically one there and averages
to zero on the full group. The deficit is exactly $\log_2 Q$ bits.
The kernels themselves are compatible as $r$ increases. At a
kernel point the three possible exponent increments by old orders
are constrained by one affine binary equation at the next level,
since at least one old order equals $Q$. Thus there are four
lifts, with difference space of rank two versus three.
Neither triple is trapped in this kernel. A single-coordinate
advance changes the character and the proved product laws assign
positive mass to each such step even conditional on slope residues.
The analogy with [GF-687](../../phase95/Hidden/README.md) is the
need to test full support despite correct proper projections.
Here the kernel is a rejected candidate, and §§3–4 supply the
dynamical argument. No theorem on digit powers is transferred.

**Pair boundaries.**

* Distinct multipliers allow overlapping cosets, even $m_1=m_2=1$.
  Negative signs were retained throughout. For $3,-3$ test 1
  fails and equal frequencies give zero drift. The digit theorem
  applies, as does fresh fair parity by prefix bijection. The general
  nonfair parity case is **Open** here. For unequal shared powers
  the first unresolved implication in the resonant case is (1)
  when $u p_a=v p_d$ on a positive component. Short arithmetic
  returns by themselves give no collapse.
* Coincidence for every digit stream holds exactly for equal
  multipliers with $(c_2,C_2,M_2)=\lambda(c_1,C_1,M_1)$ at the
  start for an odd unit $\lambda$. Sufficiency follows by scaling.
  Necessity follows by equating $(q_j(w)-C_j)/M_j$ for the three
  streams with ones at no positions, only 0, and both 0 and 1.
  The successive differences are $-c_j/(a_jM_j)$ and
  $-2c_j/(a_j^2 M_j)$. Thus if normalized cosets overlap for
  equal multipliers, some admissible starts have identical records
  and only one cycle of slope entropy, even with fresh fair bits.
  This proves necessity of the digit criterion for uniformity on
  entire coset cylinders. For $a=3,c_1=1,c_2=-1$, slopes $1,1$
  instead give disjoint normalized cosets modulo 8. GF-681 covers
  digits there. General biased parity on that cylinder remains open.
* With identical maps $(3,1)$, slopes one and intercepts $0,1$,
  digit word 001 in time order gives identical states $(2,3)$
  with probability at least $\delta^3$. With zero intercepts
  and slopes $1,11$, the ratio is in $H_3$ but is no integral
  power of 3. Exact slope equality never occurs. The fixed-start
  limit question is separate from failure on the whole cylinder.
* With even slope 2 in the second copy from zero its parity stream
  is a one-step delayed copy of the first at slope 1, defeating
  longer windows even when fair width-one tests pass. Multiplier
  $1$ with $c=-1$ from $(0,1)$ copies the digits, and $-1$ has
  bounded order. Even $c$ would make the odd numerator odd.
  Choosing $C_j=-M_j[B^N]$ after seeing the digits forces zeros
  and violates the conditional start hypothesis. These are the
  state distinctions in GF-659 Controls §§1–3.

## 7. Loss of the floor in actual cut laws

**Feedback theorem.** For $(3,1),(5,1)$ from zero intercepts and
unit slopes one, there are genuine cut limits with a uniform
past-only bound $1/4$, both parity marginals fair at one letter,
and **joint slope entropy $r+O(1)$**. Thus the loss can be linear.

Keep the integer $Z=J_E-J_F$ from time zero. On agreement of
intercept parities take a fresh fair digit. On disagreement choose
the digit so the step of $Z$ is toward zero with probability $3/4$
and away with probability $1/4$, using equal chances at zero.
This is causal in any one chosen row by the prefix bijection.
Write $L$ for the event of disagreement before the step. All
letters given the past and state have both chances at least $1/4$.

Here is tightness on the unbounded counter. Let $m_N(z)$ be the
expected number of visits with $Z=z,L$ at times $0,\ldots,N-1$.
For $z\ge0$ expected upcrossings of the edge $(z,z+1)$ minus
downcrossings equal $\Pr(Z_N>z)\ge0$. Consequently

~~~math
m_N(1)\le (2/3)m_N(0),\qquad
m_N(z+1)\le m_N(z)/3 \quad(z\ge1)
~~~

and the reflected bounds hold as well. From **every** state some
length-three digit word meets $L$ before its end, by the mod-8
escape table below. The probability is at least $4^{-3}$.
Until that first disagreement the level stays fixed. Charging
each start to a visit within three positions gives

~~~math
4^{-3}\sum_{t<N}\Pr(Z_t=z)\le3m_{N+2}(z).
~~~

Continue the same rule for two extra steps for this bound.
Hence uniform cuts have geometric level tails. The extended cuts
including $Z$ have stationary subsequential limits by tightness
and telescoping. The feedback rule survives on all finite cylinders
by continuity at each level, so this constructs actual invariant
laws of the full recurrence. In each, $\Pr(Z=z,L)$ obeys equality
in the two geometric relations by stationary edge balance, with
positive total mass by escape. In particular the mean increment
is zero. On $L$ the two parity bits sum to one and off $L$ both
are fair in conditional mean. Their stationary means are each
$1/2$.

At $r\ge3$ the two exponents are modulo $2^{r-2}$ and their
difference equals $Z$ modulo that order, an identity preserved
under passage to the limit. Thus joint entropy is at most
$r-2+H(Z)$ with $H(Z)$ bounded by the geometric tail. One cycle
alone has entropy at least $r-2-\log_2 4$, since stationary moving
mass is constant around its cycle and each point moves with
probability at least $1/4$. The two-sided floor must fail uniformly
by §1. Even the parity words themselves cannot be independent fair
streams, since their count difference over $n$ steps is tight by
stationarity of $Z$, whereas for independent fair words its largest
atom is $\binom{2n}{n}/4^n\to0$.

**Separate bias control.** From the origin sample i.i.d. $E$ with
bias $1/4$ and read the induced digits as driver. These finite digit
laws have the past-only bound $1/4$. Given that all digits after
the first are zero, the two possibilities correspond to inputs
0 and 1 with parity counts 0 and $\lceil N/2\rceil$. The chance
of first digit one is $1/(1+3^{\lceil N/2\rceil})$. In actual cuts
the digit stream is fair and the parity $E$ remains biased by §1.
A marginally fair digit law does not certify a conditional floor
given the incoming state. This also refutes transferring a floor
by a prefix bijection alone.

## 8. Exact replay

Use Python 3.10 or later with just [verify.py](verify.py) in scratch.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Both outputs must equal [expected.txt](expected.txt) byte for byte
with LF endings and empty standard error. Checks raise exceptions
and use only integers and exact fractions for arithmetic.

* For each listed tuple with constants one, start at zero intercepts
  and slopes one. At each $t=0,\ldots,9$ enumerate all digit prefixes,
  apply the scalar maps directly, reverse each itinerary and weight
  the selected driver of weight $u$ by $3^{t-u}4^{9-t}$ out of $4^9$.
  Independently traverse all length-nine driver words by the updating
  recurrence. Compare full joint state tables modulo 32. Driver 0 is
  the digit, then parities in order. The cut uses times 0 through 8
  with denominator $9\cdot4^9$, the endpoint uses time 9. Each
  residue digest covers the unaveraged table sorted by the tuple
  of time and tuple of intercept-slope pairs. Hash the Python ASCII
  representation of each key, one space, decimal integer mass and LF
  with SHA-256.
* Check Haar transport of the proposed stationary products by
  enumerating all mod-4 carry and odd slope inputs for each fixed
  sampled bit. The output letters and new carry parities give a
  bijection on the carry inputs. Separately check cycle permutations
  including translated cosets through precision 8. At precision 7
  compare pair products with a single common exponent modulo the
  larger order. The latter artificial measure has the correct
  marginals but loses the log of the smaller order. Enumerate
  unrestricted returns through precision 16. For both triples
  compare orders, full and kernel phase histograms, pair projections
  and all next lift fibers above kernel points at precisions 5–7.
  All reported deficits use uniform measures on the indicated sets.
* Check (4) at $t=4,d=3$ for every earlier flip and pivot word
  of length 7 for $3,-3$, two output maps and all eight lifts
  over selected low residues. Check that raw unscaled arguments
  fail the identity somewhere. Compute the two relative prediction
  squares through time 4 with all Haar residues and weighted words.
* At each of the $8^2\cdot4^2$ mod-8 starts enumerate the eight
  length-three words and check both signs of the count difference.
  This finite exhaustion proves the uniform escape input in §7
  because all three letters depend only on those residues.
  Traverse the feedback tree to length 12. Check every transition,
  exponent difference modulo 32, finite edge balances with the
  endpoint correction, three-step charging, and the normalized
  disagreement-time weights $1/3$ at zero and $2/3^{j+1}$ at
  each of $\pm j$ for $j>0$, including the exact omitted tail.
  The feedback digest uses keys $(t,Z_t)$ and denominator $4^{12}$.
  Also check the inverse conditional probabilities through length
  16, scaled copies, coset membership and coalescence.
* Deliberately alter a mass, remove a kernel point, translate a
  kernel while preserving its pair laws, alter a crossing flux,
  demand a long return for shared powers and discard a carry bit.
  Each test must reject with its specified reason. Identification
  of infinite cut laws uses the proofs above. The finite tables
  alone give no limit theorem.
