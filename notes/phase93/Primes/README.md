# What truncated cuts can certify for increasing primes

**H1 · OBSTRUCTION_PROVED (Paper proof).** At prime boundaries, retaining
$m=m_k$ bits of each state coordinate leaves $k-o(k)$ bits of conditional
prime entropy **if and only if** $m=o(k)$. At every such precision even
the entire ordered trace of truncated cuts, augmented by the *exact*
slopes and the unchanged primes, admits a continuous lift with covariance
tending to one for the output word 01. At fixed precision one can prescribe
the whole bad-block pattern if only the truncated slopes are required.

The obstruction concerns bounds uniform over the lifts of those observations.
The lift uses one initial 2-adic offset, chosen once for the whole run.
The actual initial offset is exactly zero. **Open** whether that distinguished
lift has vanishing covariance. With the exact start and exact input there is
only one trajectory, so a different trajectory preserving both is impossible.
There is no conclusion about a reciprocal-prime sum or BC-48.

## The genuine sum

Use the [Phase 92 F1 conventions and BA-358](../../phase92/Continuing/README.md).
List the primes from 2 in increasing order. Consume the printed high-first
bits $w$ in chronological order, so $X(w)=\sum_{j<k}2^jw_j$ and
$X(1011)=13$ for 11. Start at $(C,M)=(0,1)$ and for each bit $b$ emit
$e$ before updating by

~~~math
 e=(C+Mb)\bmod 2,\qquad
 (C',M')=((3^e(C+Mb)+e)/2,3^e M).
~~~

Writing $T(y)=(3^{y\bmod 2}y+(y\bmod 2))/2$, after $t$ bits of
low-first value $D$ we have $T^t(D+2^t z)=C+Mz$ by substitution.
Thus $C=T^t(D)$ and $M=3^J$ for the total number $J$ of earlier ones
in the output. Keep both full integers throughout. Denote the primes of
width $k$ by $p_1<\cdots<p_n$, their words by $w_i$, and their incoming
states by $(C_i,M_i)$, including **all** smaller widths.
Put $S_i=(C_i,M_i)\bmod 2^k$. The next $k$ parities need only these
residues since each step consumes one bit of precision.

Fix one length $\ell\ge1$, word and rational $\varepsilon>0$ in the
input, output or aligned pair alphabet of size $q=2,2,4$ respectively.
For $k\ge\ell$, $A(s,w)$ indicates absolute frequency error strictly
greater than $\varepsilon$ from $q^{-\ell}$ among $k-\ell+1$ overlapping
internal starts, computing output from state $s$. Write $a_i=A(S_i,w_i)$,
$B=\sum_i a_i$. Under the uniform index $i$ the exact sum is

~~~math
 \Gamma_k=\sum_s {\rm Cov}({\bf1}_{S_i=s},A(s,w_i))
 =\frac Bn-\frac1{n^2}\sum_{i=1}^n\sum_{j=1}^n A(S_i,w_j).
~~~

Expand the two expectations separately. The second term is at most
$O(k e^{-ck})$, uniformly over the list of odd-slope states. This uses
the [GF-651 fixed-state bound](../../phase91/Collatz/Core/README.md)
as applied in [Phase 92 F2](../../phase92/Continuing/README.md), injectivity
of the words and the prime number theorem $kn/2^k\to1/(2\log 2)$
(**External input**, natural log). No independence of primes is used.
The input-only covariance is identically zero. For the other rows the
missing estimate is $B=o(n)$ for every fixed test. This would suffice
by the all-prefix argument of F2. Neither the order selected in GF-662
nor the [GF-652 reversed reset](../../phase91/Collatz/Primes/README.md)
computes these $a_i$.

## How much entropy survives a cut?

Put $U_i=(C_i,M_i)\bmod 2^m$, $1\le m\le k$, and let $d_m$ be the
order of 3 modulo $2^m$, respectively $1,2,2^{m-2}$ for $m=1,2,m\ge3$
by the squaring argument in BA-358. **Every** fibre has size at most

~~~math
 2^{k-m}+1+\left\lfloor\frac{k(n-1)}{d_m}\right\rfloor .
~~~

Indeed count all slots emitting $0^k$ together. In the fibre these
require $X(w_i)\equiv-C_i/M_i\bmod 2^m$, fixing the first $m$ printed
bits and leaving at most $2^{k-m}$ distinct words. Each other slot
increases $J$ strictly, so their incoming exponents are distinct in
one class modulo $d_m$ and span at most $k(n-1)$. This proves the
bound. At $m=k$ it even gives at most **four** eventually, since
$k(n-1)/2^{k-2}\to2/\log 2<3$. This sharpens the earlier six-word
upper bound by charging all zero outputs only once.
In particular $H(W\mid S_i)\le 2$ bits eventually, strengthening
the BA-358 bound $\log_2 6$.

With entropy in bits, $W=w_i$ for a uniform index, the fibre bound and
the at most $2^{2m}$ labels give

