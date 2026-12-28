# The upper rate for simultaneous base ranges under Fourier decay

**Phase 94 A2 · Paper proof.** If the Fourier tail of a circle probability eventually falls below $\exp(-A\sqrt{\log L})$ for each fixed $A>0$, then almost surely all four contiguous passing ranges satisfy

~~~math
\limsup_{N\to\infty}\frac{\log R_x(N,\epsilon)}{N}
\le I(\epsilon)
~~~

simultaneously for every real $0<\epsilon<1$. Here $I$ is the infimum of the Bernoulli relative entropy costs defined below. For each fixed $\epsilon$ and each fixed shell exponent $\lambda>I(\epsilon)$, the proof finds a base failing **star** discrepancy in every sufficiently late shell almost surely. Discarding a small fixed fraction of the samples in an auxiliary test raises the logarithm of the frequency cutoff from order $N\log N$ to order $N^2$. The discrepancy itself still uses all $N$ samples.

[Phase 94 dispatch](../../../../docs/phase94-dispatch.md) · Package base commit `954b0438fb6298dbc4b98f697540549ffdd8061d` · Tree `139ede1196427002f827d147206e328f62f6c2bb`

## 1. Definitions and two upper bounds

Use natural logarithms unless a base is marked. Write $\chi(t)=\exp(2\pi \mathrm{i}t)$. Let $\mu$ be a Borel probability on the circle, represented by $[0,1)$. For integer $h$ put $\widehat\mu(h)=\int \chi(hx)\,d\mu(x)$ and for $L\ge1$ put

~~~math
T(L)=\sup_{|h|\ge L}|\widehat\mu(h)|.
~~~

For integer $b\ge2$, sample $y_i=\{b^ix\}$ at $0\le i<N$, with fractional part zero at integers. For a half-open interval $J=[u,v)$ in $[0,1)$ let $E(J)$ be its sample fraction minus $v-u$. Extreme discrepancy $D_N(x;b)$ is the supremum of $|E(J)|$ over $0\le u\le v\le1$. Star discrepancy $D_N^\star(x;b)$ restricts to $u=0$. These are Borel functions since both endpoints can be approximated from below by rationals, keeping zero fixed. An endpoint equal to a sample then retains its inclusion or exclusion in the limit.

Passage means discrepancy $\le\epsilon$. Write $R_x(N,\epsilon)$ for the supremum of integer bounds $B\ge1$ such that every base from 2 through $B$ passes the chosen test. Instantaneous tests use length $N$. Persistent tests require every length $M\ge N$ at the **same** tolerance. We suppress the arguments when clear.

| Test | Instantaneous | Persistent | Phase 93 Frontier symbols |
|---|---|---|---|
| Extreme | $B$ | $P$ | $B,B^*$ |
| Star | $B_{\rm star}$ | $P_{\rm star}$ | $S,S^*$ |

Thus the persistence superscript in [Phase 93](../../../phase93/Resonance/README.md) becomes $P$ here, including $B^{\mathrm{star},*}=P_{\rm star}$. Each range is one less than its first failing base, with value 1 for failure at 2 and infinity in the absence of failure. In particular $F=B+1$ for instantaneous extreme discrepancy. Taking the infimum of the instantaneous ranges over $M\ge N$ gives the corresponding persistent range. All four increase weakly with tolerance. Since $D_N^\star\le D_N$, each range lies between $P$ and $B_{\rm star}$.

For $0<q,p<1$ use the Bernoulli relative entropy and its infimum at excess $\epsilon$,

~~~math
D(q\Vert p)=q\log\frac{q}{p}+(1-q)\log\frac{1-q}{1-p},
~~~

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D(p+\epsilon\Vert p).
~~~

The second derivative in $q$ is $1/(q(1-q))\ge4$ and both value and slope vanish at $q=p$. Hence $I(\epsilon)\ge2\epsilon^2>0$. Only interior trial points for the infimum will be needed.

