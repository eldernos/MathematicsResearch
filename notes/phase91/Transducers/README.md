# When do affine parity records decorrelate?

**Paper proof · D1.** Let $a,c$ be odd integers. On the 2-adic integers let
$T_{a,c}$ divide even $y$ by two and send odd $y$ to $(ay+c)/2$.
Read ordinary bits $B$ in chronological order, least significant first.
Write $X_n=\sum_{i<n}2^i B_i$. For any offset $c_0$ and odd slope $m$
in the 2-adics, form the continuing record
$E_i=T_{a,c}^i(c_0+mX_n)\bmod 2$ for $i<n$.

**Exactly the multipliers with $|a|\ge3$** give the following uniform
theorem. Sample either row $R=B$ or $R=E$ and compute the other row $W$.
Conditioned on the incoming state and **all other sampled letters**, each
value of each sampled bit must have probability at least a fixed
$0<\alpha\le1/2$ almost surely. For every fixed width $\ell\ge1$ and
tolerance $\varepsilon>0$, except with probability at most
$\exp(-bn)$ for all $n\ge n_0$, simultaneously for all width-$\ell$
words $u,v$,

~~~math
|f_n(W;v)-2^{-\ell}|\le\varepsilon,
\qquad
|f_n(R,W;u,v)-2^{-\ell} f_n(R;u)|\le\varepsilon .
~~~

Frequencies count overlapping, complete windows divided by $n-\ell+1$.
The constants $b>0,n_0$ are uniform over the state, sampled direction
and admissible laws. In fact they can be chosen using only
$\alpha,\ell,\varepsilon$ and an upper bound $K$ on $v_2(a^2-1)$,
uniformly in odd $c$. For an infinite law satisfying the hypotheses on
every prefix, summability and countably many tests give almost sure
convergence. The partner is normal. Joint base-four normality follows
when the sampled row is normal. No limiting law for that row is assumed.

[Editing and recovery](Editing.md) deduces a single sparse edit for
**all integer quadruples** $(a,c,c_0,m)$ with these properties, with
separate product conclusions and recovery from any one partner given its
parameters and the designated header parameters. [Finite replay](verify.py)
and [expected output](expected.txt) are a **Finite certificate** only.
The generalization has no Lean claim. Cross-model review is not independent
human peer review.

## Exact cuts and the inverse

Put $C_0=c_0$, $M_0=m$, $J_i=\sum_{h<i}E_h$. For $b=B_i$,
$e=(C_i+M_i b)\bmod2$ use

~~~math
2C_{i+1}=a^e(C_i+M_i b)+ce,\qquad M_{i+1}=a^e M_i.
~~~

Then for every 2-adic $z$,

~~~math
T_{a,c}^i(c_0+m(X_i+2^iz))=C_i+M_i z,\qquad
C_i=T_{a,c}^i(c_0+mX_i),\qquad M_i=m a^{J_i}.
~~~

The initial identity is immediate. Substitute $b+2z$ at the previous
cut. Its image has parity $e$ independent of $z$ and applying the indicated
branch gives the update, proving consistency for every extension. The
slope changes by $(a-1)M_i$ on an odd step and by zero otherwise. It
stays 1 modulo two. Thus $B_i=E_i\oplus(C_i\bmod2)$, giving compatible
prefix bijections with the same update in reverse decoding. At precision
$r$ the numerator determines $C_{i+1}$ to $r-1$ bits, and the slope
survives to $r$ bits. Hence $r$ incoming bits in each parameter and
state variable suffice for $r$ steps either way.

For parity word $v$ with ones at $d_0<\cdots<d_{k-1}$ put
$q_r(v)=-c\sum_{j<k}2^{d_j}a^{-j-1}\bmod 2^r$ and write $d_r$ for
the low-first word value. Indeed unfolding on $y$ with that record gives

~~~math
2^r T_{a,c}^r(y)=a^k y+c\sum_{j<k}2^{d_j}a^{k-1-j}.
~~~

Each addition at step $d_j$ is multiplied by the remaining odd factors
and weighted by $2^{d_j}$ after clearing denominators. Taking
$y=c_0+mX_r$ also gives the exact closed offset. At any cut the next
$r$ bits obey $q_r(E)=C+M d_r(B)\pmod{2^r}$. In particular
$q_r(v)\bmod 2=v_0$.

## Exact orders, including the first levels

For $a\ne\pm1$ set $s=v_2(a-1)$, $t=v_2(a+1)$ and $h=s+t\ge3$.
Exactly one of $s,t$ is 1. Raising an odd number to an odd power
preserves the valuation of its difference from 1 by the geometric sum.
The first squaring gives $h$ and each subsequent squaring adds one
because every odd square is 1 modulo 8. This proves the lifting formula
$v_2(a^n-1)=s$ for odd $n$ and $h+v_2(n)-1$ for even $n>0$,
also for negative $a$. Thus for every $r\ge1$ the order $o_r$ is 1
if $r\le s$, and otherwise

~~~math
o_r=2^{\max(1,r-h+1)},\qquad I_r=2^{r-1}/o_r .
~~~

