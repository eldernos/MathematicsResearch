# Phase 39 Wave I · Classical constants, cyclotomic spectra and cubic frontiers

Base commit `7d9607c` (authored from `62524d8`). Synchronized finite mixed-order BBP approximants are jointly uniform. Two-prime cyclotomic sums have a resonance/Haar law including the NN cells. A dense bounded-weight cyclotomic family realizes every equal finite-state dimension pair in base 2, with a sharp interval-filling coefficient bound of 13 (because for $K\ge13$ the achievable values fill $[0,K\sum a_k]\supseteq[0,1)$, yielding every $\alpha=\beta\in(0,1)$ via a non-effective, $\alpha$-dependent dense coefficient sequence outside the sparse $N^{o(1)}$ regime of L2). On the selected cap-two field, the raw discrepancy has an individual-window logarithmic lower bound from the length of the guaranteed zero run to $T^\theta$ for each $\theta<1/2$ (Paper proof using External input `GF-126` via `GF-179`).

Evidence labels distinguish **Paper proof**, **Lean-supported paper proof**, **External input**, **Finite certificate**, **Conditional**, and **Open**. There is no new Lean theorem. Finite computations establish their stated finite cases. Cross-model review is not independent human peer review.

## J1. An order-two value fibre and a change of prime band

**Paper proof.** For an integer radix $b\ge2$, period $L$ and rational slot vector $a$, put

$$
C_{s,L,b}(a)=\sum_{n\ge0}b^{-n}\sum_{j=1}^L\frac{a_j}{(Ln+j)^s}.
$$