**Theorem 1 (polynomial decay, GF-663 Theorem 5.3).** If $T(L)\le C L^{-\beta}$ eventually for some $C,\beta>0$, there is a Borel set $\Omega_\mu$ of measure one on which the displayed upper bound holds for every range and every real fixed tolerance in $(0,1)$.

**Theorem 2 (weaker decay).** The same conclusion holds if for each $A>0$ there is an $L_A$ such that for every $L\ge L_A$,

~~~math
T(L)\le e^{-A\sqrt{\log L}}.
~~~

The proofs share the same test and variance argument. Section 5 gives a separate Fourier estimate for each theorem. Theorem 1 also follows from Theorem 2 since $\beta\log L-\log C$ eventually exceeds $A\sqrt{\log L}$ for every fixed $A$.

## 2. A test with small probability at every passing base

Fix $\epsilon\in(0,1)$ and $\lambda>I(\epsilon)$. Take $H=\lceil\exp(\lambda N)\rceil$ and use the $H$ integer bases in $[H,2H)$. Choose $0<p<1-\epsilon$ with $D(p+\epsilon\Vert p)<\lambda$. By continuity choose $\tau\in(p+\epsilon,1)$ with $D(\tau\Vert p)<\lambda$. Next choose a sufficiently small taper width $0<\rho<p/4$, put $\tilde p=p-3\rho$, and choose $\lambda'$ so that

~~~math
D(\tau\Vert\tilde p)<\lambda'<\lambda.
~~~

Take $0<\sigma<\tau-p-\epsilon$ and $0<\delta\le1-(p+\epsilon)/(\tau-\sigma)$. Put $s=\lfloor\delta N\rfloor$, $m=N-s$ and $k=\lceil\tau m\rceil$. Then $m\ge(1-\delta)N$ and

~~~math
\frac{N(p+\epsilon)}{m}\le\tau-\sigma.
~~~

Choose $\eta\in(0,\sigma)$ so small that $(1-\delta)D(\sigma\Vert\eta)>2\lambda$. This works for arbitrarily small fixed $\eta$ since $D(\sigma\Vert\eta)\ge\sigma\log(1/\eta)-\log 2$, by the maximum of binary entropy. This factor $1-\delta$ pays for the discarded fraction even in the leakage exponent.

**Inner taper.** On the circle take $g=1$ on $[2\rho,p-2\rho]$, zero outside $[\rho,p-\rho]$, and linear on each intervening ramp of width $\rho$. Put $K=\lceil1/(2\rho\eta)\rceil$, and let $f=g*F_K$ be circle convolution with

~~~math
F_K(u)=\frac1{K+1}\left|\sum_{r=0}^K \chi(ru)\right|^2.
~~~

This kernel is nonnegative, has integral one by orthogonality and has degree $K$. Consequently $0\le f\le1$, its degree is at most $K$, and its mean is the trapezoid area $p-4\rho+\rho=\tilde p$, independently of $K$. For $t\notin J=[0,p)$, and also at $t=0$, one has $g(t-u)=0$ for $|u|<\rho$, including across the circle cut. For $0<|u|\le1/2$ the geometric sum and $|\sin(\pi u)|\ge2|u|$ give $F_K(u)\le1/(4(K+1)u^2)$. Thus at those $t$,

~~~math
f(t)\le 2\int_\rho^{1/2}\frac{du}{4(K+1)u^2}
<\frac1{2(K+1)\rho}\le\eta.
~~~

Only a degree bound is needed. To ensure degree exactly $K$ even if the taper kills the top harmonic, put $u_0=1/(2(K+1)\rho)<\eta$ and $\gamma=(\eta-u_0)/2$. If the coefficient at $K$ vanishes, replace $f$ by $(1-\gamma)f+\gamma w$, where

~~~math
w(t)=\tilde p+\min(\tilde p,1-\tilde p)\cos(2\pi Kt).
~~~

This $w$ lies in $[0,1]$, has the same mean and has a nonzero coefficient at $K$. The replacement preserves the range and mean, with leakage at most $u_0+\gamma<\eta$. All test parameters, including $K$, are fixed independently of $N$.

