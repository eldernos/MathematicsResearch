# Phase 29 Stage 0.2 — Priority audit of \(E^*(4)\) (GF-69 A1)

**Verdict: SURVIVES. Critical: 0. Major: 0. Minor: 0.**

The dyadic-scale simple nonnormality of \(E^*(4)\) survives an independent reconstruction of every step from Tao–Teräväinen, Theorem 3.1(ii), through the carry transfer. Its evidence label remains **External input (unrefereed preprint `arXiv:2512.01739v2`)**. The all-prefix bound is a separate paper proof from repaired GF-65 E3.1 and is kept separate below. **Cross-model review is not independent human peer review.** This note does not change any status in `BC-01`–`BC-50`.

**Phase 30 mathematical erratum.** In the scale comparison below, $\exp(c\sqrt{\log\log X})$ is smaller than $(\log X)^{c'}$ eventually for fixed $c,c'>0$. The application uses $\mathcal L=(\log\log X)^A$; the weaker exponential estimate dominates the required powers of $\log\log X$. The final digit-frequency conclusion is a bound on the limsup on good exponents. The Phase 30 reconstruction gives the details and preserves the original review verdict above as a historical record. [Corrected scale argument](../../phase30/arithmetic-applications.md)

Sources read in full for A1: [Phase 28 A1–A2](../../phase28/lambert-intrinsic-classifications.md), the A1 block of [`scripts/phase28_lambert_intrinsic.py`](../../../scripts/phase28_lambert_intrinsic.py), [Track A review, §A1](../../phase28/reviews/track-a-review.md), and [GF-65 E3.1–E3.2](../../phase27/lambert-frontier-continuation.md). The carry and triple-sieve inputs were checked against [GF-41 Theorem 4.1](../../phase25/e4-carry-correlations.md) and [GF-51 Theorem C3.1](../../phase26/mesoscopic-carry-correlations.md). The external text checked here is the HTML of `arXiv:2512.01739v2`: Theorem 3.1, Remark 3.2, and §4.1 (displays (4.8)–(4.9) and the three prime-sum ranges). Published comparison texts: Matomäki–Radziwiłł–Tao, *Algebra Number Theory* 9 (2015), Theorem 1.6, displays (1.10)–(1.11); Tao–Teräväinen, *Algebra Number Theory* 13 (2019), Corollaries 1.8 and 1.13 and Remark 1.11 (`arXiv:1809.02518`).

## What was tested, and what produced no finding

The reconstruction below closes each required estimate. No step needs a corrected constant, a missing union bound, or a weakened conclusion. In particular:

- The quantity \(M\) in (3.3) is the squared pretentious distance. On \(L_0^{-1/3}\le|\theta|\le\pi\) one has \(M\gg L_0^{1/3}\), and \(\exp(M)\) dominates every fixed power of \(L_0\).
- Display (4.9) of the preprint writes \(M\gg\log_2 X\) in every \(t\)-range. The small-\(|t|\) calculation printed there yields only \(M\gg R^{-2}\log_2 X\), and with that paper's \(R=\log_2^{1/4} X\) this is \(M\gg\log_2^{1/2} X\). The following equality sign drops the subscript on the logarithm. A1 does not quote (4.9). It re-estimates the three ranges at the lower cutoff \(|\theta|\ge L_0^{-1/3}\). The slip stays inside the preprint and is not inherited. The estimate does not suffice for the preprint’s printed choice $\mathcal L=(\log X)^{c'}$. For the present application the choice $\mathcal L=(\log\log X)^A$ is sufficient. See the dated erratum above.
- Condition (3.2), the constraint \(g_1(p)=1\) on a short prime interval, belongs only to the equidistributed alternative (i). Alternative (ii) does not assume it. The functions \(n\mapsto e^{\pm i\theta\omega(n)}\) are multiplicative and 1-bounded, and they fail (3.2). A1 correctly invokes (ii) alone.
- The factor \(1/8\) in the digit deficit matches \(|I|=x/2\), prefix length \(2x\), and the inequality \(\lfloor r/2\rfloor\ge(r-1)_+/2\).

## Verbatim hypothesis

Theorem 3.1(ii) of `arXiv:2512.01739v2` says the following. Let \(X\ge 2\), and let \(g_1,g_2:\mathbb N\to\mathbb C\) be 1-bounded multiplicative functions. Let \(1\le\mathcal L\le\log X\), and let \(\delta_N\) be real numbers for \(X^{0.4}\le N\le X\). In the non-pretentious case, \(\delta_N=0\) on that range and