At $(L,b)=(24,4096)$ let $A$ be the three-row lift of $(16,-16,-8,-16,-4,-4,2,0)$ at order two, placing $16^{-v}a_j$ at $8v+j$ for $v=0,1,2$. For $d\in\{1,2,3,6\}$ let $E_d$ have entry $(2d)^2 2^{-j/2}$ at slots $2d\mid j$ and zero elsewhere. Then $C_{2,24,4096}(E_d)=\operatorname{Li}_2(2^{-d})$ by putting $24n+j=2d\,k$. Define $B=36E_1-36E_2-12E_3+6E_6$. The published hexadecimal formula and dilogarithm ladder give $C_2(A)=C_2(B)=\pi^2$ on this clock. The vectors are independent since only $A$ has odd slots. The entire $\pi^2$ fibre **within their rational plane** is $(1-u)A+uB$ for $u\in\mathbb Q$. The specialized kernel contains $A-B$. Its formal row series is nonzero since, after removing the geometric weight, its row coefficient has a nonzero principal part at some $-j/24$. [BBP, formulas (2.3)–(2.5) and the hexadecimal order-two formula](https://doi.org/10.1090/S0025-5718-97-00856-9)

Use the native prefix through $24n+j\le24N$. For fixed $u\ne1$, every sufficiently large prime $12N<p\le24N$ gives pole order two. Only the site $p$ is a multiple of $p$ and every slot of $A$ prime to 24 is nonzero. Fixed numerator and denominator exceptions are finite. At $u=1$ (i.e. $B$) the whole band vanishes, and in $6N<p\le12N$ only the even multiple $2p$ can contribute to $B$. Its slot is $2j_0$ with $j_0=p\bmod12$ in $\{1,\ldots,12\}$. The three other ladders miss it because $\gcd(j_0,12)=1$, so its coefficient is $144\,2^{-j_0}$. The shifted band retains pole order two at every sufficiently large prime. Radix shifts preserve these valuations. By the prime number theorem (**External input**) the displayed bands contribute $24N+o(N)$ and $12N+o(N)$ to log denominator, respectively.

**Formal test.** On a fixed common clock, allow finitely many monomial translates $T^k$ of the row generating functions and different orders. Past the last translate, remove the shared geometric weight from each coefficient to obtain a rational function in $n$. Let $D$ sum the maximum pole orders over the distinct possible poles. The numerator after clearing the poles has degree at most $D-1$, so $D$ distinct tail tests and the initial coefficient tests decide formal equality. This includes coincident poles from different translates. The specialized equality problem across arbitrary higher-order arrays stays **Open**. The Broadhurst order-three period-24 row for $672\zeta(3)$ has signed powers of 2 at every slot prime to 24, giving an order-three pole throughout its top prime band. [Broadhurst, formulas (48)–(49)](https://arxiv.org/abs/math/9803067) · [GF-207 and BA-88](../phase38/w1-search-log-pi-sol.md#4-higher-polylogarithms-and-formal-equality)

## J2. Mixed-order joint uniformity

**Lean-supported paper proof.** Fix a radix $b$, a stride $L>0$, finitely many distinct primes $p_i\nmid b$, insertion sites $\ell_{ij}=(r_i p_i^j-a_i)/L\in\mathbb Z_{\ge0}$ for $j\ge0$ and $r_i>0$, and any finite collection of distinct pairs $(i,s)$ of ray and positive order. The tuple of $X_{i,s}=\sum_{j\ge0}p_i^{-sj}b^{-\ell_{ij}}$ is jointly uniform. The fixed-support orbit estimate used below is uniform in the reduced numerator and in lengths $H$ whenever the denominator divides a power of a fixed integer coprime to $b$, tends to infinity, and is at most $H^d$ for a fixed $d$. [Fixed-support orbit theorem](../../NormalityChecker/SmoothOrbit.lean#L207)

Clear rational multipliers in a nonzero scalar combination, write its per-site coefficient as $\sum_s A_{is}p_i^{-sj}$ with integers $A_{is}$, and discard inactive rays. At cut $n$, the last index $j_i$ on each active ray has $p_i^{j_i}\asymp_i n$. For its largest active order $s_i$, the valuation of the last term of that order is $v_{p_i}(A_{is_i})-s_i j_i$. Older terms at order $s_i$ have strictly larger valuation, and lower orders $s<s_i$ have valuation at least $-s j_i$. The last top-order term eventually has strictly lowest valuation, including when $p_i$ divides its fixed numerator. Other rays are $p_i$-integral. The denominator thus grows, is supported on the participating primes, and is $O(n^{\sum_i s_i})$.

There are $O(\log M)$ insertion sites through $2M$, and the coefficients of the terms on ray $i$ are bounded by $(\sum_s|A_{is}|)p_i^{-j}$. Uniformly for $n\ge M$ the real shifted tail is $O(M^{-1})$ by the geometric coefficient sum after $j_i$ and $b^{n-\ell_{ij}}\le1$ for omitted terms. Divide $[M,2M)$ into blocks of length $\lfloor\sqrt M\rfloor$ and charge blocks with an insertion and the terminal short block, at cost $O(\sqrt M\log M)$. A good block follows one rational prefix orbit. Use the fixed-support estimate with $d>2\sum_i s_i$ for any fixed Fourier frequency, which can remove only a bounded denominator factor. The $O(M^{-1})$ tail has $o(M)$ total Fourier error by the Lipschitz bound for the exponential. This proves an $o(M)$ sum on any prefix of the shell, charging one further short block, and summing dyadic shells gives all-prefix scalar normality by Weyl's criterion. Rational dilation preserves normality in both directions. Apply multidimensional Weyl to the integer combinations. [Rational dilation and the first-order ray theorem](../phase18/summation.md#partitioning-the-logarithm)

**Application.** On period 24 use $(\ln2,\ln3,\ln5,\theta,\pi,L_2,\pi^2,\zeta(3))$ where $\theta=\arctan(1/2)$ and $L_s=\operatorname{Li}_s(1/2)$. The first four order-one arrays are an invertible rational change from the rows of $\operatorname{Li}_1(1/2)$, $\operatorname{Li}_1(-1/2)$, and the real and imaginary parts of $\operatorname{Li}_1(i/2)$. These four span the even slots of the eight-slot clock. The $\pi$ row has odd slots. At order two $E_1$ and $A$ are independent by their odd and even support, and the order-three row is nonzero. Thus the rank is eight. Take the least unused positive denominator $r_i$ in the union of active classes and choose $p_i\equiv1\bmod24$ larger than all previous primes and all seeds through $r_i$. Dirichlet's theorem supplies the primes (**External input**). The new prime divides no old seed or old ray prime, so the ray $r_ip_i^j$ is disjoint from earlier rays. Least unused seeds exhaust the union. A ray remains in one slot and its order-$s$ weight is exactly $a_{s,j}r_i^{-s}p_i^{-s\ell}$ at level $\ell$ and slot $j$.

There is a single $m_0$ by which all active slots have appeared. For each fixed $m\ge m_0$, every nonzero linear form on the eight synchronized heads activates a nonzero ray polynomial. Their orbit is jointly uniform in bases 4096, 16 and 2, because splitting the root-radix orbit into residue classes of times gives integer multiples of the 4096 orbit. In particular the eight finite heads and 1 are rationally independent. Adding $\ln10$ on the same clock gives exactly the additional relation with $\ln2+\ln5$. Absolute convergence gives the full constants. The exact syntheses $\pi^2=12L_2+6L_1^2$ and $\zeta(3)=\frac87(L_3+L_1L_2+L_1^3/3)$ involve products. Joint uniformity gives no nonlinear transfer by itself. For instance, GF-179 yields joint uniformity for $(x,1/x)$ for a transcendental $x$ in the field, since any algebraic rational linear combination would give a polynomial relation for $x$. The product of the starting scalars is 1. Transfer to the full constants needs an orbit estimate and tail comparison that hold together as the prime set grows. [Phase 38 sketch and arrays](../phase38/w1-search-log-pi-sol.md#7-an-entropy-budget-for-sy-08-remainders) · [GF-179](../phase36/w1-cap2-reciprocal-sol.md#j-moving-windows-of-every-length)

For each nonzero rational form on the eight arrays, discard its inactive rays. Infinitely many active rays remain, since a nonzero slot contributes all of one residue class and finitely many geometric rays cannot exhaust that class. GF-207's entropy budget then gives $\sum_m(1-\operatorname{Dim}_{\rm FS}(z_m))\le1$ for the tails $z_m$ indexed by the active-ray count. Here $\operatorname{Dim}_{\rm FS}$ is strong finite-state dimension. In particular these tails tend to dimension one even though their real magnitudes tend to zero. The full scalar combination may still have unresolved distribution. [GF-207 entropy budget](../phase38/w1-search-log-pi-sol.md#7-an-entropy-budget-for-sy-08-remainders)

## J3–J4. Bounded Gaussian logarithm and arctangent search

**Paper proof of the test.** Use $z=(a+ib)/4$ with $0<a^2+b^2\le9$ and $\mathcal L(z)=-\log(1-z)$. This is the principal log of $w(z)=1/(1-z)$ since both $w(z)$ and its inverse are in the right half-plane. With integer weights, compare the Gaussian unit and signed Gaussian prime multiplicities of $\prod_i w(z_i)^{k_i}$ with those of the exponential of the target. Use unique factorization in $\mathbb Z[i]$ and the half-open first quadrant for prime associates. Exact division in increasing norm suffices since proper nonunit factors of a composite have strictly smaller norms. Independently cross-multiply at each match.

Use principal argument $(-\pi,\pi]$, so the negative real axis has positive argument. When multiplying two factors of positive argument, increment an integer winding count if the product has nonpositive argument. For two factors of negative argument, decrement it if the product has nonnegative argument. Their angle sums lie in $(0,2\pi]$ and $(-2\pi,0)$, respectively, which proves the rule including axes. Angles of opposite signs do not cross the branch seam. Repeated multiplication by $w(z)$ or its inverse lifts the argument exactly. Equality with the principal target is equivalent to a matching product and zero winding. For example, $8\mathcal L((1+i)/2)=\ln16+2\pi i$ passes the product test for $\ln16$ and fails the winding test.

**Finite certificate.** Search all nonempty supports of size 1 or 2 with nonzero integer weights of magnitude at most 8, and all size-3 supports with magnitude at most 2. The 28 points and 13 Gaussian primes give 306,880 candidates. For $M_j=\sum_i k_i z_i^j$, the last four columns count accepted identities cancelling the indicated moments. Real and imaginary each require both orders 1 and 2.

~~~text
target                 accepted  aliases  M1=0  M1=M2=0  real  imag
0                           106       16     0        0     0    26
ln 2                         68        6     3        0     0    18
ln 3                         20        0     0        0     0     8
ln 5                         21        0     0        0     0    11
ln 16                        34       14     0        0     0    16
i pi/2                       51        7     0        0     1     0
i pi                         15       17     0        0     1     0
2i atan(1/2)                 26        0     0        0     2     0
(ln 2)/2+i pi/4               47        6     0        0     0     0
~~~

The first-order witnesses for $\ln2$ are $2\mathcal L(3/4)-3\mathcal L(1/2)$, $\mathcal L(-1/2)-\mathcal L(1/4)+\mathcal L(3/4)$, and $2\mathcal L(1/2)-\mathcal L((1-i)/2)-\mathcal L((1+i)/2)$. The last witness uses nonreal points. Cancelling the first $d$ complex moments on $d$ distinct nonzero arguments forces all weights to vanish by the Vandermonde determinant times $\prod_i z_i$. The two-moment exclusion for size 3 is finite and specific to this box. A useful denominator or digit transfer from these identities remains **Open**.
## K1. Euler's constant outside linear harmonic extrapolation

**Paper proof.** Let $D(X)=\sum_{n\le X}\tau(n)$ for positive integer $X$. With $r=\lfloor\sqrt X\rfloor$, the divisor hyperbola gives $D(X)=2\sum_{n\le r}\lfloor X/n\rfloor-r^2$. Replace each floor by $X/n+O(1)$ and use $H_r=\ln r+\gamma+O(1/r)$ to obtain $D(X)=X\ln X+(2\gamma-1)X+O(\sqrt X)$. Put $R(X)=(D(X)/X+1)/2$. Then

$$
2R(X)-R(X^2)=\gamma+O(X^{-1/2}),\qquad
\operatorname{den}(2R(X)-R(X^2))\mid 2X^2.
$$

At $X=b^m$ in even radix the denominator is radix-supported, and the error is $O(b^{-m/2})$ for the denominator bound $2b^{2m}$. Floor regularization eliminates the harmonic shell in the rational part. These rates supply no digit transfer.

**Paper proof with the Brent–McMillan identity as External input.** A nonlinear quotient gives a different shell test. Use $K=8n$ and put

$$
B=\sum_{k=0}^K n^{2k}(K!/k!)^2,\qquad
A=\sum_{k=0}^K n^{2k}(K!/k!)^2 H_k,\qquad R_n=A/B.
$$

For $n=2^m$ define $G_n=R_n-m\,\ell_{3n}$, where $\ell_J=2\sum_{k=0}^{J-1}3^{-2k-1}/(2k+1)$ approximates $\ln2$. The Brent–McMillan identity is $\gamma+\ln n=S_0(2n)/I_0(2n)-K_0(2n)/I_0(2n)$, with $S_0$ and $I_0$ the numerator and denominator series matching $A$ and $B$ before scaling and truncating. The quotient truncation error is $O(n(e/8)^{16n})$. Indeed $H_k\le k$, the first omitted weight is at most $(e/8)^{16n}$ by $k!\ge(k/e)^k$, subsequent weight ratios are at most $1/64$, and the unscaled denominator is at least 1. The log truncation error is $O(9^{-3n})$ by the geometric tail. The quotient $K_0(2n)/I_0(2n)$ is $\Theta(e^{-4n})$ by the integral formulas for $K_0$ and $I_0$. The integrands $e^{-2n\cosh v}$ on $[0,\infty)$ and $e^{2n\cos v}$ on $[0,\pi]$ have Gaussian width $n^{-1/2}$ after removing their endpoint exponential factors. Integrating on $[0,n^{-1/2}]$ gives the lower bounds, and $\cosh v-1\ge v^2/2$ and $1-\cos v\gg v^2$ give the upper bounds. The smaller truncation errors show $G_n-\gamma=\Theta(e^{-4n})$ with positive sign for large dyadic $n$. [Brent and Johansson, formula (1)](https://arxiv.org/abs/1312.0039)

An available denominator is $B\,\operatorname{lcm}(1,\ldots,K)\,3^{6n}\operatorname{lcm}(1,\ldots,6n)$. Its log is $16n\ln n+O(n)$ by Stirling, the classical lcm bound, and $1\le B/(K!)^2\le e^{2n}$ from comparing the square sum with the square of the exponential series. If $q_n=\operatorname{den}(G_n)$, the actual reduced denominators satisfy $\ln q_n+\ln q_{2n}\ge4n-O(1)$ for all large dyadic $n$. The two-sided error estimate gives distinct consecutive dyadic approximants separated by $O(e^{-4n})$. Distinct rationals with denominators $q_n,q_{2n}$ are separated by at least $1/(q_n q_{2n})$.

The parameter $n$ remains fixed within a run of the recurrence $B_{k+1}=(k+1)^2 B_k+n^{2k+2}$ with $B_0=1$. Here $B_k$ uses cut $k$ in the definition of $B$. Its harmonic companion obeys $A_{k+1}=(k+1)^2 A_k+H_{k+1}n^{2k+2}$ with $A_0=0$. The rational quotient uses these two coupled hypergeometric sums. The denominator bound from the recurrence can be compared with the exact shell calculation below.

For primes $K/2<p\le K$ with $p\nmid n$, terms $k<p$ have the factor $p^2$ in their integer weights. Also $pH_k\equiv1\bmod p$ for $p\le k\le K$. Thus $pA\equiv B\bmod p$, and

$$
B\equiv (K!/p!)^2 n^{2p}\sum_{j=0}^{K-p}\frac{n^{2j}}{(j!)^2}\pmod p.
$$

Here $(K!/p!)$ is a unit at $p$, and the congruence follows by writing $k=p+j$. When the sum is nonzero, $R_n$ has a pole of order one. That pole persists in $G_n$ if $p>6n$ and $p\ne3$, since $\ell_{3n}$ is then $p$-integral. The replay checks 72 poles of $R_n$ over $1\le n\le12$ (**Finite certificate**). The reduction identifies an explicit finite-field sum for the quotient shell. A uniform height or prime-support estimate sufficient for digit transfer remains **Open**.

In Sondow's integral family, $I_n=\binom{2n}{n}\gamma+L_n-A_n$, where $L_n$ uses positive rational weights on all $\ln(n+j)$, $1\le j\le n$, and $A_n$ is rational. The integral bound $I_n\le16^{-(n-1)}I_1$ follows from $(x(1-x)y(1-y))^n$. The normalized error is $O(\sqrt n\,64^{-n})$. In a rational combination with largest index $n$ and previous maximum $n'\le(1-\delta)n$ for fixed $\delta>0$, every prime in $(\max(n,2n'),2n]$ occurs only as $\ln p$ in the largest form. Such primes exist eventually by the prime number theorem. Unique factorization of rational numbers after clearing weights forbids simultaneous exact log cancellation. This obstruction is in the log form itself. Closely spaced ensembles and quantitative cancellation remain **Open**. [Sondow's integral identity](https://arxiv.org/abs/math/0209070) · [BA-90 harmonic shell](../phase38/w1-classical-scan-sonnet.md#4-f3--eulers-γ-exploratory-outside-bc-01bc-50)

## K2. A residue reflection and determinant for exponential Padé approximants

**Paper proof.** Define $Q_n(x)=\sum_{j=0}^n\binom{n+j}{j}\frac{n!}{(n-j)!}(-x)^{n-j}$ and $P_n(x)=Q_n(-x)$. For a prime $p\nmid x\in\mathbb Z$, set $r=n\bmod p$ in $[0,p-1]$ and $s=\min(r,p-1-r)$. Then

$$
Q_n(x)\equiv(-x)^{n-s}Q_s(x)\pmod p.
$$

At $j>r$ the falling factorial supplies a factor $p$. At $j\le r$ the coefficient is $\prod_{i=0}^{j-1}(n-i)(n+i+1)/j!$, invariant under $n\mapsto-1-n$, and it vanishes modulo $p$ if $j>p-1-r$. In particular $p\nmid Q_n(x)$ when $p\mid n(n+1)$ and $p\nmid x$.

Coefficient comparison gives $Q_{n+1}=2(2n+1)Q_n+x^2Q_{n-1}$ for $n\ge1$, and $P_n$ obeys the same recurrence. Starting from $(P_0,Q_0)=(1,1)$ and $(P_1,Q_1)=(2+x,2-x)$, the determinant satisfies

$$
P_n Q_{n-1}-P_{n-1}Q_n=2(-1)^{n-1}x^{2n-1}.
$$

At $x=\pm1$ both entries are odd and coprime. At $x=2$, scaling both columns by $2^{-n}$ gives the recurrence $U_{n+1}=(2n+1)U_n+U_{n-1}$ with scaled determinant of magnitude 2. Both columns have parity sequence $1,0,1$ repeated. The exact gcd of the original row is $2^n(1+\mathbf1_{n\equiv1\bmod3})$.

The $x=1$ fractions are exactly the Euler convergents at indices $3n-2$ for $n\ge1$, taking the initial quotient 2 at index zero. For the proof, let $V_n,W_n$ be the numerator/denominator column vectors at that convergent and its predecessor. Appending the Euler block $(2n,1,1)$ gives $V_{n+1}=(4n+1)V_n+2W_n$ and $W_{n+1}=(2n+1)V_n+W_n$. Elimination gives $2W_n=V_n+V_{n-1}$, with $V_0=(1,1)$, $V_1=(3,1)$. The diagonal recurrence follows. At $x=-1$ the columns of the Padé numerator/denominator pair are interchanged relative to $x=1$, so the prime reflection also applies to the corresponding reciprocal subsequence. [Euler convergents](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/ateo.pdf)

The diagonal Padé remainder $Q_n(x)e^x-P_n(x)$ is $(-1)^n x^{2n+1}(n!)^{-1}\int_0^1 e^{tx}t^n(1-t)^n\,dt$, by repeated integration by parts. For fixed $x$ here the integral is within constant factors of $(n!)^2/(2n+1)!$. Also $Q_n(x)/((2n)!/n!)\to e^{-x/2}$. The relative coefficient of $(-x)^k$ is $(1/k!)\prod_{i=0}^{k-1}(n-i)/(2n-i)$, bounded by $2^{-k}/k!$. Thus the reduced denominator has $\ln q_n=n\ln n+O(n)$, and the error is $q_n^{-2+o(1)}$ for $e$, $1/e$, and $e^2$ as $n\to\infty$. The exceptional row $n=1$ for $e^2$ has $Q_1(2)=0$. An infinite useful residue-selected subfamily stays **Open**. [Padé formulas for the exponential](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/ateo.pdf) · [Arithmetic of exponential Padé approximants](https://arxiv.org/abs/2007.01329)

## K3–K4. Cahen and algebraic Newton orbits

**Paper proof with the Cahen continued fraction (Davison–Shallit 1991) as External input.** Put $s_0=2$, $s_{k+1}=s_k^2-s_k+1$ and $C=\sum_{k\ge0}(-1)^k/(s_k-1)$. By Davison–Shallit (*Continued fractions for some alternating series*, Monatsh. Math. 111 (1991), 119–126), the simple continued fraction of $C$ has convergents coinciding (past the initial terms) with the alternating partial sums, with reduced denominators $D_k=\prod_{0\le j<k,\ k-j\ {\rm odd}}s_j$ (every convergent denominator in the infinite tail is such a $D_k$). Telescoping gives $C=\sum_{j\ {\rm even}}1/s_j$. Pairwise coprimality follows from $s_k=1+\prod_{j<k}s_j$. For $j\ge2$ every prime divisor $\ell$ of $s_j$ is $1\bmod6$. The primes 2 and 3 occur earlier, and $s_{j-1}$ satisfies $u^2-u+1=0\bmod\ell$, so it has order 6. Each fixed prime set $S$ contributes at most a constant factor to every $D_k$, even when its primes occur to high powers in their unique Sylvester term. For $S=\{p:p\mid b\}$ call this factor $C_b$. If a denominator $Q$ on this chain divides $b^u(b^d-1)$, then $b^d-1\ge Q/C_b$. More generally, by Legendre's convergent criterion and Davison–Shallit's exhaustiveness of the convergent denominators $D_k$, there are only finitely many rationals with $S$-unit denominators $Q$ and error $|C-P/Q|<1/(2Q^2)$. The exponent-three approximations in this chain therefore give no infinite fixed-support denominator route. [Phase 38 Sylvester identities](../phase38/w1-classical-scan-sonnet.md#6-f5--cahens-constant-bc-44-and-the-pierceengelcfmahler-links)

For $\sqrt2$, Newton from $3/2$ sends the reduced pair $(a,c)$ to $(a^2+2c^2,2ac)$, preserving $a^2-2c^2=1$ by squaring the norm. For $\varphi$, Newton from $2/1$ sends it to $(a^2+c^2,c(2a-c))$, preserving $a^2-ac-c^2=1$ by expansion. Each norm-one pair is primitive. Factoring the respective minimal polynomials gives error of order $c^{-2}$ for both sequences.

For the plastic number $\rho$, the real root of $x^3-x-1$, start Newton at $31/23$. The iterates decrease to $\rho$ by strict increase and convexity of the polynomial on $[13/10,7/5]$. The unreduced update is

$$
(A,C)=(2a^3+c^3,\ c(3a^2-c^2)).
$$

Starting with $23\mid c$ and $23\nmid a$, this property persists. A prime dividing $c$ can divide $A$ only at 2. A common odd prime $\ell\nmid c$ must satisfy $3(a/c)^2=1$ and $2(a/c)^3+1=0$ in $\mathbb F_\ell$. The first excludes 3. Otherwise they give $a/c=-3/2$, forcing $\ell=23$, incompatible with $\ell\nmid c$. The exact gcd is 2 when $c$ is even, since $v_2(2a^3+c^3)=1$, and 1 when $c$ is odd. The next reduced denominator is $\Theta(c^3)$, whereas for $z=a/c$ the new error is

$$
z_{\rm next}-\rho=\frac{2z+\rho}{3z^2-1}(z-\rho)^2.
$$

The factor is bounded above and below by positive constants. The log height grows as $\Theta(3^n)$ and the negative log error grows as $\Theta(2^n)$, by iterating the recurrences with bounded additive errors once height and accuracy are large enough. The approximation exponent relative to the actual reduced denominator tends to zero on this Newton orbit. No digit distribution conclusion for the three algebraic constants follows.

## L1. Equal dimensions in a dense cyclotomic family

**Paper proof.** In base 2 take prime $p=3$ and the genuine cyclotomic rays

$$
a_k=\sum_{j\ge0}3^{-j}2^{-2k3^j},\qquad k\ge1,\quad 3\nmid k .
$$

These are the rays $A_m$ of GF-211 at the permitted $3$-independent seeds $m=2k$. Use their natural increasing order, and fix a maximum nonnegative coefficient $K$. The set of values $\sum_k c_k a_k$ with all $c_k\in\{0,\ldots,K\}$ is the full interval $[0,K\sum_k a_k]$ for $K\ge13$. For $1\le K\le12$ it has gaps accumulating at zero. This gives a sharp interval threshold for this specific dense alphabet. The factor 2 used to normalize GF-211 would simply dilate the interval. [GF-211 rays](../phase38/w1-cyclotomic-pointprocess-sol.md#i11-an-exact-denominator-for-the-persistent-series)

For the proof write $B=4$ and $R_k=\sum_{l>k,\ 3\nmid l}a_l$. Then
$B^{-k}\le a_k\le B^{-k}(1+\frac12 B^{-2k})$ by summing the geometric coefficient tail. At $k\equiv 2\bmod3$, the leading geometric tail is

$$
\sum_{l>k,\ 3\nmid l} B^{-l}
=B^{-k}\frac{B^{-2}+B^{-3}}{1-B^{-3}}=\frac5{63}B^{-k}.
$$

Here $k\ge2$, so $13R_k\ge(65/63)B^{-k}>a_k$. At $k\equiv1\bmod3$, $13R_k\ge 13B^{-k-1}>a_k$. If $KR_k\ge a_k$ at every seed, the intervals $c a_k+[0,KR_k]$ for $c=0,\ldots,K$ cover $[0,K(a_k+R_k)]$. Iteratively select a covering coefficient. The unused tail bound $KR_k\to0$ proves exact equality to the desired value. If $1\le K\le12$, then along $k\equiv2\bmod3$ the tail ratio $R_k/B^{-k}\to5/63$, so $KR_k<a_k$ eventually. A value using any term through $k$ is at least $a_k$ by positivity and monotonicity, and one avoiding those terms is at most $KR_k$. This proves the gaps.

For each $\alpha\in(0,1)$ take the mask $\epsilon_n=\lfloor\alpha(n+1)\rfloor-\lfloor\alpha n\rfloor$ on digit positions $n\ge0$. On enabled positions choose independent fair binary digits, and put zero elsewhere. A block of length $\ell$ has at most $\ell+1$ possible masks, since it is determined by the initial rotation phase and its discontinuities on the circle. Over the first $M$ aligned blocks there are $\alpha\ell M+O(1)$ enabled sites. The expected empirical block law is a mixture of uniform laws on binary subcubes of these masks. Its entropy in bits is at least the average enabled count per block by concavity and at most that count plus $\log_2(\ell+1)$ by the chain rule. For a fixed word, the aligned occurrence indicators are independent and bounded. The strong law, applied simultaneously for the countably many words and lengths, makes the actual empirical law differ from its expected law by $o(1)$ at every fixed length. Continuity gives the same entropy bounds up to $o(1)$. The aligned entropy characterization of finite-state and strong finite-state dimension yields both equal to $\alpha$. A finite initial zero prefix puts the value inside the cyclotomic interval and affects neither dimension. The coefficient construction then gives the exact value as the ray sum. This is an existence result for arbitrary real $\alpha$, using a fixed alphabet and no square-packet schedule. The dense support of available seeds is essential to this interval argument. [Aligned entropy characterization](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

## L2. Two-prime NN cells and sparse non-frozen families

**Lean-supported paper proof.** Fix $b\ge2$ and one or two odd primes $p\nmid b$. For each prime, use bounded integer weights $c_m$ on distinct seeds $m$ prime to $p$ and divisible by $\operatorname{ord}_p(b)$. Assume the number of selected seeds up to $N$ is $N^{o(1)}$. Define

$$
U_p=(p-1)\sum_{m}c_m\sum_{j\ge0}p^{-j}b^{-mp^j}.
$$

No nesting, freezing, or dominance of individual blocks is needed. Write $m=p^{r_m}t_m$ with $1\le t_m<p$, where $r_m=\lfloor\log_p m\rfloor$ is a scale index. In $\mathbb Z_p$ define

$$
F_p(t)=\sum_m c_m p^{r_m}
\begin{cases}p,&t<t_m,\\1,&t\ge t_m.\end{cases}
\qquad
R_p=\{t\in[1,p):F_p(t)=0\}.
$$

The $p$-adic series converges uniformly because there are finitely many seeds at each scale and $r_m$ tends to infinity along the seeds. For a cut $n=p^s t$ write $P_{p,n}$ for the shifted completed prefix. Then its denominator divides $p^s$, and it is an integer precisely when $F_p(t)\equiv0\bmod p^s$. More generally its denominator is $p^{\max(0,s-v_p(F_p(t)))}$, with $v_p(0)=+\infty$.

Indeed, for a seed with last completed level $d_m$, replace $b^{-mp^j}$ by 1 modulo $p^{j+1}$ using the multiplicative order and lifting the exponent. In the prefix this replacement changes only integers since any denominator divides a power of $p$. The sum $(p-1)\sum_{j=0}^{d_m}p^{-j}=p-p^{-d_m}$ gives

$$
P_{p,n}\equiv-b^n\sum_{m\le n}c_m p^{-d_m}\pmod{\mathbb Z}.
$$

For $r_m\le s-1$, $d_m=s-r_m$ when $t\ge t_m$ and $d_m=s-r_m-1$ otherwise. Hence $p^s c_mp^{-d_m}$ is exactly the corresponding term in $F_p(t)$. All cases with $r_m\ge s$ contribute zero modulo $p^s$, including seeds not yet active. This proves the assertion at switches and at unsettled scales as well.

Let $z_0$ be a noninteger rational with denominator coprime to $b$, with periodic orbit law $\nu$. For $y=z_0+\sum_p U_p$ and every fixed word $w$ the prefix frequency is

$$
f_w(N;y)=(1-\zeta_N)b^{-|w|}+\zeta_N\nu[w]+o(1),
$$

where

$$
\zeta_N=\frac1N\int_0^N
\prod_p\mathbf1_{R_p}\bigl(x/p^{\lfloor\log_p x\rfloor}\bigr)\,dx.
$$

The product includes both primes when present. In particular, in NN cells where **both denominators are of order $N$**, the sum of their orbits is Haar in the macroscopic count, with the same conclusion after restriction to fixed progressions of starts. The estimate holds for all fixed nonzero joint Fourier modes on the two phases in such cells. To see the denominator condition, a nonzero component at one prime has a pole there, and the other prime's contribution is integral there. For a mode with both components nonzero the reduced denominator is the product after bounded frequency-dependent reductions. Its size is $O(N^2)$ even when each factor is of order $N$. A mode with just one nonzero component retains the corresponding growing factor. Fixed support with $c=pq$ therefore applies directly. [Fixed-support orbit theorem](../../NormalityChecker/SmoothOrbit.lean#L207)

In any subinterval of such an event-free cell of length at least $N^\epsilon$, the rational model has relative Fourier error $o(1)$ for each fixed $\epsilon>0$. This follows by taking $d>2/\epsilon$ in the fixed-support estimate. Shorter subintervals do not require any relative estimate for the aggregate argument below.

Here are the all-cutoff details. On a shell $p^s\le n<p^{s+1}$, the actual resonance test is the step set $R_{p,s}=\{F_p=0\bmod p^s\}$. These sets decrease to $R_p$, and each finite set of congruence tests is piecewise constant with a number of endpoints bounded by the count of seeds through $p^s$. For fixed $H$, the disagreement region $R_{p,H}\setminus R_{p,s}$ contributes at most $O_p(N\,|R_{p,H}\setminus R_p|)+N^{o(1)}$ positions through $N$. This follows by counting integers on its step intervals, with error at most a constant per interval over all shells. The same bound holds on any fixed stride. The integral with $R_{p,H}$ differs from the integral with $R_p$ by at most $O_p(N\,|R_{p,H}\setminus R_p|)$. These bounds hold also on the last partial shell. They justify using the integral even for an $R_p$ with infinitely many boundary points.

Discard the first $\sqrt N$ cuts and cuts within $\lfloor\log_b N\rfloor$ before an event. There are $N^{o(1)}$ events through $2N$ because each seed supplies $O(\log N)$ events. Bounded coefficients and distinct positions within each prime give a real tail $O_b(b^{-\lfloor\log_b N\rfloor})$ on the remaining cuts. Partition them further at events and at the finitely many scaled boundaries of $R_{p,H}$, using good blocks of length $\lfloor N^{1/3}\rfloor$ and charging partial blocks. The total discarded length is $o(N)$. On the complement of simultaneous $R_{p,H}$, some denominator grows at least as $p^{s-H}$, uniformly at retained cuts. The resulting fixed-support denominators are $O(N^2)$ before or after adding the rational offset. Use the fixed-support estimate on the blocks, or on their portions on any fixed stride with base the corresponding power of $b$. The same support condition then holds with a fixed polynomial exponent. On simultaneous actual resonance the rational orbit is exactly that of $z_0$ at prefix level, and its points stay away from all radix-cylinder boundaries of any fixed depth. Count each periodic phase there by its stride, using the step sets $R_{p,s}$. The real tails tend to zero. Finally let $H\to\infty$ to remove the comparison error. These bounds prove the asserted word law. Haar arc counts have uniform error by a fixed mesh followed by mesh refinement. The near-periodic orbit counts are bounded between narrower and wider arcs at the maximum tail error, in both directions of comparison with $\nu$. Thus extreme discrepancy is $\zeta_N D(\nu)+o(1)$ as well.

At every fixed aligned block length $\ell$, the Haar part is uniform by the stride estimate, and the resonant part is supported on at most the period $\pi_0$ of $z_0$. Concavity and mixture entropy bound the normalized entropy between $1-\zeta_N-o(1)$ and $1-\zeta_N+\log_b(2\pi_0)/\ell+o(1)$. The two dimensions are the liminf and limsup of $1-\zeta_N$. With two primes the cutoff curve is the continuous function of the two logarithmic phases $v_p=\{\log_p N\}$ given by

$$
\int_0^1\prod_p\mathbf1_{R_p}\bigl(p^{\{v_p+\log_p x\}}\bigr)\,dx.
$$

Continuity follows by bounding the difference of products by the sum of the individual indicator differences. After changing variables to $-\log x$ and discarding the exponentially small tail, each difference is controlled by $L^1$ continuity of periodic translations. The two logarithmic phases are dense as the continuous log-time varies since $\log p/\log q$ is irrational, and the log-time mesh of integer $N$ tends to zero. Thus the extrema of this curve give the full sparse two-prime dimension pair. This discharges the NN clause of the Phase 37 bracket for the finite and sparse infinite families described here. [Phase 37 NN bracket](../phase37/w1-cyclotomic-transfer-sonnet.md#i42-two-primes-and-composite-moduli)

For one prime the curve reduces to $(|R_p|/(p-1)+|R_p\cap[1,t)|)/t$ at $t=N/p^{\lfloor\log_pN\rfloor}$. Its derivative almost everywhere is $(\mathbf1_{R_p}(t)-\zeta(t))/t$. A constant curve therefore has value 0 or 1. With two primes write $f(v)=\prod_p\mathbf1_{R_p}(p^{v_p})$ on the torus and $\omega_p=1/\log p$. In the variable $s=-\log x$, the curve is $\int_0^\infty e^{-s} f(v-\omega s)\,ds$. Its Fourier coefficient at $h$ is $\widehat f(h)/(1+2\pi i h\cdot\omega)$. Hence a constant curve forces $f$ to be constant almost everywhere by uniqueness of Fourier coefficients, and $f$ is an indicator. In either case a nontrivial sparse family cannot have resonance of full measure. Indeed for a seed $m>1$ with nonzero $c_m$, reduce $F_p$ modulo $p^H$ with $H>r_m+v_p(c_m)$. Its switch cannot coincide with any other seed's switch because the seeds are $p$-free. Its jump is nonzero modulo $p^H$, forcing nonresonance on an interval. If only seed 1 is present the function is constant nonzero. Thus equal interior dimensions are excluded even past freezing for either of these sparse families. The dense construction in L1 uses control from the many available low-depth terms.

## L3. Individual prescribed cap-two windows

**Paper proof using External input (`GF-126` Li oscillatory estimate via `GF-179`).** Let $y$ be transcendental in the selected field and use the maximum unanchored discrepancy $\mathcal D_T(M)$ over length-$M$ windows in the first $T$ shifts. The middle-quarter cylinder estimate (`GF-179`, inheriting `GF-126`) supplies a run $0^L$ starting at some $a\in[T/4,T/2]$, with

$$
L=\tfrac12\log_b T-O_{y,b}\bigl(\log_b(2+\log\log(4T))\bigr).
$$

For $1\le q\le L$, the first $L-q+1$ shifts of this run belong to $[0,b^{-q})$. The window **of the prescribed length $M$** starting at $a$ therefore satisfies, for $1\le M\le T^\theta$ ($0<\theta<1/2$, and more generally $1\le M\le T/4$),

$$
M\mathcal D_T(M)\ \ge\
\min(M,L-q+1)-Mb^{-q}.
$$

If $L\le M\le T^\theta$ for fixed $\theta<1/2$, choose $q=\lfloor\log_b M\rfloor+1\le L$ eventually. The expected count is less than one. Uniformly over the specified range the raw discrepancy is at least $(1/2-\theta)\log_b T-O_{y,b}(\log_b(2+\log\log(4T)))$. The test uses a shorter cylinder to control the expected count as $M$ grows. Small $M$ are covered by the same inequality, including discrepancy tending to one for $M\le c\log_b T$ with $c<1/2$. The numerical onset remains **Conditional** on the GF-179 calibration. Individual-window estimates throughout the longer range up to $T/4$, and square-root fluctuation lower bounds on the selected field, are **Open**. [GF-179](../phase36/w1-cap2-reciprocal-sol.md#j-moving-windows-of-every-length) · [GF-212 paired-window comparison](../phase38/w1-cyclotomic-pointprocess-sol.md#i41-a-logarithmic-lower-bound-at-two-nearby-window-lengths)

## M1. The cubic correction on the reciprocal Stoneham packet

**Paper proof.** Let $\alpha=\sum_{m\ge1}3^{-m}2^{-3^m}$, $x=1/\alpha$, $t=3^k$, $B=2^t$, and let $a=U/(tB)$ be the $k$th truncation. Then $U$ is odd, $U\equiv1\bmod3$, and $U\asymp tB$. At $k\ge2$ put

$$
J=\frac{tB^4}{U}-\frac{tB^2}{3U^2},\qquad
Z=J+\frac{t}{9U^3}.
$$

Their reduced denominators are $U^2$ and $U^3$ because their numerators after scaling by these denominators are units modulo $U$. Write $V=3B^2U$ and $q=V+1$. Since $Z=(t/9)(V^2-V+1)/U^3$, the difference from $B^3/(a+B^{-3}/(3t))=3tB^6/q$ is $(t/9)/(qU^3)=O(t^{-3}B^{-6})$. The remaining Stoneham tail is $O(B^{-9}/t)$, so $|B^3x-Z|=O(B^{-6}/t)$. Summed over the powers $2^j$ for at most $6t$ shifts, the real comparison error is $O(t^{-1})$. For the first $3t$ shifts the contribution of the last term of $Z$ is $O(t^{-2})$ after summation. The first-half fixed-frequency problem is therefore the actual orbit of $J$ modulo one. [GF-212 reduction](../phase38/w1-cyclotomic-pointprocess-sol.md#i42-real-reduction-of-the-first-half-of-the-stoneham-packet)

For the second half there is an exact factorization of the correction $B^3(Z-J)=1/(9t^2a^3)$. Since $\alpha-a=O(B^{-3}/t)$ and $a$ is bounded away from zero, replacing $a^{-3}$ by $x^3$ contributes only $O(t^{-3})$ in total over $3t$ doublings. Thus the second-half Weyl sum at fixed frequency $h$ is, uniformly for $m\le3t$,

$$
\sum_{j<m}
e\left(h2^j B^3J+\frac{h2^j x^3}{9t^2}\right)+O_h(t^{-1}),
\qquad e(u)=\exp(2\pi i u).
$$

The cubic term reaches a fixed angular scale after $2\log_2 t+O_h(1)$ steps. At the first $j$ with $2^j|h|x^3/(9t^2)\ge1/4$ the phase difference lies between $1/4$ and $1/2$ in absolute value before reduction, and the summands with and without the term differ by at least $\sqrt2-o(1)$ in modulus. Hence at least one of the adjacent prefix comparison errors is $\ge1/\sqrt2-o(1)$. The second half cannot admit an $o(1)$ uniform prefix approximation by the quadratic comparison alone. An $o(t)$ comparison is a weaker question.

The return bound for the actual $U$ in GF-187 (apply one level earlier with powers 2 and 3) makes the rational residues distinct within each of the two halves for every fixed nonzero $h$ for large $k$. The existing mean-square argument averages across starts. At the prescribed start the missing estimates are $o(t)$ for the maximal prefix sum on $J$ and an $o(t)$ diagonal Weyl estimate for the displayed second-half pair. Neither follows from the first-half denominator reduction or the real comparison alone. Both remain **Open**. [GF-187 returns and the fixed-start distinction](../phase36/w1-cap2-reciprocal-sol.md#k1-distinct-residues-in-the-actual-stoneham-packet)

## M2. Structural limits and known unbounded gaps for the weighted cube

**Paper proof with Ghidelli as External input.** Put $Y=C_1(3)^3=\sum_{m\ge3} c_m4^{-m}$, where $c_m=\sum_{x^3+y^3+z^3=m}3^{-v_3(xyz)}$ over ordered positive triples. The support is precisely the sums of three positive cubes. Ghidelli's theorem for nonnegative cubes guarantees arbitrarily long gaps, at size $\gg\sqrt{\log N}/(\log\log N)^2$ below $N$. They also avoid the positive support. As the lengths tend to infinity the preceding positive supported endpoints tend to infinity, since positive cubes alone give unbounded support through $(1,1,z)$. This yields an unbounded sequence of support gaps. The **qualifying** condition from the arithmetic of the weighted series is stronger.

At a preceding supported endpoint $M$ let $3^{e_M}$ be the reduced denominator of $R_M=\sum_{m\le M}c_m4^{M-m}$, and let $\tau_M=4^M Y-R_M$. The positive tail would give irrationality if $3^{e_M}\tau_M\to0$ along unbounded cuts. For any fixed positive integer $v$ with $vY$ integral, $v3^{e_M}\tau_M$ would then be a positive integer tending to zero. Here $3^{e_M}\le M$ by the coordinate bounds. Also $c_m=O_\epsilon(m^{1/3+\epsilon})$ because after choosing $x$ each divisor $y+z$ of $m-x^3$ determines $yz$ and hence at most two ordered pairs. If the next support lies at $M+g$, the tail is $O_\epsilon((M+g)^{1/3+\epsilon}4^{-g})$. In particular $g\ge (4/3+\delta)\log_4 M$ for unbounded $M$ suffices. The known sublogarithmic gap theorem leaves the depth-weighted tail condition unresolved. [Ghidelli's quantitative gap theorem](https://arxiv.org/abs/1910.05070) · [GF-55 on residue-boosted alternatives](../phase26/classical-constants-and-nonlinear-boundaries.md#34-the-exact-exponent-obstruction)

**Paper proof of the exact local obstruction.** An integer $m$ is a sum of three cubes modulo every modulus if and only if $m\not\equiv4,5\bmod9$. For $p\ne3$ with $p\equiv2\bmod3$ cubing permutes $\mathbb F_p$. For $p\equiv1\bmod3$, the cube set has $(p+2)/3$ elements, and the Cauchy–Davenport inequality twice gives the full field for the triple sum. A solution has a nonzero coordinate for a nonzero target. For target zero use $(1,-1,0)$. In either case a unit partial derivative $3x^2$ lifts the solution to every $p$-power by correcting that coordinate. At $p=3$ the cubes modulo 9 are $0,\pm1$, so the stated two residues are excluded. Each allowed residue can be attained with a unit coordinate, including 0 by $(1,-1,0)$. From precision $3^a$ with $a\ge2$, vary a unit coordinate $x$ by $j3^{a-1}$ to change its cube by $jx^2 3^a\bmod3^{a+1}$. This lifts every allowed target. The Chinese remainder theorem finishes, and choosing positive representatives does not change any congruence. Thus direct CRT incompatibility of individual offsets gives blocks of length at most two.

**Paper proof of a modulus-cost restriction.** Consider a first-moment CRT strategy that assigns disjoint sets of primes $p>256$ to $K$ different offsets. Suppose the product of the relative representation counts for the primes assigned to each offset must be at most $e^{-1}$. Then the product $W$ of the assigned primes satisfies $\log W\gg K^2\log K$. In fact, let $r_p(m)$ count triples over $\mathbb F_p$. For $p\equiv2\bmod3$ it is exactly $p^2$. Otherwise use additive orthogonality and expand the nontrivial cubic exponential sum into its two nontrivial cubic Gauss sums, each of modulus $\sqrt p$. This gives $|r_p(m)-p^2|\le8p^{3/2}$ uniformly in $m$. The gain in negative log at a single prime is at most $16/\sqrt p$ for $p>256$. Disjointness makes $\sum_{p\mid W}p^{-1/2}\ge K/16$. If there are $u$ primes, this sum is at most $2\sqrt u$ by comparing the increasing primes with the increasing integers. Thus $u\gg K^2$ and $\log W\ge\log(u!)\gg K^2\log K$. This constrains the modulus budget, and hence search horizons taken at least as large as that modulus. The existence of infinitely many **qualifying** gaps or a residue-boosted substitute remains **Open**.

## M3. Actual cubic signs conditioned on the split-prime count

**Paper proof with Selberg–Delange as External input.** Let $\chi$ be a cubic Dirichlet character of conductor $q$, let $f=1*\chi$, and on its nonzero support write $f(n)=|f(n)|\xi^{t(n)}$ with $\xi=e^{i\pi/3}$. Let $S(n)$ count distinct unramified split prime factors of $n$. Write $\sigma(n)$ for the actual sign of either integral projection $2u-v$ or $v$ of $u+v\xi^2$, extended by zero where the projection vanishes. Fix a modulus $D$ divisible by $q$ and a reduced class $a\bmod D$. Uniformly for every integer $m$,

$$
\left|\sum_{\substack{n\le X,\ n\equiv a\bmod D\\S(n)=m}}\sigma(n)\right|
\ll_D X(\log X)^{-1/3}.
$$

Thus true signs cancel at a prescribed split count, in addition to the unconditional sign marginals. In particular, for a central strip with $O(\sqrt{\log\log X})$ possible split counts, summing this bound gives $o(X)$ for any subset of the allowed counts. The same bound applies to fixed prime valuations on the modulus followed by a reduced class on the cofactor.

To prove it, expand the sign profile on the six phases. It changes sign under $t\mapsto t+3$, so only odd phase indices $j=1,3,5$ occur. For $|u|=1$, each function $\mathbf1_{f(n)\ne0}\xi^{jt(n)}u^{S(n)}$ is multiplicative and bounded by 1, including at nonsplit square powers whose local coefficient vanishes. Use Dirichlet character orthogonality for $n\bmod D$. For a twist by $\psi\bmod D$, the prime coefficient depends only on the residue class. Its mean $z$ is zero unless $\psi$ is induced by one of $1,\chi,\chi^2$. For $\psi=\chi^a$ on units it is

$$
z=\frac{u+\xi^{j+2a}+\xi^{-j-2a}}{3}.
$$

Thus $\Re z\le2/3$ uniformly. For the Selberg–Delange bound, expand the prime coefficient in the finitely many Dirichlet characters modulo $D$ and divide the Dirichlet series by the corresponding powers of $L(s,\psi')$. The remaining Euler product converges absolutely for $\Re s>1/2$, with bounded coefficients uniformly for $|u|=1$ on closed sub-half-planes there. The fixed nonprincipal $L$ factors have no zeros at 1 and admit the fixed-modulus zero-free region. The usual compact-parameter form of Selberg–Delange then gives $O_D(X(\log X)^{\Re z-1})$, uniformly in $u$. Fourier inversion in $u$ isolates $S(n)=m$ with no loss because the integration is against a unit character. Fixed valuations are removed by multiplicativity and add only a fixed offset to $S(n)$. [Selberg–Delange method](https://arxiv.org/abs/2010.12929) · [GF-191 actual phase and unsigned comparison](../phase37/w1-pointprocess-reciprocal-sol.md#j3-the-cubic-phase-parity-and-the-signed-isolation-estimate)

For higher local factorial moments, the estimate above only handles one site. A sufficient true-sign estimate can be stated without discarding the parity of large nonsplit primes. At fixed stretch $k$ in the capped residue comparison, write the start as $kn-S(n)+d(a)$ with $d(a)$ fixed on its residue class. For a moment with one signed anchor and $r-1$ distinct competitors, restrict each split count to a central strip of width $O(\sqrt{\log\log X})$ and expand the anchor sign in the odd phase indices as above. Write the compared sites as $n+h_i$ with $h_0=0$. Because all starts lie in a bounded rescaled slab, $|h_i|\ll_k\sqrt{\log\log X}$ under this trimming. Once the classes are fixed, the cut count for the tuple depends on the $r-1$ differences $S(n+h_i)-S(n)$, each within $O_k(1)$ of $kh_i$. They can be isolated by Fourier inversion in $r-1$ variables. Consequently a bound of $o(X(\log\log X)^{-(r-1)/2})$ for the resulting twisted sum on each distinct shift vector, uniformly in those shifts and twist parameters, would suffice for this signed moment on the comparison. The core sum is a product with one true odd phase at the anchor, support indicators at competitors, and factors $\prod_{i\ge1}u_i^{S(n+h_i)-S(n)}$, with the central strip and arithmetic classes retained. There are $O_k((\log\log X)^{(r-1)/2})$ shift vectors, and the cut normalization costs $O_k(X^{-1})$ per admissible tuple. This makes the missing cancellation scale explicit. The product over distinct affine shifts is outside the single multiplicative Dirichlet-series argument. Its cancellation, or the weaker true signed first-arrival estimate that bypasses these moments, remains **Open** beyond order one. [BA-91 cube-shell limitation](../phase38/w1-cyclotomic-pointprocess-sol.md#i3-cubic-signs-after-regrouping)

## Reproduction

**Finite certificate.** Run [phase39_classical_general_sol.py](../../scripts/phase39_classical_general_sol.py) with Python's -B option. It uses only the standard library, integers and Fraction for arithmetic. Its AST audit rejects float and complex literals, true division, dynamic execution calls through their built-in names, and imports outside the finite allowlist. The replay covers coefficient rank and pole depths, the exact Gaussian search and angle lifts, Bessel shell and divisor hyperbola arithmetic, Padé gcd and prime reflection, Cahen and Newton denominators, cyclotomic prefixes and the alphabet threshold, the prescribed-window inequalities, reciprocal correction identities, cube congruences and the odd phase exponents. The limiting conclusions use the written proofs and the stated inputs.