**Auxiliary trials.** With $x$ and $b$ fixed, take independent uniform variables $U_i$ on $[0,1)$ for $i$ in $Q=\{s,\ldots,N-1\}$. Let $W_b(x)$ be the probability of at least $k$ successes $U_i<f(y_i)$. This averages only over the auxiliary coins. The orbit points are fixed during this experiment. No independence of digits, samples or bases under $\mu$ is used.

If $D_N^\star(x;b)\le\epsilon$, the number of retained visits to $J$ is at most the full count, which is bounded by $N(p+\epsilon)$ and hence by $m(\tau-\sigma)$. The event requires at least $\sigma m$ successes outside $J$. Each such success forces $U_i<\eta$, so their number is bounded by the count $Z$ of $U_i<\eta$ over **all** $m$ trials. Thus $W_b(x)\le\Pr(Z\ge\sigma m)$ with $Z$ binomial of parameters $m,\eta$. For $t=\log(\sigma(1-\eta)/(\eta(1-\sigma)))>0$, Markov's inequality applied to $e^{tZ}$ gives

~~~math
W_b(x)\le e^{-t\sigma m}(1-\eta+\eta e^t)^m
~~~

~~~math
{}=\exp(-mD(\sigma\Vert\eta))\le e^{-2\lambda N}.
~~~

The inequality includes equality in the passage test and uses no rounding assumption on $\sigma m$.

## 3. Fourier rows and the size of the constant term

Use the finite Fourier expansions $f(t)=\sum_{|h|\le K}d_1(h)\chi(ht)$ and $1-f(t)=\sum_{|h|\le K}d_0(h)\chi(ht)$. Thus $d_0(h)=\mathbf1_{h=0}-d_1(h)$. Let $\mathcal U$ be the binary vectors on $Q$ with at least $k$ ones. Multiplying the success and failure probabilities for each vector and summing gives the exact expansion

~~~math
W_b(x)=\sum_h\alpha_h \chi(x\,\xi_b(h)),
~~~

~~~math
\xi_b(h)=\sum_{i\in Q}h_i b^i,
~~~

~~~math
\alpha_h=\sum_{w\in\mathcal U}\prod_{i\in Q}d_{w_i}(h_i).
~~~

Each coordinate occurs just once in each product. This multilinearity keeps every integer row $h$ in $[-K,K]^Q$. Applying the triangle inequality and summing over all binary vectors bounds $\sum_h|\alpha_h|$ by $(\|d_0\|_1+\|d_1\|_1)^m$. Each coefficient of a nonnegative function has modulus at most its mean. The means here sum to one, giving the stronger estimate

~~~math
\|\alpha\|_1\le(2K+1)^m\le(6K)^N.
~~~

Combining equal frequencies cannot increase this bound. For $b>K$ a nonzero row with *lowest* occupied index $\ell$ gives $\xi_b(h)/b^\ell\equiv h_\ell\pmod b$, which is nonzero modulo $b$. Thus $|\xi_b(h)|\ge b^s\ge H^s$ throughout the shell once $H>K$. Uniqueness at zero suffices, without injectivity at all frequencies.

At $h=0$ the two factors are $\tilde p$ and $1-\tilde p$. Hence the constant term is exactly

~~~math
a=\alpha_0=\Pr\{\mathrm{Bin}(m,\tilde p)\ge k\}.
~~~

This is an algebraic coefficient. Its comparison with the $\mu$-expectation comes in §5. For large $N$ we have $0<k<m$. Set $q=k/m$. The binomial law with parameter $q$ has a mode at $k$, since the ratio of mass at $r+1$ to mass at $r$ is $(m-r)k/((r+1)(m-k))$, above one for $r<k$ and below one thereafter. Its mass at $k$ is at least $1/(m+1)$. Changing the parameter to $\tilde p$ multiplies that mass by $\exp(-mD(q\Vert\tilde p))$. Therefore

~~~math
a\ge\frac{\exp(-mD(q\Vert\tilde p))}{m+1}.
~~~