~~~math
 \log_2 n-2m\le H(W\mid U_i)\le k-m+O(1).
~~~

This proves the stated equivalence, including along subsequences.
At precision zero the cut is constant. For $k-m=o(k)$ the first $m$
parities determine the frequency up to $(k-m)/(k-\ell+1)$ by filling
the rest arbitrarily, with a possible threshold ambiguity. This range
leaves only $o(k)$ bits of entropy.

### Testing a replacement on the actual run

Even allow a growing string of $h$ consecutive preceding prime gaps,
$h\log k=o(k)$, with $m=o(k)$. Discard the first $h$ slots in the
width for this estimate only. At most $h2^k/k^3$ further slots see a
gap larger than $k^3$, by summing the gaps and charging each to at most
$h$ slots. Thus outside $o(n)$ slots the label consisting of $U_i$ and
these gaps takes at most $2^{2m}k^{3h}=2^{o(k)}$ values. The same count
works with any additional $o(k)$ bits, even from the full history.
The conditional entropy stays $k-o(k)$ by splitting on the exceptional
event and bounding its entropy cost by $1+o(n)\log_2(n)/n$.

Choose any one full representative state of odd slope per label,
even after inspecting the data. The fraction of positives $\widehat a_i$
from testing $w_i$ on that representative is at most

~~~math
 \frac{h+h2^k/k^3}{n}+O(2^{2m} k^{3h} k e^{-ck})=o(1)
~~~

without extra bits, by a union of fixed rows. Extra bits multiply the
second term by $2^{o(k)}$. Consequently on the **actual** trajectory

~~~math
 \frac1n\sum_i |a_i-\widehat a_i|=\Gamma_k+o(1).
~~~

Thus the vanishing approximation error needed for this approach is
itself equivalent to the desired estimate. An unrestricted function
of the entire word could recompute its history. The assertion here
concerns representative rows, or more generally predictions with the
same uniform row cap.

