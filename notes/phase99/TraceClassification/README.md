# Short quadratic autocorrelations and a four-term obstruction

**Paper proof.** Let $K$ be a real quadratic field, use a bar for its nontrivial conjugation, and write $\nu(e)=e\bar e$. For a nonzero Laurent polynomial $g$ over $K$, put $A(Y)=g(Y)\bar g(Y^{-1})$ and write $[Y^0]$ for the constant coefficient. A one-term $g$ cannot make the odd moments $[Y^0]A^{2j+1}$ vanish. Two terms with distinct exponents can do so exactly when $K$ represents $-1$ as a field norm. Three nonzero terms on an arithmetic progression can do so exactly when $K$ represents $-1$ or $-2$. In the narrower three-term ansatz that also kills the two first lags, the exact condition is norm $-2$. The distinction comes from the cubic moment with a surviving first lag.

The [exact verifier](verify.py) and [expected output](expected.txt) give finite certificates for the displayed controls. The proofs below give the infinite statements. This is an informed audit of the frozen first passes. Cross-model review is not independent human peer review.

## 1. One, two and three coefficients

Multiplying $g$ by $e\in K^\times$ multiplies $A$ by $\nu(e)$ and its $k$-th moment by $\nu(e)^k$, so a common integer denominator can be cleared. Translating all exponents by an integer leaves $A$ unchanged. Replacing $Y$ by $Y^r$ for a nonzero integer $r$ dilates or reverses the lags and preserves every constant term. The normalization to exponents $0,1,2$ refers to equally spaced support, including negative dilations.

**One term.** If $g=aY^r$ with $a\ne0$, then $A=\nu(a)\ne0$ and no power has zero constant term. In the two-scale trace lift of §3 only the odd trace times vanish, a formal ceiling of $1/2$.

**Two terms.** For $g=aY^{r_1}+bY^{r_2}$ with $ab\ne0$ and $\Delta=r_1-r_2\ne0$, the expansion is

~~~math
A(Y)=\nu(a)+\nu(b)+a\bar bY^\Delta+\bar a bY^{-\Delta}.
~~~

In particular, $[Y^0]A=0$ if and only if $\nu(a)+\nu(b)=0$, equivalently $\nu(a/b)=-1$. With that equation the only steps are $\Delta$ and $-\Delta$. Any zero sum uses an even number of steps, so every odd moment vanishes. A norm-$-1$ element as $a$ and $b=1$ give the converse at field level. The opposite-norm condition is the same as in [C0](../../../reviews/phase99/C0-blind.md), though C0 lifts its two matched coefficients as two separate frequencies and gets a negative time-four central term. For a rational element of norm $-1$ with no norm-$-1$ unit, C0 uses $(5+\sqrt{34})/3$. The dispatch control $(3+\sqrt{34})/5$ has the same norm.

**Three equally spaced terms.** For $g=a+bY+cY^2$ with $abc\ne0$, the constant, first positive and second positive lags are

~~~math
A_0=\nu(a)+\nu(b)+\nu(c),\qquad
\gamma=b\bar a+c\bar b,\qquad \beta=c\bar a.
~~~

The negative lags are $\bar\gamma=a\bar b+b\bar c$ and $\bar\beta=a\bar c$. In particular $\beta\ne0$. Dividing $\bar\gamma=0$ by $\nu(b)$ gives $a/b=-\overline{c/b}$. Thus the outer norms are **equal**, and the condition $A_0=0$ is $2\nu(a)+\nu(b)=0$, or $\nu(b/a)=-2$. Conversely, given $\nu(t)=-2$, set $h=-t/\bar t$ and $g=a(1+tY+hY^2)$. Here $\nu(h)=1$, $h\bar t=-t$, and

~~~math
A(Y)=\nu(a)(hY^2+\bar hY^{-2}).
~~~