Since $\tau\le q<\tau+1/m$ and $m/N\to1-\delta$, the negative logarithm of this lower bound divided by $N$ tends to $(1-\delta)D(\tau\Vert\tilde p)<\lambda'$. In particular $a\ge e^{-\lambda'N}$ eventually. This calculation includes both the ceiling and the change of length.

## 4. Counting near cancellations

Take $H\ge4K+2$, $1\le s<N$, and $b,c$ integers in $[H,2H)$. Put $L=H^{s-1}$. Call $(b,c)$ **near** if two nonzero rows $h,l$ as in §3 satisfy

~~~math
|\xi_b(h)+\xi_c(l)|<L.
~~~

All diagonals are near by taking $l=-h\ne0$. If $h=0$ and $l\ne0$, the modulus is at least $c^s$. If $l=0$ and $h\ne0$, it is at least $b^s$. Both are at least $H^s>L$. The two zero rows together produce the term $a^2$. Thus for a **far** pair every row pair other than $(0,0)$ gives modulus at least $L$, including equality.

Let $i,j$ be the highest occupied indices of a near witness. The lower powers in the first row have total modulus bounded by $K(b^i-b^s)/(b-1)$, zero if $i=s$. The second has the corresponding bound with $c,j$, including $j=s$. Since $L\le(b^i+c^j)/(2H)$, adding the residual and the two tails gives

~~~math
|h_i b^i+l_j c^j|\le\frac{2K}{H-1}(b^i+c^j).
~~~

The multiplier is below $1/2$. Equal leading signs would give at least $b^i+c^j$, so the signs are opposite. With $u=|h_i|$, $v=|l_j|$ in $[1,K]$, put $X=u b^i$, $Y=v c^j$ and $\theta=2K/(H-1)$. Then

~~~math
|X-Y|\le\theta(b^i+c^j)\le\theta(X+Y).
~~~

Consequently $Y/X$ lies between $(1-\theta)/(1+\theta)$ and its reciprocal. For $0\le t\le\theta<1/2$, the derivative of $\log((1+t)/(1-t))$ is $2/(1-t^2)\le8/3$. For fixed $b,i,j,u,v$ this gives

~~~math
\left|\log c-\frac{i\log b+\log(u/v)}{j}\right|
\le\frac{8\theta}{3j}.
~~~

The interval has length at most $32K/(3j(H-1))$. Its center alone depends on $i$. Two shell integers separated by $d$ have logarithms separated by at least $d/(2H)$ by the mean value theorem. Thus the number of possible $c$ is at most

~~~math
1+\frac{64KH}{3j(H-1)}\le1+\frac{26K}{j}
~~~

since $H\ge6$. Summing over $m^2$ index pairs and $K^2$ leading magnitudes gives at most $C_K m^2\le C_K N^2$ near partners per $b$, where $C_K=(1+26K)K^2$. There is no sum over lower coefficients in this count.

Distinct bases in this half-open shell cannot satisfy $b^i=c^j$. After reducing $i,j$ by their gcd, prime factorizations would make the two bases distinct positive powers of one integer, with the larger at least twice the smaller. Exact **weighted** coincidences do occur, for instance $9\cdot40^2=4\cdot60^2$. Lower terms and small nonzero residuals are covered by the same count.

## 5. Two Fourier estimates and one variance argument

For the rest of the proof it suffices that

~~~math
(6K)^{2N}T(L)\le E_N,\qquad E_N=e^{-4\lambda N}.
~~~

**Polynomial estimate for Theorem 1.** With the polynomial hypothesis the left side is at most

~~~math
C\exp(2N\log(6K)-\beta(s-1)\log H).
~~~

Since $\log H\ge\lambda N$ and $s\to\infty$, this is eventually at most $E_N$. This proof also works with the original $s=\lfloor\log N\rfloor$ since $s\le\delta N$ eventually, the passage argument is unchanged and $m/N\to1$ still gives the strict binomial slack. The polynomial result is independent of the next estimate.