~~~math
\exp\bigl(M(g_1;X^2,\log^{1/125} X)\bigr)\gg\mathcal L,
~~~

where

~~~math
M(g;X,Q)=\inf_{|t|\le X,\,q\le Q,\,\chi\bmod q}
\sum_{p\le X}\frac{1-\mathrm{Re}\bigl(g(p)\overline{\chi(p)}\,p^{-it}\bigr)}{p}.
~~~

For a sufficiently small absolute constant \(c>0\), there is a set \(\mathcal E\subset[\sqrt X,X]\) with

~~~math
\frac1{\log X}\int_{\mathcal E}\frac{dt}{t}\ll\mathcal L^{-c},
~~~

such that for every modulus \(W\le\mathcal L^c\) and all integers \(b,h_1,h_2=O(\mathcal L^c)\) with \(h_1\neq h_2\),

~~~math
\frac{W}{N}\sum_{N<n\le 2N}(g_1(n+h_1)-\delta_N)g_2(n+h_2)\,1_{n\equiv b\pmod W}
\ll\mathcal L^{-c}
~~~

for every \(N\in[\sqrt X,X]\setminus\mathcal E\). One exceptional set serves the whole shift range allowed by \(\mathcal L^c\). The proof obtains that uniformity by a union bound and a smaller absolute \(c\); the \(c\) in the statement already includes it.

## High frequencies

Fix a large parameter \(X\) and write \(L_0=\log\log X\). Apply (ii) to \(g_1(n)=e^{i\theta\omega(n)}\) and \(g_2(n)=e^{-i\theta\omega(n)}\), with \(\delta_N=0\), \(W=1\), and shifts \((h_1,h_2)=(d,0)\). Both functions are multiplicative of modulus one. Their prime values are \(e^{\pm i\theta}\); values at higher prime powers do not enter \(M\).

Choose the absolute \(c>0\) from the theorem first, then a fixed integer \(A>30/c\), and set \(\mathcal L=L_0^A\). For large \(X\) one has \(1\le\mathcal L\le\log X\). The shift allowance \(\mathcal L^c=L_0^{Ac}\) then contains \(0<|d|\le 100 L_0\).

The lower bound \(M\gg L_0^{1/3}\) is uniform for \(L_0^{-1/3}\le|\theta|\le\pi\) and for every character of conductor at most \(\log^{1/125} X\) and every \(|t|\le X^2\).

- If \(\chi\) is non-principal, or if \(\chi\) is principal and \(|t|\ge 2L_0\), §4.1 quotes a Vinogradov–Korobov zero-free region and concludes that the twisted reciprocal-prime sum on \([\exp((\log X)^{3/4}),X]\) is \(O(1)\). The reciprocal mass of that interval is \(\asymp L_0\). Since \(1-\mathrm{Re}\ge 0\), the sum defining \(M\) is \(\gg L_0\).
- If \(\chi\) is principal and \((\log X)^{-1/2}\le|t|<2L_0\), the same section integrates \(y^{it}/(y\log y)\) on \([\exp((\log X)^{1/2}),X^2]\) and obtains \(O(1)\). The reciprocal mass of that interval is \(L_0/2+O(1)\), so again \(M\gg L_0\). The fixed phase \(e^{i\theta}\) factors out of the integral and does not affect the bound.
- If \(\chi\) is principal and \(|t|<(\log X)^{-1/2}\), restrict to \((\log X)^{1/125}<p\le\exp((\log X)^{1/4})\). Every such prime lies beyond the conductor, so the principal character equals \(1\) there. The phase error satisfies \(|t|\log p\ll(\log X)^{-1/4}=o(L_0^{-1/3})\). Thus \(|t|\log p\le|\theta|/2\) throughout the arc \(|\theta|\ge L_0^{-1/3}\), for large \(X\). On \([-\pi,\pi]\) one has \(1-\cos\phi\ge 2\phi^2/\pi^2\), so the perturbed deficit is \(\gg\theta^2\). The reciprocal mass of this prime interval is \((1/4)L_0-\log L_0+O(1)\gg L_0\). Hence \(M\gg\theta^2 L_0\ge L_0^{1/3}\).

In all three ranges \(\exp(M)\ge\exp(\kappa L_0^{1/3})\) for some \(\kappa>0\), which is \(\gg L_0^A\). Hypothesis (3.3) holds for every frequency on the arc. On the complement of the exceptional set, every correlation with \(0<|d|\le 100 L_0\) is \(O(L_0^{-Ac})\).