Here the index formula applies also when the order is 1. It follows that
$I_r\le2^{h-2}$ with equality for $r\ge h$. Indeed $s\le h-1$ and
for $s<r\le h$ the index is $2^{r-2}$. The exponent $h-1$ would
overcount by a factor of two. For $1$ the order is always 1. For $-1$
it is 1 at $r=1$ and 2 thereafter. Only these two have unbounded index.

| Multiplier | s | t | Generated residues mod 8 | Index at r = 3 | Index for r ≥ 4 |
|---:|---:|---:|:---|---:|---:|
| 3 | 1 | 2 | 1, 3 | 2 | 2 |
| 5 | 2 | 1 | 1, 5 | 2 | 2 |
| 7 | 1 | 3 | 1, 7 | 2 | 4 |
| 9 | 3 | 1 | 1 | 4 | 4 |
| −3 | 2 | 1 | 1, 5 | 2 | 2 |
| 1 | ∞ | 1 | 1 | 4 | $2^{r-1}$ |
| −1 | 1 | ∞ | 1, 7 | 2 | $2^{r-2}$ |

In particular $-3$ and 5 both preserve the slope modulo 4, and 9
preserves it modulo 8. These restrictions persist even at stationary
cuts. They cost only a bounded number of entropy bits.

## D2 · A sufficient criterion and proof

Here is the argument in a form separating what must be checked for
another conversion. It follows the [B1 entropy proof](../Collatz/Core/README.md)
with an atom bound directly from the conditional move probability.

1. Use compatible bijections on binary prefixes with causal decoding,
   a compact metric state family retained at cuts and continuous updates
   and finite readings in either direction. Include any fixed parameters
   as unchanged coordinates.
2. For the admitted laws require closure under conditioning on the past
   and restriction to the next block. At a uniform cut require stationary
   subsequential limits, with the law of the first-bit-flipped sampled
   block and **recomputed** partner dominating the original pair law by a
   constant $\gamma>0$ independent of block length.
3. In every such stationary limit require a finite state observable $U_r$
   with $H(U_r\mid P^r)\ge r-o(r)$ in bits, where $P^r$ is the original
   paired prefix. From $P^r$ and the recomputed partner require recovery
   of $U_r$ up to conditional entropy $o(r)$. A unit difference below
   gives exact recovery.
4. Test bounded signed window averages using uniformity over the retained
   states. Closure in step 2 then gives the same expectation bounds
   conditional on the history of each block.

These are sufficient conditions for the proof. Even the bijection can
be relaxed for a one-way result with delay, as explained below.

### Stationary limits and domination

Condition first on the incoming state. It suffices to argue for arbitrary
sequences of deterministic states and admissible laws. Keep $a,c$ fixed,
or allow them to vary in the compact 2-adic set of odd pairs satisfying
$a^2\not\equiv1\bmod 2^{K+1}$. Along a subsequence they converge to
fixed parameters there. All cut formulas, including the squaring argument,
hold on this set. The cut consists of the two remaining rows and state
$(a,c,C,M)$, with $M$ odd. Consistency at each finite precision is a
closed condition. Shift both rows and apply the continuous update.
Extend the sampled row with zeros and compute the entire partner before
drawing an independent uniform cut in $[0,n)$. Weak subsequential limits
exist by compactness. They are stationary since shifting changes the
average of any bounded continuous test by at most twice its supremum
norm divided by $n$.

At a complete cut, the past determines the current state. The two-sided
lower bound survives averaging away any letters except the bit being
tested, with the past retained. Thus each sampled word with its first bit
flipped has conditional probability at least $\gamma=\alpha/(1-\alpha)$
times the original word probability. Applying the bijection at that same
cut and averaging proves the domination in step 2, since the flip is an
involution on sampled words. For fixed $r$, at most $r-1$ terminal cuts
are incomplete. All these finite tests are continuous, so domination
passes to the limit. Also $E_0=1$ at the cut selects one of the two
sampled bits given the past, in either direction. Hence in the limit

~~~math
\Pr(U_r=x,E_0=1)\ge\alpha\Pr(U_r=x),\qquad U_r=M\bmod2^r .
~~~

### Entropy of the slope given both rows

Stationarity and $M'=a^{E_0}M$ cancel the term with $E_0=0$, giving
the exact change law

~~~math
\Pr(U_r=x,E_0=1)=\Pr(U_r=a^{-1}x,E_0=1).
~~~

Every odd residue has orbit length $o_r$. The mass on the right is
at most $1/o_r$, so every slope atom is at most
$2^{K-1-r}/\alpha$. Consequently $H(U_r)\ge r-K+1+\log_2\alpha$.
No mixing between cosets is needed. Merely having positive *unconditional*
move probability would allow a stationary mixture with a frozen component
(for example mix a moving stationary law with the all-zero fixed cut
at $C=0,M=1$). Alternatively, absence of an all-zero future suffices
for this entropy rate. On the event of a first move within $L$ sites,
of probability $p_L$, the slope is unchanged up to that move. Each
conditional atom is at most $L/(p_L o_r)$ by stationarity and a union
bound. Lower bound the entropy by $p_L\log_2(p_L o_r/L)$, let $r$
grow and then take $p_L\to1$.