**Estimate for Theorem 2.** Use $s=\lfloor\delta N\rfloor$ throughout. Then $(\log L)/N^2\to\delta\lambda$ since $\log H=\lambda N+o(1)$. For $N\ge4/\delta$ we have $s-1\ge\delta N/2$ and

~~~math
\log L\ge\frac{\delta\lambda}{2}N^2.
~~~

Let $C_*=2\log(6K)+4\lambda$. After fixing all test parameters, choose one constant $A$ with $A\sqrt{\delta\lambda}>C_*$. Then $A\sqrt{\log L}>C_* N$ for all sufficiently large $N$. For an explicit sufficient choice using just the displayed lower bound, take $A>C_*\sqrt{2/(\delta\lambda)}$. As $L\to\infty$ the hypothesis applies past $L_A$ for this **one** $A$, uniformly over all shell bases and rows. This proves the required inequality. A different test may require a different $A$.

**Moments.** All expectations below are over $x$ with law $\mu$. Integrate the finite expansions. By §§3–4 the error from all row terms except the zero row or zero pair is bounded by $\|\alpha\|_1 T(L)$ for a single base and $\|\alpha\|_1^2 T(L)$ for a far pair. In particular

~~~math
|\mathbb E W_b-a|\le E_N,
~~~

~~~math
|\mathbb E(W_b W_c)-a^2|\le E_N
~~~

where the second inequality is for far pairs only. Since $a,\mathbb E W_b,\mathbb E W_c\in[0,1]$, replacing $a^2$ by the product of the means costs at most $2E_N$. Thus each far covariance has absolute value at most $3E_N$.

Eventually $E_N\le a/4$. Every near pair, including $b=c$, has covariance bounded above by $\mathbb E(W_b W_c)\le\mathbb E W_b\le5a/4$ because $0\le W_b,W_c\le1$. Using $1$ here would lose a factor of $a$. For $S=\sum_{H\le b<2H}W_b$, we have $\mathbb E S\ge3Ha/4$. Summing over ordered pairs gives

~~~math
\mathrm{Var}(S)\le\tfrac54 C_K H N^2 a+3H^2 E_N.
~~~

~~~math
\frac{\mathrm{Var}(S)}{(\mathbb E S)^2}
\le\frac{20C_K N^2}{9Ha}+\frac{16E_N}{3a^2}.
~~~

These terms are summable in $N$ since $1/(Ha)\le e^{-(\lambda-\lambda')N}$ and $E_N/a^2\le e^{-(4\lambda-2\lambda')N}$. If $S<Ha/2$, its deviation from the mean is at least one third of that mean. Chebyshev bounds the probability by nine times the displayed ratio. The first Borel–Cantelli lemma gives $S\ge Ha/2$ eventually almost surely, without independence between lengths.

If every base in the shell passed star discrepancy, §2 would give $S\le He^{-2\lambda N}<Ha/2$ eventually. Thus almost surely for all sufficiently large $N$ a shell base fails strictly. It follows that $B_{\rm star}<2H\le4e^{\lambda N}$, and the limsup for each range is at most $\lambda$.

**One full-measure set.** Intersect these Borel events over rational $r\in(0,1)$ and rational $\lambda>I(r)$. For real $\epsilon$ and any $t>I(\epsilon)$ choose an interior $p$ with $D(p+\epsilon\Vert p)<t$. By continuity the same $p$ works at some rational $r>\epsilon$ sufficiently close, still with $p+r<1$. Pick rational $\lambda$ between $I(r)$ and $t$. On the intersection, passage at tolerance $\epsilon$ implies passage at $r$, so the limsup at $\epsilon$ is at most $\lambda<t$. Letting $t$ decrease to $I(\epsilon)$ proves both theorems, with no intersection over uncountably many parameters.

## 6. Where the weaker variants first fail

The first unsupported implication for either variant below is the deduction of $(6K)^{2N}T(L)\le e^{-4\lambda N}$ in §5. The examples show failure of this estimate for actual Fourier tails. They make no counterclaim about the almost-sure conclusion.