## Mesh, Lipschitz constant, and passage to dyadic exponents

The arc \(L_0^{-1/3}\le|\theta|\le\pi\) has length \(O(1)\). A mesh of spacing \(L_0^{-10}\) has \(O(L_0^{10})\) points. Each point has its own exceptional set of logarithmic measure \(O(\log X\cdot L_0^{-Ac})\). The union \(\mathcal E_*\) has logarithmic measure

~~~math
\int_{\mathcal E_*}\frac{dt}{t}=O\bigl(\log X\cdot L_0^{10-Ac}\bigr).
~~~

No further union over shifts is required. The normalized correlation in \(\theta\) has Lipschitz constant \(O(L_0)\), because the mean of \(|\omega(n+d)-\omega(n)|\) on \((y,2y]\) is at most the sum of the two means of \(\omega\), each \(\log\log(2y)+O(1)=O(L_0)\), uniformly for \(d\le 100 L_0\). Mesh interpolation therefore costs \(O(L_0^{-9})\).

Moving the starting point from \(y\) to \(y'\) changes a bounded average by \(O(|\log(y'/y)|+1/y)\). For each dyadic \(y_0\in[\sqrt X,X]\), take a one-sided logarithmic interval of length \(L_0^{-5}\) that abuts \(y_0\) and remains inside \([\sqrt X,X]\). These intervals are disjoint: dyadic points are separated by \(\log 2\), and \(L_0^{-5}\to 0\). If the interval meets the complement of \(\mathcal E_*\), every high-frequency correlation at \(y_0\) is \(O(L_0^{-5})\). The number of dyadic points whose interval lies entirely in \(\mathcal E_*\) is \(O(\log X\cdot L_0^{15-Ac})\). The choice \(Ac>30\) makes this \(o(\log X)\).

Apply the same count on the exponent bands \((J/2,J]\), \((J/4,J/2]\), and so on, with the theorem's parameter equal to \(2^{J}\), \(2^{J/2}\), and so on. In the band of length \(J/2\) the bad proportion is \(O((\log J)^{15-Ac})\). The bad counting function up to \(J\) is dominated by the last band, so it is \(o(J)\). The good exponents therefore have natural density one.

**Dyadic exponents and digit positions.** Natural density one is a property of the exponents \(j\). The corresponding prefix lengths are \(N_j=2^{j+1}\). The set of those integers has asymptotic density zero, and it has logarithmic density zero because \(\sum_j 2^{-j}\) converges. Simple nonnormality is a statement about the sequential limit of \(f_{1,N}\). A fixed deficit along \(N_j\) for infinitely many good \(j\) already forces the limit away from \(1/2\). Density one among the exponents is the stronger statement proved by the band decomposition. It is silent about a density-one set of positions \(N\). Logarithmic density zero for a set of real scales, or for a set of integers, does not by itself produce even one good power of two: the powers of two are invisible to logarithmic density, and a cap of logarithmic length \(o(1)\) about each of them can still have logarithmic Banach density zero.

## Low frequencies, CRT, and the Gaussian sum

On \(|\theta|\le L_0^{-1/3}\) set \(z=X^{1/L_0^2}\). Then \(\log\log z=L_0-2\log L_0\), so the omitted reciprocal-prime mass is \(O(\log L_0)\). Replacing \(\omega\) by the count of prime factors at most \(z\) changes the normalized characteristic function by \(O(|\theta|\log L_0)\). Integrating over the arc costs \(O(L_0^{-2/3}\log L_0)\). A prime divisor of the shift cancels exactly in \(\omega(n+d)-\omega(n)\), and every prime divisor of an integer \(d\le 100 L_0\) is at most \(z\) for large \(X\). The floor-function discrepancy of one omitted prime is \(O(1)\) per prime. Over \(\pi(2y+d)\) primes the normalized discrepancy is \(O(1/\log y)\). Integrated over an arc of length \(L_0^{-1/3}\) this is \(O(L_0^{-1/3}/\log X)\), which is absorbed in \(O(L_0^{-2/3}\log L_0)\).

The truncated mean agrees with the independent CRT product up to \(O(L_0^{-B})\) for every fixed \(B\). Expand \(\prod(1+u_p)\) through degree \(r-1\) with \(r=\lceil 10 L_0\rceil\), in a fixed prime order. Each unexpanded factor has modulus at most one, so the remainder is at most the degree-\(r\) elementary symmetric sum in \(|u_p|\). On this arc \(2(1-\cos\theta)\le|\theta|\), and