Write $P_i=(B_i,E_i)$ and $\rho=\lim H(P^n)/n$, which exists by
subadditivity. For fixed $k$, $H(P_i\mid P^i,U_k)$ equals
$H(P_i\mid P^i,M_i\bmod2^k)$ since multiplication by the known
$a^{J_i}$ is invertible. This sequence decreases weakly in $i$ by
dropping the earliest letter and shifting by stationarity. Its Cesàro
limit is $\rho$ by the chain rule since $H(U_k)\le k$. Thus **every**
term for **every** $k$ is at least $\rho$. Taking $k=r$ now gives

~~~math
I(U_r;P^r)\le H(P^r)-r\rho=o(r),\qquad H(U_r\mid P^r)=r-o(r).
~~~

### From the changed record to exact product laws

Use primes for the flipped and recomputed block. Subtract the inverse
relations at the same state to obtain, modulo $2^r$,

~~~math
q_r(E')-q_r(E)=U_r\bigl(d_r(B')-d_r(B)\bigr).
~~~

When sampling digits the difference on the right inside parentheses is
$\pm1$. When sampling parities the left side is odd, forcing that same
unit property. Thus $P^r,W'$ recover $U_r$. With $R'$ determined by
$P^r$, the recomputed record itself satisfies

~~~math
r-o(r)\le H(W'\mid P^r)\le H(W'\mid R')
\le 1+\gamma H(W^r\mid R^r)+(1-\gamma)r .
~~~

The first bound uses recovery (even $o(r)$ residual entropy suffices).
The last uses a mixture coin of weight $\gamma$ for the original law
by domination. Hence $H(W^r\mid R^r)/r\to1$. Stationarity and the
chain rule give $H(W^{kr}\mid R^{kr})\le k H(W^r\mid R^r)$.
Letting $k$ grow forces equality to $r$ at each fixed width $r$.
Thus every sampled prefix of positive mass has a uniform conditional
partner in the stationary law. This conclusion conditions on the sampled
word alone. A fixed incoming state and sampled word determine the
partner exactly.

### Uniform averaging and exponential tails

A failure of uniform convergence of any expected signed discrepancy
would give a sequence of deterministic parameters, states and laws
with one test bounded away from zero. Fix the direction and test along
a subsequence. Passing to a stationary limit contradicts the product law,
since only $\ell-1$ terminal starts are lost. Random incoming states
follow by integration.

For $0<\varepsilon\le1$ choose $L\ge8\ell/\varepsilon$ with all absolute
expected signed errors at most $\varepsilon/4$ at length $L$. Each
test averages either $1_{W=v}-2^{-\ell}$ or its product with $1_{R=u}$.
On successive full blocks of length $L$, conditioning on the past
preserves the bit bound by the tower property, so each internal average
has conditional mean within that tolerance. The omitted share is at
most $L/n+(\ell-1)/L\le\varepsilon/4$ for $n\ge8L/\varepsilon$.
Each average has range of length one. Applying the conditional Hoeffding
bound to the centered block sums and using $\lfloor n/L\rfloor\ge n/(2L)$
gives failure probability at most

~~~math
2(2^\ell+4^\ell)\exp(-n\varepsilon^2/(4L)).
~~~

Absorb the prefactor for large $n$. Larger tolerances are trivial.
For rational inputs $L$ is searchable by maximizing both signs over
the probability simplex with $(1-\alpha)p_w\ge\alpha p_{w^{\oplus i}}$
for every word and bit. Enumerate both directions and residues of
$a,c,C,M$ at precision $\max(L,K+1)$ with the indicated restrictions.
These finite rational linear programs suffice by precision survival.
Uniformity over unbounded $K$ fails. At length $n$ take $a=1+2^n$,
$c=-1$, $(c_0,m)=(0,1)$. This agrees with the identity coding to
precision $n$.

[Failure controls and source comparison](Controls.md) detail the
exceptions and their scope.

## Reproducing the finite checks

Run the following in this directory with Python 3.10 or later.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Compare each stdout byte stream with [expected.txt](expected.txt)
using LF endings. The checker uses only the standard library. It
enumerates orders through precision 16 and compares the cut update
with direct iteration on signed extensions through width eight,
including both flip directions. It also tests bounded-state controls,
delays, the actual identity code and rejection of invalid parameters,
orders, indices, records, lifts, slopes and header fields.

With $(5,1,0,1)$ the ordinary nine-zero example gives both rows
000000001 and outgoing state $(3,5)$. Five forced-header batches on
the alternating source beginning with zero recover 116 original bits
from 187 parities. The four-entry example in the checker uses the
parity of the binary digit sum of the zero-based site index and protects
three bits. It recovers 243 bits from 377. Both examples check every
intermediate deadline and compare the scaled records. Fingerprints
hash the ordinary bytes followed by the designated parity bytes, one
byte 0 or 1 per site. Invalid count or rank fields can be detected.
Syntactically valid corruptions need not be detected.