The two remaining steps force all odd moments to vanish as in the two-term case. This is the direct Laurent identity in [dispatch C1](../../../docs/phase99-dispatch.md#c1-norm-2-and-autocorrelation). In $\mathbb Q(\sqrt3)$ it uses $t=1+\sqrt3$ and $h=2+\sqrt3$. The [C1 first pass](../../../reviews/phase99/C1-blind.md) uses a graded trace construction for its signed orbit result. The lag calculation requires only a rational field element of norm $-2$. In the direct two-scale lift the time-four central term for the normalized three-term example is $+12$.

### The cubic with a surviving first lag

Assume $A_0=0$. The only zero sums of three lags are the permutations of $(1,1,-2)$ and $(-1,-1,2)$. Hence

~~~math
[Y^0]A^3=3(\gamma^2\bar\beta+\bar\gamma^2\beta).
~~~

For $\gamma\ne0$ this vanishes exactly when $\gamma^2/\beta$ has trace zero. This cubic condition also suffices for **all** odd moments in this support. Substitute $Y=W/\gamma$ so the coefficients of $W$ and $W^{-1}$ are rational and those of $W^2$ and $W^{-2}$ have trace zero. Indeed the coefficient of $W^2$ is the inverse of $\gamma^2/\beta$ and the coefficient of $W^{-2}$ is its conjugate times $\nu(\gamma)^2$. A zero sum uses an even number of steps from $\{\pm1\}$ by parity of the exponent sum. In an odd moment the number from $\{\pm2\}$ is therefore odd. Every contributing product has trace zero. The constant term also lies in $\mathbb Q$ by conjugate reciprocity of the original polynomial, so it is zero.

To see the field condition in this branch, let $p=a/b$, $q=c/b$, $w=q/\bar p$, $n=\nu(w)$ and $T=w+\bar w$. The central equation is $\nu(p)(1+n)=-1$, so $n\ne-1$. Also $\gamma^2/\beta=\nu(b)(w+2+w^{-1})$. Its trace vanishes if and only if $T=-4n/(n+1)$. Consequently

~~~math
(w-\bar w)^2=T^2-4n=\frac{-4n(n-1)^2}{(n+1)^2}.
~~~

If $n=1$, then $w=-1$ and $\gamma=0$. Otherwise the square identity forces $n<0$ and gives $\sqrt{-n}\in K$. Now $\nu(1+\sqrt{-n})=1+n$, so $\nu(p(1+\sqrt{-n}))=-1$.

Conversely, write $K=\mathbb Q(\sqrt D)$ with squarefree $D>1$, and choose $\epsilon$ of norm $-1$. Set

~~~math
p=\frac{\epsilon}{1+\sqrt D},\qquad
w=\frac{2D-(D+1)\sqrt D}{1-D},\qquad
(a,b,c)=(p,1,w\bar p).
~~~

Then $n=-D$, $T=2(2D)/(1-D)=-4n/(1+n)$, and $\nu(p)(1+n)=-1$. As $n\ne1$, $w\ne-1$ and $\gamma\ne0$. The central and cubic equations therefore give every odd cancellation. For example, take $a=b=1$ and $c=-4+3\sqrt2$. The first lag is $-3+3\sqrt2$ and $\gamma^2\bar\beta=-9\sqrt2$. Thus vanishing of the first lags is one mechanism, and vanishing of the cubic is the exact additional test within the equally spaced support. This classification concerns the odd moments of $A$. It does not give a general density law for all powers of the lifted trace.

### Unequal gaps

After translation and ordering, write $g=a+bY^r+cY^s$ with $0<r<s$. For $s\ne2r$ the positive lags $r,s-r,s$ are pairwise distinct. Each has one nonzero product, so no nonzero lag coefficient can vanish. Equality of two positive differences among three ordered exponents forces equal adjacent gaps. When neither adjacent gap is twice the other, the only triples that contribute to the cubic with $A_0=0$ come from $r+(s-r)=s$ and its negative. These give $12\nu(abc)\ne0$. If one gap is twice the other, a doubled-step term also enters. In the ordering $s=3r$ the extra term is $3\mathrm{Tr}((b\bar a)^2\overline{c\bar b})$, where $\mathrm{Tr}(e)=e+\bar e$. Reversing the ordered support handles the other ordering. The single-product lag obstruction holds in both cases. The equally spaced classification makes no all-moment assertion for these exceptional unequal gaps.

## 2. The rational norm test and the square-root-of-seven control

For $m=1,2$, a field element of norm $-m$ is equivalent to a rational point on the projective conic $X^2-DY^2+mZ^2=0$. For nonsquare $D$ a nonzero rational point has $Z\ne0$, so division by $Z$ gives the field element. Hasse–Minkowski makes this a local criterion, equivalently $(D,-m)_v=1$ at every completion $v$ of $\mathbb Q$. See [MIT arithmetic geometry, lectures 10–11](https://math.mit.edu/classes/18.782/2023sp/LectureNotes11.pdf).

For $D=7$, reduction modulo $7$ of a primitive integral triple gives $X^2=-mZ^2$ modulo $7$. The squares are $0,1,2,4$. Both $-1=6$ and $-2=5$ in this residue field are nonsquares, so $7$ divides $X,Z$. Substitution then gives $7\mid Y$, contradicting primitivity. The argument also applies to a $7$-adic triple normalized to have a unit coordinate, proving $(7,-1)_7=(7,-2)_7=-1$. This rules out the two-coefficient and equally spaced three-coefficient odd-moment mechanisms in $\mathbb Q(\sqrt7)$, including rational coefficients. The verifier's height-16 scan illustrates the local proof at finite height.

The conic allows arbitrary denominators. An algebraic integer of norm $-1$ is a unit, which is a stronger requirement than rational norm $-1$. An integral norm-$-2$ element need not be a unit. Clearing a denominator $d$ changes $-m$ to $-md^2$. C0 supplies the distinction for $\sqrt{34}$. The fixed-field complexity bounds here hardwire the witnesses and a positive norm-one unit. They give no uniform cost as $D$ varies for finding a small conic witness or finding and writing a fundamental unit. The rational norm criterion and the Pell search are effective as variable-$D$ decision or computation procedures.

## 3. One reciprocal four-term test

**Obstruction for a family.** Suppose $g=a+bY+bY^2+aY^3$ with $ab\ne0$. Reversal gives $g(Y^{-1})=Y^{-3}g(Y)$, so

~~~math
A(Y)=Y^{-3}g(Y)\bar g(Y)=A(Y^{-1}).
~~~

Together with conjugate reciprocity this makes $A$ an ordinary symmetric rational Laurent polynomial. For every $j\ge1$, $[Y^0]A^{2j}$ is the sum of the squares of the coefficients of $A^j$, and is strictly positive because $A^j\ne0$. In particular neither $[Y^0]A^2$ nor $[Y^0]A^4$ can vanish, even when the central lag vanishes. This excludes all reciprocal contiguous four-term factors from an improvement on the formal $3/4$ ceiling through the lift below.

On the central-zero slice take $g=a(1+tY+tY^2+Y^3)$ with $\nu(t)=-1$. After factoring out $\nu(a)$ the positive lags at $1,2,3$ are $T-1,T,1$ with $T=t+\bar t$. When $T>1$ all three pairs survive and the normalized coefficients are positive. Every moment of order $s\ge2$ is nonzero, since $1+(-1)$ and $1+1+(-2)$ give zero sums of lengths two and three, hence of every such length. This gives the exact formal zero set for this subfamily, including a non-paired example with $a=1$, $t=1+\sqrt2$ and positive lags $(1,2,1)$. In particular resonance across all of these lag pairs is allowed in the test.

Use the two-variable trace polynomial $P(X,Y)=Xg(Y)+X^{-1}\bar g(Y^{-1})$. At time $i=2s$, balancing the $X$ exponent first gives

~~~math
[X^0Y^0]P^{2s}=\binom{2s}{s}[Y^0]A^s.
~~~

Odd trace powers have no $X^0$ coefficient. Every trace time divisible by four is nonzero in the reciprocal family, including time zero, so at most $\lfloor3N/4\rfloor$ formal zeros occur for $0\le i<N$. For the positive-lag example exactly the odd times and time two vanish, giving $\lfloor N/2\rfloor+1$ for $N\ge3$. These zeros do not exceed a limiting proportion of $1/2$ for the example.

The example has coordinate degrees $(1,3)$ and coefficients of height one in the basis $1,\sqrt2$. Its eight support points are the four opposite pairs $\pm(1,j)$ for $0\le j\le3$. The four directions share the same two variables. Independent modes require independent directions, and a separable sum in two variables uses at most two lines through the origin. A BA-381 paired sum in rank two has one disjoint variable pair and no independent weight variable, and a D0 disjoint paired-block sum in rank two likewise has just one paired factor. Each such rank-two support has only two opposite pairs. Here $P$ uses conjugation of quadratic coefficients, with unequal absolute values of $t$ and $\bar t$ on opposite exponents, so the rational sign involution in D0 cannot pair those coefficients. The reciprocal square argument applies to this different family.

### Substitution, cost and orbit checks

Fix the example and $x=\sqrt2$, with multiplier $q=1$ and $x$ already integral. Substitute $X=Z$, $Y=Z^N$. Any exponent of $P^i$ specializes as $j+N\ell$ with $|j|\le i<N$. A zero after specialization forces $j=\ell=0$. For a positive norm-one unit $u=3+2\sqrt2$, take $z=u^k$ and $b=P(z,z^N)$. This is an integer sum of four traces. The leading coefficient is one, and in this example all four traces are positive for $z>1$, so $b\ge2$. Take $k$ equal to the binary length of $128N\,16^N$. Since $u>2$, $z>128N\,16^N$. In the fixed embedding the sum of absolute coefficients is less than $16$. Subtraction of integral traces as in [GF-715 §E1](../../phase98/MixedTraces/README.md#e1-integer-traces-and-signed-errors) bounds the residual beyond the central term at every $1\le i<N$ by $4\cdot16^N/z<1/(32N)$. The top exponent is $1+3N$ and $k=O(N)$, giving $O(N^2)$ output bits. The linear iteration through $k(1+3N)$ unit powers uses fixed-integer operations on $O(N^2)$ bits each, at total bit cost $O(N^4)$. No search over coefficients, units or multipliers is used.

The verifier multiplies $A$ directly and also specializes and multiplies $P$ to check the lift. Its exact moments at orders $2,4,6,8,12$ are as follows.

| Polynomial | 2 | 4 | 6 | 8 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $A$ | 12 | 428 | 20,460 | 1,104,796 | 3,674,146,388 |
| $P$ | 0 | 72 | 720 | 29,960 | 18,905,040 |

For actual orbit checks the verifier takes $L=32N\cdot10^6$ and computes the cell $\lfloor\sqrt{2(Lb^i)^2}\rfloor\bmod L$. Its cell endpoints strictly enclose the fractional part. Both guard boundaries are integral grid points, so they decide membership in the circular arc $\|b^ix\|<1/(32N)$ for every index, including zero.

| Horizon | Base bits | Formal zeros | Actual circular hits |
| ---: | ---: | ---: | ---: |
| 5 | 1,221 | 3 | 3 |
| 8 | 2,734 | 5 | 5 |
| 13 | 6,409 | 7 | 7 |
| 16 | 9,471 | 9 | 9 |
| 20 | 14,272 | 11 | 11 |

These are guard-arc counts. Nonzero central terms can still give orbit hits by approximation modulo one, and other intervals can witness large discrepancy. The paper obstruction stops the formal-vanishing route on the stated family. The finite tests supply no fixed $\eta>0$ with $D_N>3/4+\eta$ on an infinite horizon set. No further stretch scan is used.

## 4. Audit of the five D0 theorems

The [frozen D0 report](../../../reviews/phase99/D0-blind.md) counts formal zeros of rational signed-involution traces. Its coefficient count refers to opposite monomial pairs in the trace, while §1 counts terms in the field-valued factor $g$. In the audit below $\rho$ is the limiting formal zero proportion when it exists.

| D0 theorem | Disposition |
| --- | --- |
| 1. One or two trace modes | The algebraic counts, Legendre dichotomy and resonance onset survive. For independent mixed-parity modes the central term is a multiple of the alternating binomial-square polynomial in the squared amplitude ratio. Its leading and constant coefficients are units, forcing any positive rational root to be one. The real every-horizon bound uses the Legendre recurrence to exclude consecutive zeros in the even subsequence. For fixed opposite-parity resonant frequencies the only maximal-modulus points are $\pm\pi/2$ after division by the gcd. Both are stationary, so D0's irrational-phase or denominator-four bound applies. |
| 2. Three trace modes | The $1+1+1$ collapse is asymptotic, with $\rho=1/2$. The mixed split has one or two modes of each parity, so the balanced maximum has phase offset $\pm\pi/8$ and no leading cancellation on the even subsequence. The exact $(3,4;5)$ example still has an isolated square zero. For the same-parity $2+1$ quartic calculation, the only extra term comes from the triple of the smaller step against the larger one when $b=3a$. For the mixed-parity coupled pair the two extrema have the same real sign, and the separate mode is forced to its aligned extremum. The ceiling conclusions survive. |
| 3. Arbitrary decoupled sums and one-plus-one separation | The fixed-template density ceilings survive. Stationary maxima of the decoupled sum give the phase $(2m+(r+s)/2)\gamma-s\pi/4$ at power $2m$. For separated nonconstant real and imaginary parts, their flattest extrema give common phase contributions from each sign, with the negative-real maxima handled by even powers and conjugation. The rational-phase bound in D0 Lemma 2 is $1/b$ **within the even subsequence**, or $1/(2b)$ among all indices. If the real part is constant, drop that coordinate and its flatness exponent. These arguments do not give a uniform onset for horizon-varying templates. |
| 4. Parseval, Sidon and multiplicative autocorrelations | The signed Parseval identities and two-coefficient multiplicative Legendre dichotomy survive. The stated Sidon corollary is false, as detailed below. The independent linear-factor ceiling survives with the corrected quadratic term below. |
| 5. Disjoint paired-block products | The $3/4$ limiting zero proportion and eighth-cumulant obstruction survive. Fourth-power phases agree across the aligned corners in the same-parity case. With mixed parity the maximizing direction lies strictly between a square diagonal and its adjacent axis. It lies in the interior of each contributing corner's supporting cone, so every coordinate displacement into its square gives strictly positive modulus loss to second order on the torus. This supplies the nondegenerate saddles for the irrational-phase argument. The claim about exclusive corner maximizers for arbitrary projection directions needs this interior condition. The cumulant is $c^8(420^d-35\cdot144^d)$, strictly negative at degrees $1,2,3$. Thus fourth and eighth moments cannot both vanish in that degree range. |

**Sidon counterexample and repair.** Take the even frequency set $\{10\}$ with coefficient $5$, and odd frequencies $\{1,3\}$ with coefficients $3,4$ in the antisymmetric pairs. The sets are Sidon in the ordinary sum-of-two sense, and the listed cross-difference and cross-sum exclusions hold. The square constant term is $2(25-9-16)=0$. The fourth constant term is $-6(5^4+3^4+4^4)-8\cdot3^3\cdot4=-6636$. The extra term is the signed resonance $1+1+1-3=0$. The printed quartic conclusion is restored if every signed zero sum of four frequencies, with repetitions allowed, is a union of opposite pairs. Under that stronger hypothesis the only terms are the independent pairings, giving the printed formula.

**Linear-factor saddle.** With D0's notation $F=(w+z)(\bar w-\bar z)$ on the torus, use $|F|^2=(|w|^2+|z|^2)^2-4(\mathrm{Re}(w\bar z))^2$. Near $w=A,z=iB$, write $w=A+i\delta_\phi+O(\|v\|^2)$ and $z=iB-\delta_\theta+O(\|u\|^2)$. The square term in the deficit is $4(-A\delta_\theta+B\delta_\phi)^2$ to second order. The frozen text omits the $\delta_\phi$ terms. The remaining quadratic form controls all $v$ directions via the nonzero constant coefficient of the factor, and the $u$ directions transverse to simultaneous rotation via the pairwise differences. On the remaining simultaneous-rotation line the corrected square is positive off zero. The Laplace argument still gives the claimed density.

For the Laplace uses, the Gaussian determinant is taken by analytic continuation from real positive-definite matrices, as in the integral. The scalar determinant square root can acquire a phase outside the right half-plane in higher dimension. No extra phase choice is made by taking a scalar principal root.

D0's non-formal discussion bounds what its particular steering estimate, quartic polynomial identity and unaliased scale encoding can certify. The growth of the sufficient Weyl search bound is a bound on that analysis, and supplies no algorithmic lower bound on the first successful multiplier. A lower bound on the bit size from using its guard and scale construction is likewise scoped to that construction. The exclusion theorems and our reciprocal family leave accidental hits and general coupled trace polynomials open.

## 5. Fixed-base comparison

The trace readout varies $b_N$ while the source $x$ stays fixed. The norm equations above identify exact features of $\mathbb Q(x)$ that make these trace coefficients possible. For a fixed integer $b_0\ge2$, the usual orbit uses $\{b_0^ix\}$ and the trace construction supplies no sufficiently dense comparison of its multipliers with $b_N^i$. Even a witness for every large $N$ would only bound the least failing base from above at each such horizon. See [GF-715 and BA-381](../../phase98/MixedTraces/README.md#fixed-base-bridge).

By contrast, [SharedFibre](../../phase88/Radices/SharedFibre.md) proves a lower bound on adjacent digit changes in **every** base for its Gaussian-rational exponential inputs and their rational-affine images. With $G(N)=(\log N)^{3/2}/\log\log N$ it also proves a lower bound of order $(\log N/\log b)G(N)$ for $N(1-D_N)$ uniformly in $2\le b\le N/G(N)$. This bounds the gap from one and includes each fixed base once $N$ is large enough. Its hypotheses, quantity bounded and quantifiers differ from the quadratic trace lower bounds on $D_N$ for a selected base. Neither result gives a fixed-base digit frequency for the quadratic examples here. Zero benchmark statuses change. All pauses listed in [dispatch §D](../../../docs/phase99-dispatch.md#d--classification-and-one-bounded-stretch) are preserved.

## Replay

From this directory, run the following commands. The first two must match [expected.txt](expected.txt) byte for byte with empty stderr. The third adds a line confirming rejection of six mutations.

~~~sh
python3 -I -B verify.py
python3 -I -B -O verify.py
python3 -I -B -O verify.py --self-test
~~~