~~~math
\frac{\bigl(2|\theta|\sum_{p\le z}1/p\bigr)^r}{r!}
\le\Bigl(\frac{e}{5}L_0^{-1/3}\Bigr)^{10 L_0}
=\exp\bigl(-(10/3)L_0\log L_0+O(L_0)\bigr),
~~~

which is smaller than every fixed power of \(L_0^{-1}\). For a squarefree modulus formed by at most \(r\) primes at most \(z\), the progression count on \((y,2y]\) differs from its main term by \(O(1)\). There are at most \((2z)^r=X^{O(1/L_0)}=X^{o(1)}\) such moduli, and \(y\ge\sqrt X\), so the normalized counting error is \(X^{-1/2+o(1)}\).

The independent characteristic function is \(\prod_{p\le z,\,p\nmid d}(1-2(1-\cos\theta)/p)\). Its logarithm equals \(-L_0\theta^2+O(\theta^2\log L_0+L_0\theta^4)\). Both error terms are \(O(L_0^{-1/3})\) uniformly on the arc, and a Gaussian envelope \(e^{-c L_0\theta^2}\) integrates them to \(O(L_0^{-3/2}\log L_0)\). Extending the Gaussian integral to the line costs a superpolynomially small tail. Fourier inversion therefore gives, uniformly in the integer \(h\) and in \(0<|d|\le 100 L_0\), on every good dyadic scale,