* For $1\le s=O(\log N)$, $\sqrt{\log L}=O(\sqrt{N\log N})=o(N)$. No fixed $A$ converts the stated square-root bound alone into the required exponential estimate. The hypothesis gives no onset uniform in a growing $A=A_N$.
* With a fixed fraction cut and just **one** given decay constant $A$, the test works if $A\sqrt{\delta\lambda}>C_*$. For $A\sqrt{\delta\lambda}<2\log(6K)$ the permitted envelope cannot even cover the squared coefficient bound. The condition sufficient for one fixed pair $(\epsilon,\lambda)$ need not be available as $\lambda$ decreases to $I(\epsilon)$. These thresholds concern the chosen majorization, with no claim of optimality.

**Witnesses.** For $j\ge2$ put $M_j=2^{j^4}$. For $r=2,3$ consider the circle density

~~~math
1+2\sum_{j\ge2}2^{-j^r}\cos(2\pi M_j x).
~~~

The series converges uniformly and defines a positive probability density since $2\sum_{j\ge2}2^{-j^2}<1$ and every cosine integrates to zero. Orthogonality gives the exact tail $T(L)=2^{-j^r}$ for the least $j\ge2$ with $M_j\ge L$. As $L\to\infty$, $j\sim(\log_2 L)^{1/4}$.

For $r=3$, $-\log T(L)$ has order $(\log L)^{3/4}$, which satisfies Theorem 2 but is $o(N)$ at any logarithmic cut. For $r=2$ the bound holds with $A=\sqrt{\log 2}$, and $(-\log T(L))/\sqrt{\log L}\to A$. At $\lambda=\log 2$, $\delta=1/4$ the resulting exponent per $N$ tends to $(\log 2)/2$, too small even for $K=1$ in the stated coefficient budget.

**A slower decay that still works with a logarithmic cut.** Replace $2^{-j^r}$ by $2^{-256j^4/\log_2(j^4)}$. These coefficients are at most $2^{-j^2}$, yet along $M_j$ they exceed every prescribed polynomial decay bound eventually. The function $z/\log_2 z$ increases for $z\ge16$. With $z=\log_2 L\ge16$ the tail is therefore at most $2^{-256z/\log_2 z}$. For $H=2^N$ and $s=\lfloor\log_2 N\rfloor$, $z=N(s-1)$ and $256z/\log_2 z\sim256N$. This covers the concrete test below. Even $s=\lfloor\log N\rfloor$ gives asymptotic coefficient $256\log 2>116$. Thus polynomial decay is sufficient, and claiming it is necessary would go beyond the negative control.

## 7. Dependencies and scope

| Nearest repository work | Role here |
|---|---|
| [Phase 93 Frontier §§1–2](../../../phase93/Frontier/README.md) | Same sampling, range order and entropy infimum. The squeeze in §5 uses only continuity at one interior trial point. |
| [GF-663 §§2–4](../../../phase93/Resonance/README.md) | Rebuilds the tapered test, modal mass bound, Theorem 3.1 leading-power count and §4 covariance argument. The count permits a small residual, and the near count includes all diagonals. |
| [GF-663 §5.2, Theorem 5.3](../../../phase93/Resonance/README.md) | The old logarithmic cut and decay-dependent exponential cutoff suffice under polynomial decay. Theorem 1 preserves that result. Theorem 2 uses a fixed fraction and $H^{s-1}$, with the full passage slack charged in §2. |
| [GF-663 Proposition 5.4](../../../phase93/Resonance/README.md) | Addresses lower estimates and the small-base obstruction. Neither a small-base tail bound nor a lower-rate theorem enters this upper proof. |
| [GF-665 curved images](../../../phase93/Images/Decay.md) | A source of examples for Theorem 1. No curvature hypothesis or external decay theorem is used here. |

These are comparisons with the local proofs, without a priority claim. The upper rate alone supplies no lower rate, shrinking or moving tolerance theorem, effective onset, computable selector or assertion for any particular named constant. The fixed $N$ counts orbit samples. In the shell, $\log_2(b^{N-1})$ has order $N^2$, so even the scale of a length-$N$ radix cylinder differs from $N$ binary input bits. No uniform precision bound near interval endpoints is asserted. Cross-model review is not independent human peer review.

