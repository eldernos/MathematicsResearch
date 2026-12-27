# Finite scales for the Collatz flip argument

**Paper proof.** Here is an explicit replacement for the compactness step
in [GF-651, §§2.3–2.4](../../phase91/Collatz/Core/README.md). Use its
cut recurrence, bijection, order of 3 and first-bit flip identity.
All entropy is in bits. We give upper bounds on sufficient lengths.
There is no claim that these bounds are close to minimal.

Fix an integer $j\ge2$, $\alpha=1/(2j)$ and either sampled row $R$
(ordinary or parity), writing $W$ for the other. Each bit of $R$ has
both conditional probabilities at least $\alpha$ given the initial
state and **all** other sampled bits. Condition first on the state.
This hypothesis survives freezing a sampled past and marginalizing
any unused future by conditional expectation. In particular the next
parity has both probabilities at least $\alpha$ given sampled past,
since the cut bijection permutes the two next letters.

## A length with small signed expectations

Use the following integers, with deliberately generous margins.

~~~math
 D=4096j^4,\quad \delta=1/D,\quad r_0=32jD,\quad
 r_i=r_0 D^i,\quad H=r_{2D},\quad b=4D\,2^H .
~~~

For any length $n\ge b$ and any width $a\le j$, the expected values of
all the signed averages below are at most $1/(4j)$ in absolute value.
The averages use all $n-a+1$ starts.

~~~math
 {\bf1}_{W=v}-2^{-a},\qquad
 {\bf1}_{R=u}({\bf1}_{W=v}-2^{-a}).
~~~

Take an independent uniform cut among $0,\ldots,n-H-1$. At that cut
write $P^r$ for the next $r$ pairs, $U_r$ for the slope modulo $2^r$,
and $h_r=H_{\rm Sh}(P^r)/r$. We write $H_{\rm Sh}$ for Shannon entropy
to distinguish it from the length $H$. Translating the cut by up to
$H$ changes the law of any available local variables by total variation
at most $H/(n-H)\le\delta$. In comparisons of conditional entropies
with response alphabet of size $2^k$ the resulting error is at most
$1+\delta k$. Indeed split the two laws into their common part and
residuals of mass at most $\delta$, and condition on the mixture bit,
which costs at most one bit.

For any residue $t$, along each path the number of cuts with
$U_r=t$ **and** next parity one is at most $1+(n-H)/2^{r-2}$
for $3\le r\le H$. At those one-steps the exponent traverses consecutive
integers without repetition and the order is $2^{r-2}$. The exponential
factor in $b$ guarantees $n-H\ge2^r$. Hence
$\alpha\Pr(U_r=t)\le\Pr(U_r=t,E_0=1)\le5\cdot2^{-r}$
with the index relative to the cut. This gives the entropy bound by
maximum atom, $H_{\rm Sh}(U_r)\ge r-\log_2(5/\alpha)$, even for a
nonstationary law.

For $r=r_i$ with $i<2D$, reveal $U_r$ once, then the $D$ consecutive
blocks of $r$ pairs. The previous pairs and the revealed slope determine
the next slope to the same precision. The chain rule and the translation
estimate give

~~~math
 Dr h_{Dr}\le r+D\big(H_{\rm Sh}(P^r\mid U_r)+1+2\delta r\big).
~~~

Since $0\le h_r\le2$, some adjacent drop $h_r-h_{Dr}$ is at most
$\delta$ by telescoping. At that scale
$I(P^r;U_r)\le5\delta r$ and
$H_{\rm Sh}(U_r\mid P^r)\ge(1-6\delta)r$,
using $1+\log_2(10j)\le32j$.

Flip the first sampled bit at the cut, leaving the following sampled
bits unchanged, and recompute the partner with the same incoming state.
Write primes for the new words. As in GF-651 Lemma 2.5, $P^r,W'$
determine $U_r$ by subtracting the two inverse parity residues and
dividing by the odd difference of the ordinary words. That difference
is odd in either direction because the two first bits both change.
Thus $H_{\rm Sh}(W'\mid R')\ge H_{\rm Sh}(U_r\mid P^r)$.
The flipped law dominates $\alpha$ times the original pair law,
by the probability ratio given the past and remaining sampled letters.
Splitting off this component with one mixture bit yields

~~~math
 r-H_{\rm Sh}(W^r\mid R^r)\le (1+6\delta r)/\alpha\le14j\delta r .
~~~

Partition $r$ into $q=\lfloor r/a\rfloor$ whole width-$a$ blocks
and a remainder of at most $a-1$ bits. The sum of the $q$ conditional
entropy deficits is at most the last displayed deficit by the chain
rule and dropping conditioning outside each block. One translated
block therefore has deficit at most $28j a\delta$ since $q\ge r/(2a)$.
This deficit is exactly relative entropy in bits against its own left
marginal times uniform. Pinsker's inequality bounds both signed errors
there by $\sqrt{28j^2\delta}$ (each observable has range length one).
The translated uniform interval of starts is contained in the full
interval and misses at most $H$ starts. Adding $\delta$ gives less
than $1/(4j)$. The chosen scale or shift may depend on the law.
The conclusion uses the full average and is uniform.

## From expectations to fixed menus

On a word of length $d\ge8jb$, split off consecutive whole blocks of
length $b$. At the beginning of each block, condition on the sampled
past and use the preceding bound at the actual cut. The crossing and
remainder weight is at most $b/d+(j-1)/b\le1/(4j)$. Each internal
average has conditional range length at most one. The conditional
Hoeffding estimate in GF-651 (at least $d/(2b)$ blocks, deviation
$1/(2j)$) thus gives for all widths and all signed tests together

~~~math
 2\sum_{a=1}^j(2^a+4^a)\exp(-d/(4bj^2)).
~~~

For ordinary data $x$ draw a mask by independent flips of probability
$\alpha$. Excess weight above $\lfloor d/j\rfloor$ costs at most
$\exp(-d/(2j^2))$ by Hoeffding. Consequently set

~~~math
 M_0(j)=64bj^3,\quad C_j=8bj^2,\quad K_j=4C_j .
~~~

For $d\ge M_0(j)$ total failure is at most $\exp(-d/C_j)$ since
$1+2\sum_{a\le j}(2^a+4^a)\le e^{8j}$. For $K_j$ independent masks
the union bound over $2^{3d-1}$ word and state triples is at most
$2^{3d}e^{-4d}<1$. Thus a single ordered menu works for every triple.
Duplicated masks are harmless. This also bounds the first length
certifiable at level $j$ with that menu allowance, and gives an
all-larger-length existence theorem with **fresh menus**.

Testing a proposed finite menu takes only exact counts. The rational LP
search in GF-651 supplies an alternative computable modulus. Here the
formula for $b$ eliminates even that search. Already for $j=2$,
$D=65536$ and $H$ exceeds $2^{2000000}$, whereas length four admits
a direct level-two certificate. These are sufficient estimates and
give no practical prediction of onset.