For $x=2^k$, the classical [Siegel–Walfisz and Bombieri–Vinogradov
ranges (Harper, §7)](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf#page=11)
are respectively moduli up to $(\log x)^A$ for fixed $A$, and an
aggregate error bound up to $\sqrt{x}/(\log x)^D$ with $D$ depending
on the saving. The latter does not promise a small relative error for
each specified large modulus. Modulus $2^k=x$ separates the primes
individually. Also $p\bmod 2^m$ reads the printed suffix whereas
$X(w_p)\bmod 2^m$ reads the prefix in reverse place value. Neither
progression theorem supplies a weight depending on the accumulated
orbit. These ranges are context only.

## An exact obstruction with a single continuous recurrence

Fix any schedule $1\le m_k\le k$, $m_k=o(k)$. The observations are the
ordered primes and the genuine $U_i$ at **every prime entrance**,
including width changes. They include all joint statistics of these
labels with prime residues and consecutive gaps of any lag. We may also
specify any finite initial output segment and any finite precision of
the initial zero. Consider all trajectories satisfying these observations
with initial state $(z,1)$ for one $z\in\mathbb Z_2$ and the same update
at every bit. No distribution on $z$ is used.

**Lifting lemma.** For fixed input, any prescribed infinite parity string
determines exactly one such initial offset before imposing observations.
Indeed, changing the offset by $2^t$ preserves the first $t$ parities
and adds $3^J$ to the offset at time $t$, flipping the next parity.
This determines successive bits of $z$ uniquely and compatibly. Likewise
at any cut with fixed slope modulo $2^m$, agreement of the next $m$
parities is equivalent to agreement of the incoming offsets modulo
$2^m$. The same first-difference proof applies. Thus the observations
impose the actual prefix of $m_k$ parities in each block and the cumulative
output-one count modulo $d_{m_k}$ at its entrance. These conditions are
also sufficient. Copying finitely many early widths enforces the requested
initial precision. Every finite construction can be replayed with one
nonnegative integer offset by taking its residue through the final site.

**Maximum even with exact slopes.** Take the fixed output test 01,
$\ell=2$, $\varepsilon=1/8$. In every sufficiently late block keep
the prescribed prefix and append $1^u0^v$, where $u,v$ count the
actual ones and zeros in the remaining tail. This preserves every
block total, hence every exact boundary slope. The lifting lemma realizes
the entire prescription at once. At most $\lfloor m_k/2\rfloor+1$
occurrences of 01 remain, so all late blocks fail. The same row bound
gives $\Gamma_k=1-O(k e^{-ck})$ for this trajectory, the asymptotic
maximum. The fibre proof still applies.
In particular the preceding representative-row estimate applies on
this lift with the very same gap and cut labels. Its approximation
error tends to one, even for representatives chosen specifically for
this lift. Thus a uniform error estimate loses the entire main term.

There is an exact converse for individual blocks under these stronger
observations. Let $f$ count 01 in the fixed prefix, $b$ indicate that
its last bit is zero and $a=\lceil(k-1)/8\rceil-f$. Eventually $a>0$.
A passing completion with those totals exists exactly when

~~~math
 a\le\min(u,v+b).
~~~

Each further 01 uses one new one and one distinct zero, possibly the
last prefix zero. Conversely use $(01)^a$ if $v\ge a$, and otherwise
start with $1(01)^{a-1}$ using the prefix zero. Append unused ones
then unused zeros. This attains the lower passing threshold and for
large $k$ is below the upper one. Choices in different blocks are
simultaneous by the lemma. Thus if the actual output-one test at
tolerance $1/4$ has $o(n)$ failures, all but $o(n)$ blocks admit
both outcomes even with exact slopes, since $u,v\ge k/4-m_k$ there.

**Both extremes at fixed precision.** More generally suppose
$2^{m_k}=o(k)$ and retain just the truncated slopes. At every sufficiently
late slot prescribe either status independently. For failure use the
sorted tail above. For success append

~~~math
 (01)^r 1^s 0^{k-m_k-2r-s},\qquad
 r=\lfloor(k+1)/4\rfloor-f.
~~~

Here $r>0$ eventually. In **either** construction adjust the new number
of tail ones so the cumulative count at the next entrance agrees with
the true count modulo the *next* order $d_{m_{\rm next}}$. For failure
choose the tail length of ones as the least nonnegative required residue,
and for success choose $s$ that way after accounting for the $r$ ones.
These fit since the next order is $o(k)$ even at a width change.
The success tail adds exactly $r$ occurrences including the join.
Induction and the lemma give a single trajectory for any assignment.
In particular all-pass and all-fail trajectories share the ordered
observations, so any common predictor from those observations has mean
absolute error at least $1/2$ on one of them in each late width.
The constant $1/2$ attains this worst-case error for real predictions.
For deterministic binary predictions the entire complementary pattern
can be prescribed instead, giving error one.

This is a limitation of using the truncated trace as the entire state
information. It survives even exact gap data. It does **not** exclude
an argument exploiting the exact origin, a bound on the full integer
carry, or observations at internal bit positions. The constructed
offset may depend on the whole sequence. No step replaces the genuine
state when evaluating the genuine sum.

## A nonlocal test that retains the origin

For $1\le H<n$ put $R_H=\sum_{d=1}^H\sum_{i=1}^{n-d}a_i a_{i+d}$.
Partition into consecutive groups of size $H+1$ with a possible short
last group. Squaring the group counts and using Cauchy gives the
two-sided test

~~~math
 B^2\le \left\lceil\frac n{H+1}\right\rceil(B+2R_H),
 \qquad R_H\le HB .
~~~

In particular for $H=\lfloor\sqrt n\rfloor$, $\Gamma_k=o(1)$ is
equivalent to $R_H=o(nH)$. A fixed $H$ leaves the diagonal cost
$B$ in the first bound and even regularly spaced isolated bad slots
could evade all those pairs.

Here is the precise **open arithmetic input** for this test. Form

~~~math
 L=(d+1)k,\qquad
 Y_{i,d}=\left(T^{t_i}(D_i)+3^{J_i}
 \sum_{j=0}^{d}2^{jk}X(w_{i+j})\right)\bmod 2^L ,
~~~

where $D_i,t_i,J_i$ use the genuine past from 2 with initial offset
zero. Among the indicated $(i,d)$ show that only $o(nH)$ have both
the first and last $k$-bit blocks of the $L$ successive parities of
$Y_{i,d}$ failing the fixed test with their respective inputs. This
is exactly $R_H$ by the cut identity. Changing the incoming offset by
$2^{L-1}$ flips the final parity alone within this window, so $L$ bits
are sharp for recovering the whole record uniformly. The sorted control
has $R_H=nH-H(H+1)/2$ eventually with identical prime gaps and truncated
cuts. The group estimate supplies no saving for the distinguished
zero lift without further arithmetic information.

## Finite certificate

Base `4ac16ebfe03d8d07e7358e634b10d613763a2c72`,
tree `de0bacd278cae84a4e5acb828c51d1d6467e2d58`.
Run from this directory with Python 3.10 or later and compare stdout
byte for byte with [expected.txt](expected.txt).

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

[verify.py](verify.py) follows all primes below 4096, checks a direct
whole-input orbit and replays every indicated lag at full precision
and with the top offset bit toggled. It checks the transition construction
for tails through length ten. Genuine rows show width, population,
distinct full residues, maximum fibre sizes at each precision, 01 failures,
product and covariance numerators (denominator $n^2$), lag cutoff and
pair count. Control rows show width, failures and both numerators.
They preserve both residues modulo four throughout, copying widths
below ten. The sorted run preserves exact slopes. The mixed run forces
failure at odd zero-based global prime indices and success elsewhere
from width ten. Offset digests use little-endian bytes padded to the
whole input length rounded up to bytes.

At width twelve the genuine 01 count of bad blocks is 19 of 255,
with 18 bad pairs through lag 15. The sorted and passing controls
give 255 and zero bad blocks. These are finite measurements only.
Cross-model review is not independent human peer review.
