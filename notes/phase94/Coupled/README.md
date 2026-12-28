# Joint slope entropy with a biased common input

Phase 94, [Package F](../../../docs/phase94-dispatch.md#f--joint-entropy-beyond-fair-bits).
Base `08b0ee98d904eb35add3838b6618a78c3519f707`.
Verdict **`GROWING_ENTROPY_PROVED`** for the common digit row *B*.
The infinite statements are **Paper proof**. The [replay](verify.py) is a
**Finite certificate** only. No Lean claim. Cross-model review is not
independent human peer review.

## Result and notation

Drive both continuing records by the **same digit** $b=B_i$, least
significant bit first. Start at any predetermined
$S=(C_1,M_1,C_2,M_2)$ with 2-adic intercepts and odd 2-adic slopes.
The main example has $(a_1,c_1)=(3,1)$, $(a_2,c_2)=(5,1)$ and includes
$S=(0,1,0,1)$. Write $S_j=(C_j,M_j)$ and
$e_j=E^{(j)}_i=(C_j\bmod 2)\oplus b$. Advance by $T_b$ with

~~~math
2C'_j=a_j^{e_j}(C_j+M_j b)+c_j e_j,\quad
M'_j=a_j^{e_j}M_j .
~~~

Write $J_{n,j}=\sum_{i<n}E^{(j)}_i$. A word $w$ of length $d$ has
integer value $[w]=\sum_{i<d}2^i w_i$ and weight $|w|_1=\sum_{i<d}w_i$.
Let $T_w$ apply the letters in
time order. For fixed state either output is a causal bijection of
input prefixes. Equivalently the output is the parity itinerary of
$C_j+M_j[w]$ under the map sending even $y$ to $y/2$ and odd $y$ to
$(a_jy+c_j)/2$. Its length-$d$ itinerary determines the initial residue
modulo $2^d$ by reversing each branch. These facts also follow by
induction from the update.

**Theorem F.** Fix $0<\alpha\le1/2$. At every finite length $N$ allow
any law on $B^N$ such that each letter, given all the other letters,
has each value with probability at least $\alpha$. Allow the incoming
state to vary arbitrarily with $N$. For a predetermined random state
impose the law condition given that state. This includes independent
bits with arbitrary $p_i\in[\alpha,1-\alpha]$, in particular fixed
$p=1/4$. Take any weak limit of the state and continuing rows at a cut
drawn independently and uniformly on $0,\ldots,N-1$ as $N\to\infty$.
Extend the finite input by independent fair digits. Any padding gives
the same limits since at most $d-1$ cuts truncate a $d$-word.
In each such limit the two
output rows are independent fair streams, jointly independent of *B*.
The slope pair $U_r=(M_1,M_2)\bmod 2^r$ satisfies, in bits,

~~~math
H(U_r)\ge 2r-O(1).
~~~

More precisely, on fixed starting slope cosets the two slopes have
independent Haar laws on those cosets, independent of all three future
rows. Here Haar means uniform on every finite residue projection.
The intercepts are independent additive Haar variables independent
of the slopes and future *B*. For the main pair the slope entropy on
fixed cosets is exactly $2r-4$ for $r\ge4$. The entropy lower bound
and row laws survive mixtures over cosets. The proof first obtains
$2r-o(r)$ without assuming the joint product law.

The theorem also holds for fixed odd integer $a_j,c_j$ with
$|a_j|\ge3$ and $a_1\ne a_2$, and for equal multipliers $a$ on disjoint
normalized slope cosets. With initial slopes $m_j$ the latter condition is
$(m_2/m_1)/(c_2/c_1)\notin\overline{\langle a\rangle}$ in the 2-adic
units. Constants can depend on these parameters and $\alpha$.
The [word and editing consequences](#6-word-laws-and-editing) specify
the finite-length quantifiers.

### Dependencies and nearest earlier results

| Source | Used here | Additional step here |
|---|---|---|
| [GF-655, D2](../../phase91/Transducers/README.md) | Order formula, one-slope balance and flip argument | Keep the conditional input law as part of the state |
| [GF-659, §§1–3](../../phase92/Partners/README.md) | Prefix inversion, information bound, non-collinearity, concentration | Obtain the missing joint entropy for digit inputs |
| [GF-668, §§1, 3](../../phase93/Coupled/README.md) | Fair proof and uniform escape | Use fair paths for a finite comparison inside a corrected process |
| [BA-362, §4](../../phase93/Coupled/README.md) | Inward drift after forgetting the carries | Overlapping carry laws, square-summable predictions and a torus integral identity |
| [GF-659 controls](../../phase92/Partners/Controls.md) and [editors](../../phase92/Partners/Editing.md) | State scopes and conditional coding theorem | Supply its independent nonidentical digit hypothesis |

## 1. Fair proof checked before perturbation

Write $h_j=v_2(a_j^2-1)$, $h=\max h_j$. For $r>h$, the order of
$a_j$ modulo $2^r$ is $o_j=2^{r-h_j+1}$ by repeated squaring.
Set $M=\min o_j$. Pass to a subsequence of deterministic starts with
convergent slopes $m_j$. Slopes at a cut belong to
$m_j\overline{\langle a_j\rangle}$ in the limit. Write
$M_j=m_j a_j^{X_j}$ at precision $r$ with exponent modulo $o_j$,
then reduce the exponents modulo $M$. Put $X=X_1$, $Z=X_1-X_2$.
For 3 and 5, $h=3$ and $M=2^{r-2}$. All cut limits are stationary
by the telescoping endpoint error $O(1/N)$ on bounded tests.

For a fair sampled row, any of the three rows can serve as driver.
Conditional prefix bijectivity gives fresh fair *B* independent of the
incoming state. Set $D=e_1\oplus e_2$ and
$q_d(x,z)=\Pr(X=x,Z=z,D=d)$. The two possible moves for $D=0$ are
$(0,0),(1,0)$ and for $D=1$ are $(1,1),(0,-1)$ in shear coordinates,
each with equal weights. Thus

~~~math
q_0(x,z)-q_0(x-1,z)
=q_1(x-1,z-1)+q_1(x,z+1)-2q_1(x,z).
~~~

Summing in $x$ makes the $D=1$ mass constant in $z$. By GF-659
Lemma 2.3 and Theorem 3.2 there is a fixed $k$ such that from every
allowed state some $k$-word gives unequal counts ($k=3$ here).
Consequently with probability at least $2^{1-k}$ some $D_i=1$ before
$k$, since the last digit is unnecessary to decide this event.
Until the first such time $Z$ stays put. Summing over that time gives
$\Pr(Z=z)\le k2^{k-1}/M$. The conditional $k$-step jump kernel at
$(x,z)$ preserves the cut mass $\pi=q_0+q_1$. Extend it periodically,
using an allowed state at empty sites. Its jumps $(A,J)$ obey
$0\le A\le k$, $|J|\le k$, $\Pr(A>0)=1-2^{-k}$,
$\mathbb E J=0$, and each strict sign of $J$ has probability at least
$2^{-k}$ by prefix bijectivity and unequal counts.

Here are the discrete parabolic ABP barrier and Gambler's Ruin
constants in GF-668 Lemmas 3.2–3.3, using the Markov chain with this
kernel $P$ only to construct test functions.
Use a box of $M$ columns and $3L$ rows with $k$ rows removed at each
horizontal edge, $L\ge2k$. Kill on exit and take a nonnegative reward
$g$ supported on the central $L$ rows. The Green sum $u$ is finite by
forward progress. Write $U=\max u$. Lines nonnegative on the full
row span and below the peak have parameter area at least
$2U^2/(3L)$ by integrating the allowed slopes at each peak height.
Assign a line to the last column it undercuts and the largest excess
there, ignoring ties of area zero. At a contact of slope $\beta$ the
jump gap $u(x,z)+\beta J-u(x+A,z+J)$ is nonnegative and has mean
$g(x,z)$. Forward jumps bound the intercept interval by
$g/(1-2^{-k})$ after averaging. Comparing the two extreme slopes
on $J>0$ bounds the slope interval by $2^k g$. Summing areas gives
$U^2\le(96/7)L\sum g^2$ for $k=3$.

From an incoming horizontal face the first interior point is at most
$2k-1$ rows from the outer edge. Stop on exit or hitting the central
strip. The stopped transverse coordinate is a bounded martingale,
including overshoot. Measured inward from the outer edge it ends
nonnegative and is at least $L$ on a hit, so the hit probability is
at most $(2k-1)/L$. The strong Markov property bounds the incoming
potential by $(2k-1)U/L$. Periodic stationarity gives
$\sum\pi g$ as incoming flux since $(I-P)u=g$ inside. Averaging the
left face over column shifts gives mass at most $108L/M^2$ and the
horizontal faces have mass at most $72/M$ for $k=3$. Summing strips
by Cauchy–Schwarz, for nonnegative $f$ on the torus,

~~~math
\sum\pi f\le\sqrt{96/7}
\left(\frac{108L}{M^{3/2}}+\frac{360}{L\sqrt M}\right)\|f\|_2 .
~~~

Taking $f=\pi$, $L\mid M$ dyadic between $\sqrt{2M}$ and $2\sqrt M$
for $r\ge10$ gives $\|\pi\|_2\le 2^{11}/M$, hence $H(U_r)\ge2r-26$,
with smaller $r$ trivial. This reproduces the fair estimate and
preserves GF-668 for all three fair directions. Only the **digit**
row is sampled in the rest of the proof.

## 2. Fixed bias and an overlapping carry constraint

First take i.i.d. $B_i$ with $\Pr(B_i=1)=p\in(0,1)$.
At intercept parities $(0,1)$ the one-step transverse drift is
$2p-1$, at $(1,0)$ it is $1-2p$, and it vanishes on the diagonal.
At $p=1/4$ these off-diagonal values are $-1/2,1/2$.
Even from $(0,1,0,1)$, the two-step differences for words of integer
values $0,1,2,3$ are $0,-1,0,1$. The drift is $-p(1-2p)$, equal
to $-1/8$ at $1/4$. The raw martingale and the mean-gap step both
fail. For a parity driver the digit probability could instead be
$p$ or $1-p$ according to the intercept.

Let $\rho_l$ be the joint law of $(X,Z,C_1,C_2)$ with intercepts
reduced modulo $2^l$ and slopes supplied by the exponent pair at
precision $r$ for the main pair. For $l+d\le r$, **the same** family
must satisfy both reduction from $\rho_{l+d}$ and

~~~math
\rho_l=\sum_{|w|=d} p^{|w|_1}(1-p)^{d-|w|_1}
             (T_w)_{*}\rho_{l+d}.
~~~

Here $T_w$ includes adding the actual word counts to the exponents
and reducing the new intercepts to $l$ bits. Each division costs one
bit. The identity follows from fresh input and stationarity. In the
general case keep both unreduced slope residues as well. In particular
the output law after one step must agree modulo 4 with the projection
of the incoming mod-8 law. BA-362 uses intercept pairs $(0,1),(7,0)$
modulo 8. From the former, digit zero gives $(0,3)$ modulo 4, absent
from both projections. Thus any positive weight there is impossible.
Even the two-step test fails from $(0,1)$ on `00`, which yields
$(0,8)$, both even, outside the projected support modulo 2.
Support only on $(7,0)$ is ruled out by the single-intercept marginal
proved below. This excludes a lift of the prescribed residue laws.
Their stationary exponent equations remain valid as a method obstruction.

### 2.1. A single partner has Haar state

For fixed bias let $\lambda$ denote the product law of the remaining
digits. It is independent of the incoming state, in the sense that
the conditional law of the future digits is $\lambda$. We give the
information argument explicitly since a marked version will be needed.

Use either one partner or both, denoting their number by $s$.
Let $W$ be their output tuple, $P_i=(B_i,W_i)$, and $V_r$ their
slope tuple at precision $r$. Superscripts on rows denote prefixes.
For a stationary finite alphabet sequence $P$ that includes these
outputs, even with extra letters, one has

~~~math
I(V_r;P^r)\le H(P^r)-r h(P)=o(r)
~~~

where $h(P)$ is its entropy rate. Indeed for fixed $t$ the conditional
entropies $H(P_i\mid P^i,V_t)$ decrease in $i$. Replace $V_t$ by
the current slope residues using the observed counts, drop the oldest
letter and shift. Their averages tend to $h(P)$ since conditioning
costs at most $H(V_t)$. Each is therefore at least $h(P)$, also
when choosing $t=r$ for the first $r$ letters.

Flip $B_0$ and recompute the outputs from the unchanged state, using a
star for the result. Given $P^r$, the new $W^{*r}$ recovers $V_r$
because in each inverted itinerary the initial argument changes by $\pm M_j$
modulo $2^r$. The flipped law dominates the original by the factor
$\gamma=\alpha/(1-\alpha)$, with $\alpha=\min(p,1-p)$.
If $H(V_r)\ge sr-o(r)$, then

~~~math
sr-o(r)\le H(W^{*r}\mid P^r)\le H(W^{*r}\mid B^{*r}).
~~~

~~~math
H(W^{*r}\mid B^{*r})\le 1+\gamma H(W^r\mid B^r)+(1-\gamma)sr .
~~~

The last bound uses the mixture given by domination, at cost at most
one bit. Subadditivity of $H(W^r\mid B^r)$ forces equality to $sr$
at **every** length. For any fixed $t$ the same is true conditioning
also on $V_t$. Indeed the loss is at most $H(V_t)$ and subadditivity
still holds by converting the initial residues into current ones on
the second block. More explicitly, in the entropy chain rule for two
blocks, the second term conditions on the first outputs and the
initial slopes, which determine the slopes at the split. Retain
the latter and the second input block, then use stationarity.
Thus the entire future $W$ is fair product
independent of $(B,V_t)$.

For $s=1$ write $U=M_j\bmod 2^r$. Stationarity makes $\Pr(U=u,e_j=1)$ constant around
the slope cycle modulo $2^r$ by cancellation of the no-move branch.
It is at most $1/o_j$ and at least $\alpha\Pr(U=u)$, giving the required
$H(V_r)\ge \log_2(\alpha o_j)=r-O(1)$. For any $s$ once the entropy
hypothesis holds, updating the slopes for $n$ steps adds independent
$\mathrm{Bin}(n,1/2)$ counts given the initial slope tuple and *B*.
These mix to uniform on the product of the fixed finite cycles
(each nontrivial character of one step has modulus below one).
Stationarity gives product Haar slope law, also independent of *B*
by testing the shifted digit tail. Inverting the fair output prefixes
and subtracting $M_j[B^r]$ gives additive Haar intercepts conditional
on the slopes and *B*. This proves the single-state assertion without
assuming anything about the joining.

### 2.2. The carry correction

Write $\lambda^w$ for the conditional law of the remaining stream
after observing $w$. For i.i.d. digits it is simply $\lambda$.
For a single partner set

~~~math
g_{j,t}(S_j,\lambda)=
\mathbb E_\lambda[E^{(j)}_t-1/2\mid S_j].
~~~

~~~math
F_j=\sum_{t\ge0}g_{j,t},\qquad \chi=F_1-F_2 .
~~~

Here the expectation runs over a fresh word with the specified law
from the displayed state. The series converges **absolutely in**
$L^2$ of the single Haar state, uniformly in the starting coset.
For fixed $p$, put $q=p^2+(1-p)^2$. With $d=(t+1-h_j)_+$,

~~~math
\|g_{j,t}\|_2^2 \le \frac{(1-2p)^2}{4}\,q^d .
~~~

To see this, average the last digit first. The centered parity is
then $(1-2p)$ times the centered parity at last digit zero.
Square by using two independent length-$t$ prefixes $w,w'$ on the
**same** Haar state. If their difference in integer value has
valuation $v<d$, condition on $Y=C_j+M_j[w]$ modulo $2^{t+1}$.
It is uniform independent of $M_j$. The other argument is
$Y+M_j([w']-[w])$. Its bit $t$ is fair given its lower bits and $Y$,
since the slope coset has all lifts equally weighted above precision
$h_j$ and $t-v\ge h_j$. This lift property follows from the order
doubling at each higher level. The itinerary at time $t$ flips with
that bit by oddness of all branch multipliers. Hence the cross term
is zero. The exceptional prefixes agree for $d$ letters with probability
$q^d$. This is a second use of the actual multi-step carries.

At $p=1/4$ the bound for 3 and 5 is
$(5/8)^{(t-2)_+}/16$. At $p=1/2$ the correction vanishes.
For each fixed digit the update preserves single-partner Haar state.
Indeed the parity of $C_j+M_jb$ is fair independent of $M_j$,
and after conditioning on it the remaining quotient is Haar even
after applying the odd affine branch. The new slope is still Haar
on its coset. Thus the series can be shifted through the one-step
expectation. With $\xi=(S,\lambda)$ and
$\xi'=(T_b S,\lambda^b)$, conditioning on the first digit gives

~~~math
\chi(\xi)=\mathbb E_\lambda[e_1-e_2+\chi(\xi')\mid \xi].
~~~

This identity also holds for any conditional word law satisfying
the uniform bounds of §§4–5 below. The series defines a measurable
version by absolute convergence almost everywhere, assigning zero
on the null set of divergence. Under stationarity its consecutive
identities telescope. Indeed given the initial $\xi$ and the
revealed prefix $w$, the next digit has exactly law $\lambda^w$
on its first coordinate. For a block of $n$ digits put

~~~math
A=J_{n,1},\qquad J=J_{n,1}-J_{n,2},\qquad
D_n=J+\chi(\xi_n)-\chi(\xi).
~~~

Then $\mathbb E[D_n\mid\xi]=0$, while $0\le A\le n$.
The real transverse coordinate $Y=Z+\chi(\xi)$ on the circle of
circumference $M$ advances by $D_n$. No correction to $X$ is needed.

## 3. A block estimate on the torus

The next argument needs only stationarity, the centered correction,
the lower bound $\alpha^n$ for every conditional $n$-word, and
single-partner Haar state conditional on $\lambda$ with
$\|F_j(\cdot,\lambda)\|_2\le K$ for every allowed $\lambda$.
Here $\lambda$ is the actual conditional future law given $\xi$,
and $\xi_n=(T_w S,\lambda^w)$ on word $w$.
The constant $K$ is independent of $r$ and $n$.

### 3.1. A positive second moment on most starting states

Use a fair word as a **comparison** from each $\xi$, still updating
the forecast as $\lambda^w$. Write $\mathbb E_0,\Pr_0$ for that
comparison. Under it the one-step differences are martingale
increments of squared size $1_{\{e_1\ne e_2\}}$. The escape in §1 gives
for $n\ge 2k$ and $c=2^{-k}/k$,

~~~math
\mathbb E_0[J^2\mid\xi]\ge 2^{1-k}\lfloor n/k\rfloor\ge cn .
~~~

This uses conditional expectation of successive squares.
No independence between successive block characters is needed.

For each fixed comparison word and each initial $\lambda$, its final
forecast is fixed and each individual final state is still Haar.
Hence, integrating over the stationary starting law,

~~~math
\mathbb E\big[\chi(\xi)^2+\mathbb E_0[\chi(\xi_n)^2\mid\xi]\big]
\le 8K^2 .
~~~

Call a start good if the expression **inside** the outer expectation
is at most $cn/8$. Its complement has mass at most $64K^2/(cn)$.
At a good start $\mathbb E_0[(D_n-J)^2\mid\xi]\le cn/4$ and
$|\chi|\le n$. Replacing $D_n$ by zero where $|D_n|>2n$ cannot
increase its distance from $J$, since $|J|\le n$. The triangle
inequality in $L^2$, and then the wordwise comparison factor
$b_n=(2\alpha)^n$, give

~~~math
\mathbb E[D_n^2\,1_{\{|D_n|\le 2n\}}\mid\xi]\ge b_n cn/4 .
~~~

Also $\Pr_0(|D_n|>2n\mid\xi)\le c/(4n)$ and
$\Pr_0(A>0\mid\xi)=1-2^{-n}$. Consequently

~~~math
\Pr(A>0,\ |D_n|\le 2n\mid\xi)\ge b_n/4 .
~~~

In particular this proves nondegeneracy where it is needed even
though the corrected jumps need not be bounded or nonzero everywhere.

### 3.2. Exact energy identity

Work on the **real** torus of side $M$ with Lebesgue area $M^2$.
Use $(x,y)=(X,Y)$ and write $D=D_n$. Introduce two nonnegative
measures by integrating along each jump, first vertically and then
horizontally. For any continuous test $\psi$ set

~~~math
F[\psi]=\mathbb E\int_0^A\psi(x+t,y+D)\,dt.
~~~

~~~math
G[\psi]=\mathbb E\left[D^2\int_0^1(1-u)\psi(x,y+uD)\,du\right].
~~~

Integrate on the real lifts with periodic tests, including all wraps.
Their masses are $\mathbb E A\le n$ and
$\mathbb E D^2/2\le n^2+16K^2$ by stationarity.
For smooth periodic $\phi$, subtract its values at the two endpoints.
The vertical linear term has mean zero conditionally on $\xi$.
Taylor's formula with integral remainder and the horizontal fundamental
theorem of calculus give exactly

~~~math
0=F[\phi_x]+G[\phi_{yy}],\qquad \partial_x F=\partial_{yy}G .
~~~

Convolve both measures with the same smooth nonnegative probability
density on this torus, writing $f,g$ for the resulting functions.
Integrating the equation over $y$ shows that the vertical mean of
$f$ is constant $\bar f=F[1]/M^2$. There is a smooth periodic $v$
with $v_{yy}=f-\bar f$, obtained by integrating twice in $y$,
choosing the first primitive to have zero mean. Periodic integration
by parts yields

~~~math
\int(f-\bar f)g=\int v g_{yy}=\int v f_x
=\int v v_{xyy}=-\frac12\int\partial_x(v_y^2)=0 .
~~~

Thus $\int fg=F[1]G[1]/M^2$. The identity retains the exact
dependence between horizontal and vertical steps. It requires
neither a Markov assumption on the two exponent residues nor
pointwise ellipticity of a collapsed kernel.

### 3.3. Entropy at growing precision

Periodize a smooth density on the plane, supported in $[-5n,5n]^2$
and at least $a/n^2$ on $[-4n,4n]^2$ for an absolute $a>0$.
Such densities follow by scaling a single smooth cutoff.
Let $p_g(x,z)$ be the mass of good starts at the integer site $(x,z)$.
On the unit square centered at $(x,z)$ every segment used above
from a good start at that site with $|D|\le2n$ lies within the
lower-bound range of the convolution kernel relative to every
point of the square. Indeed the vertical distance is at most
$n+2n+1/2$ and the horizontal distance at most $n+1/2$.
The two estimates of §3.1 therefore give there

~~~math
f\ge \frac{a b_n}{4n^2}p_g(x,z),\qquad
g\ge \frac{a b_n c}{8n}p_g(x,z).
~~~

The unit squares tile the torus up to null boundaries. Integrating
the product and applying §3.2,

~~~math
\sum_{x,z}p_g(x,z)^2
\le \frac{32 n^4(n^2+16K^2)}{a^2 c\, b_n^2 M^2}.
~~~

For $n=\lceil\sqrt r\rceil$ and all sufficiently large $r$, the good
mass $m$ is at least $1-O(1/n)$. By conditioning on goodness and
bounding Shannon entropy below by collision entropy,

~~~math
H(U_r)\ge H(X,Z)\ge m\log_2\frac{m^2}{\sum p_g^2}
\ge 2r-O_{\alpha,a_j,c_j}(\sqrt r+\log r).
~~~

Here $2\log_2 M=2r-2(h-1)$ and $-\log_2 b_n=n\log_2(1/(2\alpha))$.
The estimate applies to each *fixed* stationary cut law, using no
interchange between the word length limit and $r$. Section 2.1
with $s=2$ now gives the full product law and exact slope entropy
$\log_2(o_1o_2)$ on fixed cosets. This proves Theorem F for
fixed bias, including $1/4$.

## 4. Near fairness and independent nonidentical digits

**A neighborhood.** For $|p-1/2|\le\delta<1/2$ take
$\alpha=1/2-\delta$, $q\le1/2+2\delta^2$ and
$b_n\ge(1-2\delta)^n$. Section 2.2 gives
$K\le\delta(h+1/(1-\sqrt{1/2+2\delta^2}))$.
The estimates are uniform throughout this neighborhood. The
uncorrected drift still fails for every $p\ne1/2$.

**Varying independent probabilities.** Retain the whole remaining
sequence of probabilities in $[\alpha,1-\alpha]^{\mathbb N}$ at
each cut, padding past the end by fair probabilities. Shift it with
the state. Compactness and tests on finite cylinders give a stationary
limit with this product forecast conditional on the profile and state.
The profile may be correlated with the state at a random cut.
Adjoin finite quantizations of the current probability as extra
letters to $P$ in §2.1. A first-bit flip keeps the entire profile
unchanged, so the same proof conditions the output entropies also
on these extra letters. Refining the quantizations shows independence
of the fair outputs from the entire profile, *B* and fixed-precision
initial slopes whenever the corresponding entropy premise holds.
The mixing step still works since the future profile is a function
of the initial profile. In particular $s=1$ supplies the Haar state
conditional on the profile.

In §2.2 the collision probability becomes
$\prod_{i<d}(p_i^2+(1-p_i)^2)$ and the numerator factor becomes
$(1-2p_t)^2$. Thus take $q=\alpha^2+(1-\alpha)^2<1$ as a uniform
bound per factor. The first-digit recursion uses the shifted
profile. Section 3 applies unchanged, yielding the joint premise
and then the whole result for this class. This is the class needed
for the sparse editors.

## 5. Two-sided conditional-bit laws

The new issue is that the future law can depend on the past. Recording
just one current bias does not give a transition rule for the next
bias. We retain a probability measure as part of the state and prove
that a single flip changes only a sublinear amount of its recorded
finite information.

### 5.1. A stationary state with forecasts

Extend each finite digit law by independent fair digits. At position
$i$ take $\lambda_i$ to be the conditional distribution of the whole
remaining digit stream given the past digits and initial state.
It belongs to the compact space of probability laws on binary
streams satisfying the cylinder inequalities

~~~math
\lambda([w^{\oplus j}])\ge\gamma\,\lambda([w]),
\qquad j<|w|,\qquad \gamma=\alpha/(1-\alpha),
~~~

where brackets here denote cylinders and $w^{\oplus j}$ flips
letter $j$. These follow by conditioning on the past and integrating
out unused digits. All prefixes have probability at least
$\alpha^{|w|}$, and conditioning off any prefix preserves the
inequalities. Cylinder probabilities are continuous. Hence updating
$\lambda$ to $\lambda^b$, with
$\lambda^b([w])=\lambda([bw])/\lambda([b])$, is continuous.

Take a further weakly convergent subsequence of the joint cut laws
including this mark. For any fixed prefix $w$ and continuous function
$u$ of $\xi=(S,\lambda)$, the exact conditional identity

~~~math
\mathbb E[u(\xi)1_{\{B^{|w|}=w\}}]
=\mathbb E[u(\xi)\lambda([w])]
~~~

passes to the limit. This follows already before the limit by
conditioning at each cut. Thus given $\xi$ the future law is exactly
$\lambda$, with transition $\xi\mapsto(T_b S,\lambda^b)$.
The lifted law is stationary by telescoping. None of this requires
that a limiting forecast be reconstructed from a limiting digit past.

### 5.2. Cost of recomputing the forecasts

Fix the initial $\xi$, flip $B_0$ and keep all later digits.
Update both states and forecasts from the same initial $\xi$.
The resulting path law dominates the original by $\gamma$ on every
finite observation, since it is a deterministic function of $\xi$
and the modified word. For $i\ge1$ put

~~~math
R_i=\frac{\lambda([(B^i)^{\oplus 0}])}{\lambda([B^i])}.
~~~

Under the original law these ratios lie in $[\gamma,\gamma^{-1}]$
and are a martingale for the revealed prefixes, by summing the two
extensions of each prefix. For each fixed $l\ge1$ let $L_i$ and
$L_i^*$ be the vectors of $l$-word probabilities of the original
and recomputed forecasts at time $i$. Along the extension $w$,
$R_{i+l}/R_i=L_i^*(w)/L_i(w)$. Therefore conditional Cauchy–Schwarz
and telescoping the second moments give

~~~math
\sum_{i=1}^n\mathbb E\|L_i^*-L_i\|_1^2
\le \gamma^{-2}\sum_{i=1}^n\mathbb E(R_{i+l}-R_i)^2
\le l\gamma^{-4}.
~~~

Indeed each summand before the factor is
$\mathbb E R_{i+l}^2-\mathbb E R_i^2$. The bound survives averaging
over $\xi$. At time zero the forecasts coincide.

Partition the vector space into finitely many rectangular cells
using thresholds avoiding atoms of the stationary coordinate laws.
Record the cell as $Q_i$, recomputed as $Q_i^*$. A changed cell
requires the original vector to be within $\eta$ of a threshold or
a change of norm at least $\eta$. Average over the first $r$ times.
The latter proportion in expectation is at most
$l\gamma^{-4}/(r\eta^2)$ and the former is bounded by the stationary
boundary-neighborhood probability. Let $r\to\infty$ and then
$\eta\to0^+$. The expected mismatch fraction $\epsilon_r$
tends to zero. Encoding the mismatch indicators and the changed
letters, for alphabet size $d_Q$,

~~~math
H(Q^{*r}\mid Q^r)
 \le r h_2(\epsilon_r)+r\epsilon_r\log_2 d_Q=o(r)
~~~

by concavity of binary entropy $h_2$.

### 5.3. Recovering the Haar marginals and closing the proof

Use $P_i=(B_i,Q_i,W_i)$ in §2.1. For $s=1$ the slope entropy
hypothesis still follows from the single-cycle move bound.
For either $s$ assuming its entropy hypothesis, recovery now gives

~~~math
H(W^{*r}\mid B^{*r},Q^{*r})
\ge H(W^{*r}\mid P^r,Q^{*r}).
~~~

The latter is at least

~~~math
H(V_r\mid P^r)-H(Q^{*r}\mid Q^r)\ge sr-o(r).
~~~

Domination for the **recomputed** marked law, the mixture bound and
both subadditivity arguments in §2.1 imply
$H(W^r\mid B^r,Q^r,V_t)=sr$ for every $r,t$.
Use arbitrarily fine partitions with atom-free boundaries and
arbitrarily large $l$. They generate the forecast sigma field
(shorter probabilities are sums of longer ones). Taking longer
prefixes and then marginalizing proves that $W$ is fair product
independent of $(B,\lambda,V_t)$. The forecast at time $n$ is a
function of $(\lambda,B^n)$, so mixing the counts as in §2.1 gives
product Haar slopes independent of $(B,\lambda)$ and the same
conditional Haar intercept conclusion. Applying this first to each
partner separately is essential.

Finally, bound $g_{j,t}$ by taking two independent length-$(t+1)$
words **conditional on the same forecast**. The lift cancellation
in §2.2 applies to these complete words without averaging the last
digit first. The exceptional agreement probability for $d$ initial
letters is at most $q^d$, $q=\alpha^2+(1-\alpha)^2$, by conditioning
on each common prefix. Thus $\|g_{j,t}\|_2^2\le q^d/4$ for Haar state,
uniformly in the forecast. We may take
$K=(h+1/(1-\sqrt q))/2$. The recursion of §2.2 is valid because
conditioning the word on its first digit gives exactly $\lambda^b$.
The fixed-word Haar comparison of §3.1 uses $\lambda^w$ even for
a fair comparison word. It does not assume that the actual digits
are independent of $\lambda$. Section 3 now proves the premise for
$s=2$, and this section gives the exact product conclusion. Every
original cut limit admits this lift, proving Theorem F. For random
initial states one may condition on the finitely many starting
cosets and use the same proof there, including the initial state
in the finite forecasts. The entropy lower bound follows by concavity.

## 6. Word laws and editing

Write $f_N$ for the fraction of the $N-\ell+1$ complete overlapping
windows matching the specified width-$\ell$ words. For every fixed
$\ell\ge1$, $\varepsilon>0$ and fixed $\alpha>0$ as above, there
are $b>0,N_0$ depending only on these data and the maps such that
for every $N\ge N_0$, every allowed incoming state and digit law,
outside an event of probability at most $e^{-bN}$, simultaneously
for all words $u,v,w$ of this width,

~~~math
\left|f_N(E^{(1)},E^{(2)};v,w)-4^{-\ell}\right|\le\varepsilon,
~~~

~~~math
\left|f_N(B,E^{(1)},E^{(2)};u,v,w)
      -4^{-\ell} f_N(B;u)\right|\le\varepsilon .
~~~

Indeed the cut result forces uniform convergence of expectations by
subsequence compactness, with at most $(\ell-1)/N$ lost at the end.
Conditioning a subblock on its past preserves the two-sided lower
bound by averaging. Hence GF-659 Lemma 2.6 applies with digit
direction alone. In its proof choose a fixed block length giving
conditional means within $\varepsilon/4$, make the omitted seams
and tail cost at most $\varepsilon/4$, and apply bounded-difference
martingale concentration to the centered block averages. The finite
rational LP search there terminates for the **digit direction** for
rational data. For infinite inputs with these prefix bounds, summable
tails give both convergences almost surely for all fixed widths and
also all fixed lags by marginalizing larger windows.

For i.i.d. bias $p$ the triple limit is
$4^{-\ell}p^{|u|_1}(1-p)^{\ell-|u|_1}$. The partners are base-4
normal. The triple is base-8 normal exactly when *B* is binary
normal. Without source frequencies the displayed relative law
still applies. No uniformity down to $\alpha=0$ is claimed.
For example the all-zero word from the origin produces only zeros.

For integer parameters Theorem F supplies the precise premise of
[GF-659 Editing, Theorem 1.1(2)](../../phase92/Partners/Editing.md).
At each fixed level $j\ge2$ the independent bit perturbations have
$p_i\in\{1/(2j),1-1/(2j)\}$. Take $\alpha=1/(2j)$ **before**
the block length tends to infinity. Thus both the ordinary and
forced-header editors have $o(N)$ edits uniformly for every source
and protected prefix of fixed length. The latter has $o(N)$ header
overhead and recovery by $N+o(N)$ from either single record with
the decoder parameters specified there. The joint word laws hold
for the continuing records with either the edited digits or the
original source as the reference row, since changing one site affects
at most $\ell$ reference windows. The Borel–Cantelli assertion about
random inputs and this deterministic selection theorem are separate.

## 7. Controls and first unsupported implications

* **Rebound.** For $i^{J_{n,1}+J_{n,2}}$ with $i^2=-1$ at the origin,
  fair expectations at $n=3,6,9$ are $(1-i)/4,0,(1+3i)/128$.
  Conditioning the next multiplier gives a past-dependent factor.
  Multiplying scalar contraction bounds would erase the rebound.
* **Gibbs tilt.** At $n=768$ choose a signed real or imaginary part
  $G$ of this character with fair mean nonnegative and second moment
  at least $1/2$. Reweight fair words of length 769 by $2+G$.
  Weights in $[1,3]$ give the two-sided $1/4$ bound and tilted
  expectation of $G$ at least $1/6>(127/128)^{256}$.
  This is a realizable endpoint obstruction. The theorem concerns
  uniform cuts and frequencies. The script checks the integer
  inequality and enumerates shorter tilts including forecast changes.
* **Identical partners and cosets.** Identical states and maps keep
  identical records and give $J=0$, violating §3.1. For equal $a=3$
  and $c_1=1,c_2=-1$, initial slopes $1,1$ are in the disjoint
  normalized case since $-1\notin\{1,3\}\bmod8$. The four-step
  escape holds on this cylinder. Slopes $1,-1$ with opposite
  intercepts instead give identical outputs. With $c_1=c_2=1$,
  slopes $1,1$ and intercepts $0,1$, word `001` in time order
  coalesces the states, with probability $(1-p)^2p$ under fixed bias.
  The same-coset non-power example with slopes $1,11$ and zero
  intercepts remains **Open** for the fixed start.
* **State choice.** Uniformity includes $(0,1,0,1)$ and arbitrary
  predetermined incoming states. Selecting $C_j=-M_j[B^N]$ after
  seeing the word forces zero records and violates the conditional
  input requirement. A stationary product state is an exact solution.
  Given the limiting digit law and fixed slope cosets, the proof
  determines the cut law uniquely.
* **Direction and first gap.** For a biased sampled parity row,
  prefix bijection alone supplies no two-sided bound for the induced
  digit row. In fact i.i.d. biased sampled parity from a fixed state
  would contradict even the fair-output marginal if that digit bound
  held uniformly. The corresponding two-other-row theorem for
  nonfair parity drivers remains **Open** here. A past-only digit
  bound fails by the same inverse-parity example. No endpoint mixing
  rate, vanishing-bias-floor theorem, result for a specified integer
  Collatz orbit, or Collatz conjecture conclusion follows.

## 8. Exact finite replay

From this directory, with Python 3.10 or later, run

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Both runs should exit zero, with empty standard error and standard
output byte-identical to [expected.txt](expected.txt). The checker
uses only the standard library, integers and exact fractions.
It writes LF bytes directly and keeps every check active under
optimization. It does not read the expected transcript.

* Enumerate the 1,024 joint mod-8 states, comparing lifted transitions
  with direct iteration. Check both signs, the fair mean, biased
  drifts and the one- and two-step carry witnesses. At $r=4,5$
  transport uniform exponent and independent uniform intercept laws
  through every three- or two-letter word respectively, from four
  intercept bits to one or two. Check the full projected tables and
  their mixtures at $p=1/4,1/2$. Uniformity gives exact Shannon and
  collision entropies of 4 and 6 bits. This tests a stationary
  solution of the projection equations. A fixed intercept precision
  alone does not define an autonomous Markov chain.
* Compute six single-partner drift terms, their squared norms and
  the recursion between consecutive truncations. Also check the
  last drift at length five for a varying product law and a dependent
  law. Check the forecast ratio and second-moment telescoping on
  finite Gibbs tilts, the fair rebound, post-selection, identical
  and coalescing partners and all 4,096 reflected mod-16 states.
* Solve the separate BA-362 collapsed equations on the $4$ by $4$
  exponent torus at both biases. Check positive weight on an
  incompatible carry. For its centered fair kernel check §3.2
  with unit-box smoothing. This follows also by smooth approximation
  in $L^2$ since the measures are finite. Two unit intervals translated
  by $t$ overlap by $(1-|t|)_+$. Thus each unit horizontal segment
  gives half weight at each endpoint, and the vertical segment with
  remaining length $h$ gives weights $h/2-1/6,h/2-1/3$ by integrating
  $(h-t)(1-t)$ and $(h-t)t$ on $[0,1]$. Pairing these tables computes
  the smoothed product integral exactly.
* Solve the killed Green, hit and stopped-coordinate equations on
  144 interior sites for $M=L=8$. Use the fixed fair origin jump
  kernel and the kernels averaged over independent Haar intercepts
  at both biases. The latter are centered even at $1/4$.
  Reject the raw biased origin drift, a corrupted projection,
  a changed flux and invalid tilt weights. Digests record full
  rational tables in deterministic order.

These computations test finite identities only. The infinite
correction, good-set estimate, entropy limit and editing conclusion
rest on the paper arguments.