~~~math
\frac{\#\{y<n\le 2y:\omega(n+d)-\omega(n)=h\}}{y}
=\frac{e^{-h^2/(4L_0)}}{2\sqrt{\pi L_0}}+O(L_0^{-2/3}\log L_0).
~~~

The variance shift from \(L_0\) to \(\log\log(2y)=L_0+O(1)\) changes each such probability by \(O(L_0^{-3/2})\). For \(1\le d\le\lfloor\sqrt L\rfloor\) one has \(h=2d\) and, eventually, \(d\le 100 L_0\). The main term is \(\asymp L^{-1/2}\) throughout this range, so it dominates the inversion error. Summing the errors produces \(O(L^{1/2-2/3}\log L)=O(L^{-1/6}\log L)\), which tends to \(0\). The sum of the main terms is the Riemann sum for

~~~math
c_*=\frac1{2\sqrt\pi}\int_0^1 e^{-u^2}\,du,
~~~

with mesh \(L^{-1/2}\). The integral of the Gaussian frequency tail past \(C L^{-1/2}\) is \(O(e^{-c C^2} L^{-1/2})\) uniformly in the shift; after multiplication by \(\sqrt L\) it is \(O(e^{-c C^2})\) and tends to \(0\) with \(C\). Thus, along the good exponents,

~~~math
\frac1{|I|}\sum_{1\le d\le\sqrt L}\#\{n\in I:\omega(n+d)-\omega(n)=2d\}\longrightarrow c_*.
~~~

## The constant \(c_*\)

Two separate in-memory runs of `python -B` (standard-library `Fraction` and `math.isqrt` only, no float literals, no files written) enclose the constant by Machin's formula \(\pi/4=4\arctan(1/5)-\arctan(1/239)\) and the alternating series for \(\int_0^1 e^{-u^2}\,du\). Both runs give

~~~math
c_*\in[0.210675198237,\,0.210675198238]\subset[0.210675,\,0.210676].
~~~

The elementary comparison is strict. \(\int_0^1(1-u^2)\,du=2/3\), the integrand \(e^{-u^2}-(1-u^2)\) is positive on \((0,1]\), and the same enclosure gives \(\sqrt\pi<2\). Hence \(c_*>(1/4)\cdot(2/3)=1/6\). The six-decimal bracket printed by `scripts/phase28_lambert_intrinsic.py` matches this enclosure.

## From collisions to digits

Let \(Y(n)\) be the number of successful shifts \(1\le d\le\lfloor\sqrt L\rfloor\). GF-51 C3.1 supplies an absolute constant \(C_{\mathrm{tri}}\) such that each pair \(d<d'\) occurs for at most \(C_{\mathrm{tri}}|I|/L\) integers \(n\in I\). The diagonal of \(\mathbb E[Y^2]\) is at most \(\mathbb E[Y]\). The number of unordered pairs is at most \(L/2\), so the off-diagonal contribution is at most \(C_{\mathrm{tri}}\). Cauchy–Schwarz gives

~~~math
\Pr_I(Y>0)\ge\frac{c_*^2}{c_*+C_{\mathrm{tri}}}-o(1)
~~~

on the good scales. Deleting the top \(\lfloor\sqrt L\rfloor\) sources removes \(o(|I|)\) integers and keeps every counted partner inside \(I\). At a column \(q=2n-\omega(n)\) of arrival multiplicity \(r_q\), the greatest source has no larger partner, so at most \((r_q-1)_+\) counted sources land there. The incoming carry satisfies \(\lfloor r_q/2\rfloor\ge(r_q-1)_+/2\). Summing and applying GF-41 Theorem 4.1(a), whose terminal-carry and \(R^*(N)=N/2+O(\log N)\) errors are \(O(\log N)\), gives, with \(|I|=x/2\) and prefix length \(N=2x\),

~~~math
\limsup_{\substack{x=2^j\to\infty\\ j\ \mathrm{good}}} f_{1,2x}(E^*(4);2)
\le\frac12-\frac{c_*^2}{8(c_*+C_{\mathrm{tri}})}<\frac12.
~~~

Failure of the limit \(f_{1,N}\to 1/2\) is simple nonnormality in base two. The deficit is fixed along this subsequence of prefixes. It is not claimed for every large prefix.

## All-prefix bound, kept separate

**Paper proof + finite certificate. Published textbook sieves only. No preprint input.** Repaired GF-65 E3.1 produces \(\gg N/(\log N)^6\) parameters whose six-source blocks are pairwise disjoint and each contain at least one collision inside \([1,N]\). A column that receives \(s\) of the selected pairs receives at least \(2s\) arrivals and contributes at least \(s\) to \(K^*(N)\). GF-41 Theorem 4.1(a) absorbs \(O(\log N/N)\) and yields an effective \(c>0\) such that, for every sufficiently large \(N\),

~~~math
f_{1,N}(E^*(4);2)\le\frac12-\frac{c}{(\log N)^6}.
~~~

The subtracted term tends to \(0\). The inequality is therefore compatible with \(f_{1,N}\to 1/2\). A vanishing deficit along every prefix does not produce a positive limiting deficit, and this bound alone does not prove simple nonnormality. Its sieve inputs are the 6-dimensional Selberg upper-bound sieve and the fundamental lemma at level \(\theta=1\), as repaired in Audit 5. They are distinct from `arXiv:2512.01739v2`.

## Track B1 — published inputs do not supply E3.2

GF-65 E3.2 reduces simple nonnormality to one ordinary lower bound: along a single sequence of intervals \(I_j=(x_j/2,x_j]\),

~~~math
\liminf_{j\to\infty}\frac1{|I_j|}\sum_{1\le d\le\sqrt{L_j}}
w_d\,\#\{n\in I_j:\omega(n+d)-\omega(n)=2d\}\ge c_0>0,
~~~

with \(L_j=\log\log x_j\) and bounded nonnegative weights. Unit weights and the Gaussian computation above would give \(c_0=c_*\), once high frequencies are negligible in the ordinary mean. None of the following published theorems supplies that ordinary, shift-uniform, frequency-uniform bound.

**Logarithmic two-point cancellation.** Tao, *Forum of Mathematics, Pi* (2016), proves that for each fixed \(h\neq 0\) the logarithmic correlation of \(\lambda(n)\lambda(n+h)\) tends to \(0\). Teräväinen, *Forum of Mathematics, Sigma* (2018), and Tao–Teräväinen, *Duke Mathematical Journal* (2019), give the corresponding logarithmic structure theorems for bounded multiplicative functions. E3.2 asks for an ordinary mean on a specific interval \((x/2,x]\). The block sequence that equals \((-1)^j\) on \((2^j,2^{j+1}]\) has signed logarithmic means tending to \(0\), because each block has reciprocal mass \(\log 2+O(2^{-j})\), while every ordinary dyadic mean has absolute value \(1\). A logarithmic theorem does not constrain those ordinary means. The shifts in E3.2 also grow like \(\sqrt{\log\log x}\); the published logarithmic theorems fix the shift before the limit.

**Ordinary means outside a logarithmically thin set of integers.** Tao–Teräväinen, *Algebra Number Theory* 13 (2019), Corollary 1.13, gives ordinary two-point cancellation for a non-pretentious 1-bounded factor: for each fixed pair of shifts and each fixed \(\varepsilon>0\), the correlation is at most \(\varepsilon\) off a set of logarithmic Banach density zero, and a diagonal argument produces one logarithmic-density-zero set outside which the correlation tends to \(0\) for every fixed integer shift. Remark 1.11 of that paper records that an asymptotic-density-zero exceptional set is not known, and that such a set would remove exceptional scales entirely. The exceptional set depends on a fixed \(\varepsilon\) and on a fixed function. It does not provide a rate uniform down to frequencies \(|\theta|=(\log\log X)^{-1/3}\), where the function \(e^{i\theta\omega}\) changes with \(X\) and the pretentious distance tends to infinity arbitrarily slowly. Diagonalization over a countable family of fixed shifts does not sum \(\sqrt{\log\log X}\) error terms. As recorded above, logarithmic Banach density zero still permits a shrinking bad cap about every power of two, so the corollary does not deliver a natural-density-one set of dyadic exponents.

**Shift-averaged ordinary cancellation with a weak rate.** Matomäki–Radziwiłł–Tao, *Algebra Number Theory* 9 (2015), Theorem 1.6, display (1.11), bounds the sum over \(h\le H\) of an absolute ordinary correlation by

~~~math
\Bigl(\exp(-M/80)+\frac{\log\log H}{\log H}+\frac1{\log^{1/3000} X}\Bigr)HX.
~~~

For \(H=\sqrt{\log\log X}\) the factor \((\log\log H)/\log H\) tends to \(0\), and a difference of long endpoint sums localizes the estimate to a dyadic interval. The resulting bound on \(\sum_{d\le H}|\phi_d(\theta)|\) is still of size \(H(\log\log H)/\log H\), which tends to infinity. Integrated over a bulk arc of length \(O(1)\) it tends to infinity. Integrated over an arc of width \(O(1/H)\) it is \(o(1)\). That saves the parity neighborhood and does not save the bulk. Cauchy–Schwarz in the source, followed by Parseval over the circle, returns the sum of the squared weights plus the off-diagonal weights of those pairs of shifts that induce the same phase. For unit weights and a diagonal phase set the square root is at least \(\sqrt H\), which tends to infinity even when every off-diagonal collision indicator vanishes. The Dirichlet kernel stays entangled with the shifted phases, so the absolute-value bound cannot be passed inside the frequency integral. This is the same norm loss described in Phase 28 A1, confirmed here against display (1.11) rather than against a logarithmic substitute.

**One-point short-interval theorems.** Matomäki–Radziwiłł, *Annals of Mathematics* (2016), controls short-interval means of one multiplicative function. The 2019 Fourier-uniformity theorem of Matomäki–Radziwiłł–Tao controls short-interval exponential sums of one multiplicative function for almost every starting point. Neither average equals \(\#\{n:\omega(n+d)-\omega(n)=2d\}\).

The missing ingredient is quantitative and ordinary at once: inside every window \([\sqrt X,X]\), an exceptional set of logarithmic measure \(O(\log X\cdot\mathcal L^{-c})\), a saving \(\mathcal L^{-c}\) uniform for \(L_0^{-1/3}\le|\theta|\le\pi\) and for all shifts \(0<|d|\le\mathcal L^c\), with \(\mathcal L\) a sufficiently large fixed power of \(L_0\). Theorem 3.1(ii) is the statement that provides it. No theorem on the published list above does. Pilatte's power-saving logarithmic Chowla bound (`arXiv:2310.19357`) is itself a preprint, and the 2026 argument uses it as a method; it is outside the published-input question.

## Self-contained deduction

**Theorem (dyadic simple nonnormality of \(E^*(4)\)).** Assume Theorem 3.1(ii) of `arXiv:2512.01739v2` in the form quoted above, GF-51 C3.1, and GF-41 Theorem 4.1(a). Let \(E^*(4)=\sum_{m\ge 1}2^{\omega(m)}4^{-m}\) and \(q(n)=2n-\omega(n)\). There is a natural-density-one set of positive integers \(j\) such that, with \(x=2^j\), \(I=(x/2,x]\) and \(L=\log\log x\),

~~~math
\frac1{|I|}\sum_{1\le d\le\sqrt L}\#\{n\in I:\omega(n+d)-\omega(n)=2d\}\longrightarrow c_*,
~~~

and

~~~math
\limsup_{j\,\mathrm{good}} f_{1,2x}(E^*(4);2)
\le\frac12-\frac{c_*^2}{8(c_*+C_{\mathrm{tri}})}<\frac12.
~~~

Hence \(E^*(4)\) is simply nonnormal in base two. **External input (unrefereed preprint).**

*Proof.* Let \(L_0=\log\log X\) and \(\mathcal L=L_0^A\) with \(A\) large enough that \(Ac>30\). The three prime-sum ranges of §4.1, with the small-\(|t|\) deficit compared at scale \(L_0^{-1/3}\) rather than at the paper's \(R^{-1}\), give \(M(e^{i\theta\omega};X^2,\log^{1/125} X)\gg L_0^{1/3}\) uniformly for \(L_0^{-1/3}\le|\theta|\le\pi\). Hypothesis (3.3) holds. A mesh of spacing \(L_0^{-10}\), the Lipschitz constant \(O(L_0)\), and disjoint logarithmic neighborhoods of length \(L_0^{-5}\) convert the union of the exceptional sets into \(o(\log X)\) bad dyadic points in \([\sqrt X,X]\). Summing dyadic exponent bands yields natural density one.

On the complementary frequencies \(|\theta|\le L_0^{-1/3}\), truncate prime factors at \(z=X^{1/L_0^2}\), expand the Euler product to degree \(\lceil 10 L_0\rceil\), and compare with the CRT model. The characteristic function is \(e^{-L_0\theta^2}\) up to an error whose Gaussian integral is \(O(L_0^{-2/3}\log L_0)\), uniformly in the shift and in the target integer. Inversion produces the local probability \(e^{-h^2/(4L_0)}/(2\sqrt{\pi L_0})\) with that error. Summing \(h=2d\) for \(1\le d\le\sqrt L\) produces \(c_*\) with error \(O(L^{-1/6}\log L)\). The constant lies in \([0.210675,0.210676]\) and is strictly larger than \(1/6\).

Let \(Y\) count the successful positive shifts. C3.1 gives \(\mathbb E[Y^2]\le\mathbb E[Y]+C_{\mathrm{tri}}\). Cauchy–Schwarz gives a positive lower density of sources that have a partner. The largest source at each column is uncounted, the carry is at least half the remaining multiplicity, and \(|I|/(2\cdot 2x)=1/8\). Theorem 4.1(a) transfers the resulting carry sum into the displayed digit deficit. The limsup of \(f_{1,N}\) is therefore strictly below \(1/2\) along the good prefixes \(N=2x\). \(\square\)

## Lean 4 hypothesis for Track D

The block below is a formalization target. It is not a kernel certificate. `arXiv:2512.01739v2` remains outside the statement: its consequence is the hypothesis `AveragedCollision`. The existing kernel predicate is the frequency limit in `NormalityChecker.SimpleNormalityKernel.digitFreq`; `SimplyNormalIn` is the ordinary name for that limit holding for every digit.

```lean
import Mathlib.NumberTheory.ArithmeticFunction
import NormalityChecker.SimpleNormalityKernel

open Filter
open scoped Topology ArithmeticFunction

namespace NormalityChecker.EStarFour

/-- Distinct-prime counting function, the arithmetic \(\omega\). -/
def omegaDistinct (n : ℕ) : ℕ := (Nat.primeFactors n).card

/-- \(E^*(4) = \sum_{m \ge 1} 2^{\omega(m)} 4^{-m}\). -/
noncomputable def EStarFour : ℝ :=
  ∑' m : ℕ, if m = 0 then 0 else (2 : ℝ) ^ omegaDistinct m / (4 : ℝ) ^ m

/-- Base-\(b\) simple normality: every digit has asymptotic frequency \(1/b\). -/
def SimplyNormalIn (b : ℕ) (x : ℝ) : Prop :=
  ∀ d : ℕ, d < b →
    Tendsto (fun N : ℕ => SimpleNormalityKernel.digitFreq b x d N) atTop (𝓝 ((1 : ℝ) / b))

/-- `GF-51` C3.1, `PUB(C)`, with absolute constant `Ctri`. -/
def PubC (Ctri : ℝ) : Prop :=
  0 ≤ Ctri ∧ ∀ᶠ x : ℕ in atTop,
    let L := Real.log (Real.log (x : ℝ))
    let Icard := x - x / 2
    ∀ d d' : ℕ, 1 ≤ d ∧ d < d' ∧ (d' : ℝ) ≤ Real.sqrt L →
      ((Finset.Ioc (x / 2) x).filter fun n =>
          omegaDistinct (n + d) - omegaDistinct n = 2 * d ∧
          omegaDistinct (n + d') - omegaDistinct n = 2 * d').card ≤
        Ctri * (Icard : ℝ) / L

/-- Ordinary shift-averaged collision intensity along a natural-density-one
set of dyadic exponents. This is the only slot for Tao–Teräväinen 3.1(ii). -/
def AveragedCollision (cStar : ℝ) : Prop :=
  ∃ G : Set ℕ,
    (Tendsto (fun J : ℕ =>
        ((Finset.range J).filter fun j => j ∈ G).card / (J : ℝ)) atTop (𝓝 1)) ∧
    Tendsto (fun j : ℕ =>
      let x := 2 ^ j
      let L := Real.log (Real.log (x : ℝ))
      let H := Nat.floor (Real.sqrt L)
      (((Finset.Ioc (x / 2) x).card : ℝ)⁻¹) *
        ∑ d ∈ Finset.Icc 1 H,
          ((Finset.Ioc (x / 2) x).filter fun n =>
            omegaDistinct (n + d) - omegaDistinct n = 2 * d).card)
      (atTop ⊓ principal G) (𝓝 cStar)

/-- `GF-41` Theorem 4.1(a): on the prefix of length `N`, the binary frequency of
digit 1 equals `1/2 - K N⁻¹` up to an `O(log N / N)` terminal-carry error.
`K` is the carry sum of \(E^*(4)\), not an arbitrary function. -/
def PrefixIdentity (K : ℕ → ℝ) : Prop :=
  ∃ C : ℝ, ∀ N : ℕ, 2 ≤ N →
    |SimpleNormalityKernel.digitFreq 2 EStarFour 1 N - (1 / 2 - K N / (N : ℝ))|
      ≤ C * Real.log (N : ℝ) / (N : ℝ)

/-- Arrival multiplicity \(r_q = \#\{n : 2n - \omega(n) = q\}\). -/
def arrival (q : ℕ) : ℕ :=
  ((Finset.range (q + 1)).filter fun n =>
    omegaDistinct n ≤ 2 * n ∧ 2 * n - omegaDistinct n = q).card

/-- Floor recurrence of `GF-41`: twice the carry dominates the total positive
excess \(\sum_q (r_q - 1)_+\), up to the \(O(\log N)\) boundary already present
in Theorem 4.1(a). `K` is the carry sum of this same arrival function. -/
def ExcessToCarry (K : ℕ → ℝ) : Prop :=
  ∀ N : ℕ, 2 ≤ N →
    (∑ q ∈ Finset.Icc 1 N, ((arrival q : ℤ) - 1)₊ : ℝ) ≤
      2 * K N + Real.log (N : ℝ)

/-- Track D target. From a positive averaged collision intensity and `PUB(C)`,
the carry identity produces a fixed digit deficit on the prefixes `N = 2^{j+1}`
and therefore \(\neg\) `SimplyNormalIn 2 EStarFour`.

The `sorry` has to contain four comparisons already checked in this audit:
Cauchy–Schwarz on `Y`, giving `Pr(Y > 0) ≥ cStar^2 / (cStar + Ctri)`;
the multiplicity bound `⌊r / 2⌋ ≥ (r - 1)₊ / 2` at each collision column, fed by
`ExcessToCarry` after the largest source at a column is left uncounted;
the factor `1/8` coming from `|I| = x/2` and prefix length `2x`;
and the resulting `limsup` of digit 1 strictly below `1/2`. -/
theorem eStarFour_not_simplyNormal_of_averagedCollision
    {Ctri cStar : ℝ} (K : ℕ → ℝ)
    (hC : 0 < cStar) (hPub : PubC Ctri) (hColl : AveragedCollision cStar)
    (hId : PrefixIdentity K) (hEx : ExcessToCarry K) :
    ¬ SimplyNormalIn 2 EStarFour := by
  sorry

end NormalityChecker.EStarFour
```

The `sorry` marks the formal obligation. The paper argument it has to contain is the Cauchy–Schwarz step, the multiplicity bound \(\lfloor r_q/2\rfloor\ge(r_q-1)_+/2\), the factor \(1/8\) coming from \(|I|=x/2\) and \(N=2x\), and the deduction that a limsup of digit 1 strictly below \(1/2\) along \(N=2^{j+1}\) falsifies `SimplyNormalIn`. The analytic proof of `AveragedCollision` is not part of Track D.

## Open questions left in place

A fixed positive deficit \(f_{1,N}(E^*(4);2)\le 1/2-\delta\) for every sufficiently large \(N\), with \(\delta>0\) independent of \(N\), remains open. So does any proof of simple nonnormality of \(E^*(4)\) whose inputs are entirely peer-reviewed. A2 uses the same preprint for marked pair laws and was not reopened here.

## Scope of this audit

The conclusions above are a paper-level reconstruction and an in-memory rational enclosure. They are not kernel-verified theorems. **Cross-model review is not independent human peer review.**