## 8. Finite certificate and replay

[verify.py](verify.py) and [expected.txt](expected.txt) certify the following finite calculations only. The limit statements above are paper proofs.

* The parameter test uses $p=3/8$, $\epsilon=1/16$, $\rho=1/72$, $\tilde p=1/3$, $\tau=2/3$, $\sigma=1/12$, $\delta=1/4$, $\eta=2^{-48}$ and $K=36\cdot2^{48}$. Here $D(\tau\Vert\tilde p)=(\log 2)/3<\lambda'=\log(3/2)<\lambda=\log 2$. At nine lengths between 12 and 127 the verifier checks the exact modal lower bound against $(2/3)^N$ and the binomial leakage against $4^{-N}$ using twelfth powers. At $N=5$ the actual tail $1/9$ falls below $(2/3)^5$.
* For the decay comparisons $2^{114}<(6K)^2\,2^4<2^{116}$. At $N=2^{20},2^{24}$ the verifier uses the exact integer $z=N(s-1)$ and brackets the first $j$ with $j^4\ge z$. It compares $j^2,j^3$ with the costs at the two cuts, tests $A=384$ using $1/2<\log 2<1$, and checks $L^{-8}$ and the subpolynomial comparison in §6. The code stores their integer exponents and needs no numerical logarithm evaluation.
* For the tensor identities the small test polynomials are $|\sum_{r=0}^K \chi(rt)|^2/(3(K+1))$ with $K=1,2$. They lie in $[0,1]$ and have mean $1/3$. They test §3 separately from the large taper degree. Direct summation over success patterns and multiplication of the success-count polynomials agree on all coefficients. Exact norms and constant terms are recorded in the transcript.
* In each of five shells a direct scan of every ordered pair of rows, including zero rows, is compared with sorted searches on nonzero frequencies. The code checks signs, the leading inequality, the per-tuple count and total partner count. At $H=449$ the bound $C_K N^2=432$ is smaller than the shell. Controls include $11^3-6^4=35<36$, $9\cdot40^2=4\cdot60^2$, a residual of exactly $-10$ excluded at $L=10$, the excluded endpoint $8^4=16^3$, and $2\cdot2^2-2^3=0$ at $b=K=2$.
* At $H=10$ the density $1+\cos(2\pi x)$ gives an exact variance calculation. For $(17,12)$ the zero-frequency product coefficient is $a^2$, but $17^2-2\cdot12^2=1$ contributes to the shifted coefficients and the covariance is nonzero. This checks the need to count more than exact resonances. The verifier also rejects corruptions of the source constraints, a mass, a partner set, witnesses and a transcript byte.

From this directory run the two standalone modes. Both must exit zero with empty stderr and stdout byte-identical to the LF transcript. An optional transcript path checks the bytes before output.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

For an isolated replay run the following in Python from the same directory. It gives each mode a fresh working directory containing only the verifier for the positive run, then checks that a changed last byte is rejected.

~~~python
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import mkdtemp

expected = Path("expected.txt").read_bytes()
for mode in ([], ["-O"]):
    work = Path(mkdtemp(dir="."))
    script = work / "verify.py"
    ref = work / "copy.txt"
    try:
        script.write_bytes(Path("verify.py").read_bytes())
        cmd = [executable, "-I", "-B", *mode, "verify.py"]
        result = run(cmd, cwd=work, capture_output=True)
        if (result.returncode, result.stdout, result.stderr) != (0, expected, b""):
            raise RuntimeError(result)
        ref.write_bytes(expected[:-1] + b"!")
        bad = run(cmd + ["copy.txt"], cwd=work, capture_output=True)
        if not bad.returncode or bad.stdout or b"transcript mismatch" not in bad.stderr:
            raise RuntimeError(bad)
        print(cmd[1:], len(expected), "bytes matched, corruption rejected")
    finally:
        ref.unlink(missing_ok=True)
        script.unlink(missing_ok=True)
        work.rmdir()
~~~
