# Phase 28 Stage 0.2 — Euler-square beta-sieve audit

**Verdict (Paper proof with External input).** For $E_2^2=\prod_{j\ge1}(1-2^{-j})^2$ (`BC-29`), the dimension-$3/4$ upper beta-sieve in Iwaniec's 1980 Theorem 1 combines with GF-43's proved remainder estimate to give, for each fixed $L\ge1$ and $d\in\{0,1\}$,
$$
 c_*\le \liminf_{N\to\infty}f_{d^L}(N;E_2^2)
 \le \limsup_{N\to\infty}f_{d^L}(N;E_2^2)\le 1-c_*,
 \qquad
 c_*=\frac{2^{1/4}e^{3\gamma_E/4}}{2\Gamma(1/4)A_{3/4}}.
$$
Here $f_{d^L}$ is the binary frequency of the constant word of length $L$, and $\gamma_E$ is Euler's constant. The finite certificate below gives $0.114825293<c_*<0.114825297$. The previous lower frequency bound is $1/(3\pi)=0.106103\ldots$. Track F's linear-remainder diagnosis survives the primary-text and arithmetic checks. Track G's bilinear-remainder requirement in G3.2B(3a) and §5.5 item 5 conflates the ordinary beta-sieve with a separate refinement of the sieve remainder. [GF-43, Theorem 1](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth) · [GF-53, D1](../../phase26/euler-square-and-modular-determinants.md) · [Track F, F3.1 and review repairs](../../phase27/constructive-modular-boundaries.md) · [Track G, §3.2 and §5.5](../../phase27/determinants-and-external-analytic.md) · [Iwaniec, journal scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf)

## 1. The published sieve

Write $D$ for Iwaniec's $y$, $M$ for his $X$ (the main-term mass), and $\kappa$ for his dimension. For a sequence with $|\mathcal A_d|=Mg(d)+r_d$ on squarefree divisors of $P(z)=\prod_{p<z,\ p\in\mathcal P'}p$, (1.1)–(1.3) require $g(d)=\omega(d)/d$ multiplicative, $0<g(p)<1$ for $p\in\mathcal P'$, and a fixed constant $L_0\ge2$ such that for all $2\le w<z$,
$$
 \prod_{w\le p<z}(1-g(p))^{-1}
 \le \left(\frac{\log z}{\log w}\right)^\kappa
       \left(1+\frac{L_0}{\log w}\right).
$$
Enlarging $L_0$ gives the strict inequality in the original. Under these hypotheses the upper inequality (1.4) of Theorem 1, p. 172, has the following form at fixed $s=\log D/\log z\ge1$ with $D\ge z\ge2$:
$$
 S(\mathcal A,z)\le M V_g(z)\bigl(F_\kappa(s)
            +O_{\kappa,L_0,s}((\log D)^{-1/3})\bigr)
      +\sum_{\substack{d<D\\d\mid P(z)}}|r_d|,\qquad
 V_g(z)=\prod_{p<z}(1-g(p)).
$$
The sign of the corresponding lower remainder in (1.5) is negative. The scan confirms $d<y$, the parentheses multiplying $M V_g(z)$, and the inclusive range $y\ge z$. Some machine transcriptions of the publisher copy garble (1.4) and the first term of (2.7). There is no relation between $D$ and $M$ in this abstract theorem. The method applies to nonnegative rational masses by replacing them with multiplicities after clearing denominators and dividing the inequality by the same factor. [Iwaniec, §1, Theorem 1 and §3](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf)

The coefficients of the sieve sums are $\lambda_d^\pm=\mu(d)q_d^\pm$ in the notation of §3, with $q_d^\pm$ a zero-one cutoff. Thus $|\lambda_d^\pm|\le1$, and the weights are supported on $d<D$, $d\mid P(z)$, including $d=1$. For the upper weights, at each odd cutoff index $j$ in the descending prime factorization of $d$, a retained prefix satisfies $p_1\cdots p_{j-1}p_j^{\beta_\kappa+1}<D$. For an even-length product the preceding odd cutoff still gives $d<D$, since $\beta_\kappa\ge1$. Inserting the divisor counts gives the signed linear form $\sum_d\lambda_d^\pm r_d$, dominated by the absolute sum in Theorem 1. GF-43's $3^{\omega(d)}$ factor arises when two Selberg divisors are grouped by their least common multiple. Iwaniec's *A new form of the error term in the linear sieve* (different 1980 paper, Acta Arith. 37) gives a structured remainder for exploiting cancellation when direct absolute estimates are insufficient. Such structure can help at or below the classical level as well as beyond it. The need for it is application-dependent, including in dimension one. Here the ordinary absolute sum already has the required saving. [Iwaniec, §§1 and 3](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf) · [Iwaniec, Acta Arith. 37](https://doi.org/10.4064/aa-37-1-307-320)

Theorem 1 allows fractional dimensions. For $\kappa>1/2$ the 1980 definitions use $B=0$ and a critical limit $\beta_\kappa>1$. Section 2.2 explicitly treats $1/2<\kappa<1$ and tabulates $\kappa=3/4$. The initial data are $s^\kappa F_\kappa(s)=A_\kappa$ through $\beta_\kappa+1$ and $f_\kappa(s)=0$ through $\beta_\kappa$. The continuation satisfies
$$
 (s^\kappa F_\kappa(s))'=\kappa s^{\kappa-1} f_\kappa(s-1)
 \quad (s>\beta_\kappa+1),\qquad
 (s^\kappa f_\kappa(s))'=\kappa s^{\kappa-1}F_\kappa(s-1)
 \quad(s>\beta_\kappa).
$$
The functions are normalized by $F_\kappa,f_\kappa=1+O(e^{-s})$. Their ordinary limits alone leave the decaying homogeneous difference mode undetermined. The critical $\beta_\kappa$ of the theorem is fixed by the adjoint zero in §2 below. The formula $F_\kappa(s)=A_\kappa s^{-\kappa}$ is the initial branch on $0<s\le\beta_\kappa+1$ when extended algebraically to positive $s$. The published upper inequality used here has $s\ge1$. In particular $F_{3/4}(1)=A_{3/4}$ with no extra Euler-constant or gamma factor. The lower function vanishes at $s=1$, which places no restriction on the upper bound. The published dimension-$3/4$ values are $\beta_{3/4}\simeq1.3981$ and $A_{3/4}\simeq2.2020$. [Iwaniec, (1.8)–(1.10), §2.2 and §5.2](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf)

**Book citation.** *Opera de Cribro* Ch. 11 is the corresponding treatment. Published applications cite Theorem 11.12 for the sieve-weight main terms and Theorem 11.13 for the sifted-sequence bounds. The AMS full chapter was inaccessible in this audit. Verify the exact wording, numbering, and endpoint conventions of 11.12 and 11.13 against a physical copy or licensed full text before citing them as checked. The scanned Acta Theorem 1, (1.1)–(1.10), (2.6)–(2.8), and §5.2 Lemma 5 were checked directly. The deduction uses the Acta theorem, so the outstanding book check does not enter its hypotheses. [AMS, *Opera de Cribro*](https://doi.org/10.1090/coll/057) · [Published application of Theorems 11.12 and 11.13](https://doi.org/10.1017/S1474748025000076) · [Iwaniec, Acta Arith. 36](https://doi.org/10.4064/aa-36-2-171-202)

## 2. Independent identification and enclosure of the constants

For $\kappa=3/4$, set $\mathrm{Ein}(x)=\int_0^x(1-e^{-t})\,dt/t$. Write $p_\kappa,q_\kappa$ for Iwaniec's $h,g$, to distinguish the latter from the arithmetic density:
$$
 p_\kappa(u)=\int_0^\infty e^{-ux-\kappa\mathrm{Ein}(x)}\,dx,\qquad
 q_\kappa(u)=u^{1/2}-\frac1{2\sqrt\pi}
       \int_0^\infty e^{-ux}x^{-3/2}(e^{\kappa\mathrm{Ein}(x)}-1)\,dx .
$$
By (2.6)–(2.8) the positive zero $\alpha$ of $q_\kappa$ gives
$$
 \beta_\kappa=1+\alpha,\qquad A_\kappa=2\alpha^{\kappa-1}/p_\kappa(\alpha).
$$
The $-1/(2\sqrt{\pi})$ is $1/\Gamma(-1/2)$. The integral subtracted from $\sqrt u$ is strictly decreasing for $u>0$, since its integrand without $e^{-ux}$ is positive. Thus a sign change certifies the unique positive zero. Also $p_\kappa$ is positive and decreasing, so evaluating it at the two endpoints encloses $p_\kappa(\alpha)$. [Iwaniec, (2.6)–(2.8) and Lemma 5](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf)

**Exact comparison with Track F.** With the initial data normalized to $A=1$, write $\Phi=F+f,\ \Psi=F-f$. Track F evaluates the $p$- and $q$-pairings at $\beta+1$. Both pairings are constant already on $[\beta,\infty)$, because the two delay equations for $\Phi,\Psi$ hold for $s>\beta$, including $s\le\beta+1$ where the delayed $f(s-1)$ is zero. On $[\beta-1,\beta]$, $\Phi(t)=\Psi(t)=t^{-\kappa}$. The adjoint equations $(tp)'=\kappa(p(t)-p(t+1))$ and $(tq)'=\kappa(q(t)+q(t+1))$ give
$$
 (t^{1-\kappa}p(t))'=-\kappa t^{-\kappa}p(t+1),
 \qquad (t^{1-\kappa}q(t))'=\kappa t^{-\kappa}q(t+1).
$$
Substitution at $s=\beta$ in F3.1's pairings therefore gives $(\beta-1)^{1-\kappa}p(\beta-1)$ and $(\beta-1)^{1-\kappa}q(\beta-1)$, respectively. This identifies F3.1's equation and normalization with (2.7)–(2.8) for every trial $\beta>1$, including the uniqueness test. At infinity the unnormalized pairings are $2$ and $0$, the latter by $F-f=o(s^{-2\kappa})$. [Track F, Lemma F3.1 and MAJOR-2](../../phase27/constructive-modular-boundaries.md) · [Track F verifier](../../../scripts/phase27_constructive_modular.py)

**Finite certificate.** The code in §5 gives
$$
\begin{aligned}
 1.398111524&<\beta_{3/4}<1.398111527,\\
 2.20201381&<A_{3/4}<2.20201385,\qquad
 2.38302577<A_{\rm Sel}<2.38302578,\\
 0.114825293&<c_*<0.114825297.
\end{aligned}
$$
The Phase 26 delay-equation solver reproduced $1.3981,2.2020$ on Hail. Track F's Simpson solver reproduced $1.3981115291779136,2.202013835485158$. The latter $\beta$ is slightly outside the tighter certified interval and agrees at its displayed seven-place precision $1.3981115$. Both repository solvers are exploratory. Phase 26's finite-horizon equality test is a shooting approximation to canceling the slow difference mode, even though its docstring describes it by equality of ordinary limits. Neither solver's floating-point output is used in the certificate. [Phase 26 solver](../../../scripts/phase26_euler_modular.py) · [Track F verifier](../../../scripts/phase27_constructive_modular.py)

## 3. GF-43 provides the required sequence, dimension and level

Put $X=12N+1$, $\mathcal P=\{p:p\equiv5,7,11\bmod12\}$ and $l=v^2u$ for a selected right endpoint of prescribed sign. All the prime factors of $u$ are $1\bmod12$. For each $v\le V$, GF-43 takes a nonnegative measure $B_v$ of mass $M_v$ dominating its selected endpoint weights. It is built from two convolutions, with a sign-class prime $p\asymp P$ in a fixed-exponent band $X^e<p\le X^b$, $0<e<b<1/4$, and a bounded, complementary-sign cofactor weight at $m\asymp M$. The two factors are units in all moduli supported on $\mathcal P$. The ring class field gives the two singleton Frobenius classes in the rotation subgroup of $D_4$, with fixed field $\mathbb Q(i)$. The ring class field here ramifies only at $2,3$, so its intersection with a cyclotomic field of $\mathcal P$-supported modulus is trivial by the absence of a nontrivial extension of $\mathbb Q$ unramified at every finite prime. In Murty–Petersen Theorem 0.2, the fixed field has degree two and their parameter is $\max(2-2,2)=2$. GF-43 uses only its small-conductor prime-class consequence, which gives arbitrary logarithmic saving at lengths $P\gg X^e$. [GF-43, selection and equidistribution](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth) · [Murty–Petersen, Theorem 0.2](https://www.math.fsu.edu/~aluffi/archive/paper443.pdf)

GF-43's large-sieve argument concerns those selected convolutions. On every box $PM\ll_V X,\ P\gg X^e,\ M\gg_V X^{1-2b}$, the sum of absolute character products in a primitive conductor block $R<r\le2R$, with coefficients $1/\varphi(r)$, is
$$
 \ll \frac{PM}{R}+\frac{PM}{\sqrt P}+\frac{PM}{\sqrt M}+R\sqrt{PM}.
$$
For $(\log X)^F<R\le X^{1/2-\epsilon}$, the last three terms save a positive power and the first saves arbitrarily many logs by taking $F$ large. Small conductors use the prime-class bound. Inducing to composite moduli and summing the rectangle cover costs powers of $\log X$. The adjustable saving absorbs these costs. Thus GF-43 (1) proves, for each fixed $\epsilon>0$, every $B>0$, and $Q\le X^{1/2-\epsilon}$,
$$
 \sum_{\substack{q\le Q\\p\mid q\Rightarrow p\in\mathcal P}}
 \max_{(a,q)=1}\left|B_v(u\equiv a\bmod q)-M_v/\varphi(q)\right|
 \ll_{B,\epsilon,e,b,V}X(\log X)^{-B}.
$$
It also proves this with $3^{\omega(q)}$ multiplying each summand, by Cauchy–Schwarz with the pointwise $\ll X\tau(q)/q$ bound and the divisor-weighted logarithmic sum. The estimate covers prime-power moduli and maxima over reduced residues. It concerns the enlarged selected endpoint measure, with neither a claim for a two-point CM sequence nor a claim at the exact endpoint $Q=X^{1/2}$. [GF-43, equation (1) and its proof](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth)

Fix $T\ge V$, $J_0\ge1$ and $M_0=\prod_{p\le T,\ p\in\mathcal P}p^{2J_0}$. Let $\mathcal C_{v,h}$ be the admissible unit classes modulo $M_0$ for a predecessor $l-12h$, with $b_v(h)=|\mathcal C_{v,h}|/\varphi(M_0)$. Use the weight $B_v$ on the positive integers $v^2u-12h$ restricted to these classes. For $h\le H=\lfloor t/\rho\rfloor$ with fixed $t$ and $\rho\asymp(\log N)^{-3/4}$, positivity follows from $l\gg X^{1-b}$ on the boxes covering the selected endpoints. A supported predecessor with square part at most $V$ is counted among the sifted survivors. Its small-prime valuations pass the tests defining $\mathcal C_{v,h}$, and it has no $\mathcal P$-factor exceeding $T$. The upper sieve uses
$$
 \mathcal P_{T,h}=\{p\in\mathcal P:p>T,\ p\nmid h\},\qquad
 g_h(p)=\frac{1}{p-1}\ \ (p\in\mathcal P_{T,h}),\qquad
 g_h(p)=0\ \ (p\notin\mathcal P_{T,h}).
$$
For $p>T$ one has $p\nmid12v$. If $p\nmid h$, the condition $p\mid v^2u-12h$ singles out one unit class. If $p\mid h$, it has no solution among the units. For squarefree $d$ supported on $\mathcal P_{T,h}$, CRT gives one reduced residue modulo $M_0d$ for each admitted small-prime class. Hence the divisor mass is $M_v b_v(h)g_h(d)+r_{v,h,d}$, with $g_h(d)=1/\varphi(d)$ on this support. This is ordinary multiplicativity. The remainder satisfies
$$
 \sum_{\substack{d<D\\d\mid P_{T,h}(z)}} |r_{v,h,d}|
 \le \varphi(M_0)
 \sum_{\substack{q\le M_0 D\\p\mid q\Rightarrow p\in\mathcal P}}
 \max_{(a,q)=1}\left|B_v(u\equiv a\bmod q)-M_v/\varphi(q)\right|.
$$
The map $d\mapsto M_0d$ is injective and the bound is uniform in $h$, including the possible $d=1$ discrepancy from the small-prime selection. With $D=X^\theta$, $\theta=1/2-\epsilon>0$, apply GF-43 (1) with power margin $\epsilon/2$ for all sufficiently large $X$. The fixed modulus $M_0$ is then covered. This proves the absolute remainder bound needed by (1.4). The sign and quadratic-form distinction enters the prime input to $B_v$. The predecessor test uses only support and unit classes. [GF-43, sieving the predecessor](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth)

For the product hypothesis $\Omega_2$ in the form of (1.3), bound the product for $\mathcal P_{T,h}$ by the product for all of $\mathcal P$ with density $1/(p-1)$. The fixed-modulus prime number theorem and partial summation give
$$
 \sum_{w\le p<z,\ p\in\mathcal P}\frac1p
 =\frac34\log\frac{\log z}{\log w}+O(1/\log w).
$$
The endpoints are harmless at this precision. Each log-factor differs from $1/p$ by $O(p^{-2})$, with total $O(1/w)$. Exponentiation gives (1.3) for one $L_0$ uniform in $T,h,w,z,N$. The bounded-error weighted prime-sum condition also holds for the full prime set, since $\sum_{w\le p<z,\ p\in\mathcal P}(\log p)/p=\tfrac34\log(z/w)+O(1)$ and $\sum_p(\log p)p^{-2}<\infty$. Removing primes preserves the upper side needed here. The multiplicative density and this uniform one-sided product bound meet the published theorem directly. [Iwaniec, (1.1)–(1.3)](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf)

## 4. Sifting range, local products and gap optimization

GF-43 originally uses a Selberg divisor cutoff $\xi=N^\nu$, $\nu<1/4$, with remainder moduli bounded by $M_0\xi^2$. Its approach to the Selberg level has $\log(\xi^2)/\log\xi=2$. In the beta-sieve replacement take $z=D=X^{1/2-\epsilon}$, so $s=1$ exactly. Taking $z=X^{1/2}$ with that same $D$ would give $s=1-2\epsilon<1$ and fall outside the stated Theorem 1 range. One could also fix $s>1$ in the initial branch and take $z=D^{1/s}$, which gives the same asymptotic value of $V_g(z)F_\kappa(s)$ after averaging the local factors. The Selberg constant relative to $V_g(\xi)$ is $e^{\kappa\gamma_E}\Gamma(1+\kappa)$. Relative to $V_g(D)$ at the same level $D=\xi^2$, the conversion multiplies by $2^\kappa$. Thus $A_{\rm Sel}=2^\kappa e^{\kappa\gamma_E}\Gamma(1+\kappa)$, whereas the upper beta-sieve constant relative to $V_g(D)$ is $A_\kappa$. [GF-43, normalization](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth) · [GF-53, D1.3(b) and D1.5](../../phase26/euler-square-and-modular-determinants.md) · [Iwaniec, Theorem 1 and (1.8)](https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa36210.pdf)

More explicitly, put $V_T(z)=\prod_{T<p<z,\ p\in\mathcal P}(1-1/(p-1))$. For large $N$, the beta-sieve product on each $h\le H$ is $V_T(z)R_T(h)$, where $R_T(h)=\prod_{p>T,\ p\in\mathcal P,\ p\mid h}(1+1/(p-2))$. GF-43's triangular mean of $b_v(h)R_T(h)$ is $b_*\prod_{p>T,\ p\in\mathcal P}(1+1/[p(p-2)])+o(1)$, normalized to mass one. The average uses CRT between $M_0$ and every fixed squarefree divisor in the expansion of $R_T$, with a summable majorant. The local identity
$$
 (1-1/(p-1))(1+1/[p(p-2)])=1-1/p
$$
converts the large-prime factors to the support product, with a vanishing tail from $p\ge z$. As $J_0\to\infty$, the small-prime factors in $b_*$ are $p/(p+1)=(1-1/p)/(1-p^{-2})$. Dividing by GF-43's $\rho\sim \mathcal W\prod_{p\le N,\ p\in\mathcal P}(1-1/p)$, where $\mathcal W=4e^{\kappa\gamma_E}\prod_{p\in\mathcal P}(1-p^{-2})^{-1}/\Gamma(1/4)$, and then letting $T\to\infty$, yields the upper cost per selected endpoint per shift in units of $\rho$,
$$
 K_\theta=\frac{A_\kappa\Gamma(1/4)}{4e^{\kappa\gamma_E}}\theta^{-\kappa},
 \qquad \kappa=\tfrac34 .
$$
The Mertens ratio gives $\theta^{-\kappa}$ since $\log z=\theta\log X\sim\theta\log N$. At finite $T$ the expression carries $\prod_{p>T,\ p\in\mathcal P}(1-p^{-2})$, tending to one. The sieve main-term error has an extra $(\log D)^{-1/3}$ with the same averaged local factors. The arithmetic remainder contributes $O(H^2 X(\log X)^{-B})=o(N)$ for $B>2\kappa$. [GF-43, triangular averaging and normalization](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth) · [GF-53, D1.1–D1.3](../../phase26/euler-square-and-modular-determinants.md)

GF-43 bounds the selected right-endpoint mass per sign above by $(1/2+o(1))N\rho$ and below by $(1/2-\eta+o(1))N\rho$ before the arbitrarily small selection loss $\eta$ is sent to zero. Each immediate predecessor whose square part exceeds $V$ is charged once at cost $O(HS/V)+o(HS)$ for $S\sim N\rho$. For fixed $t>0$, take $N\to\infty$ before removing the losses from the selections and small-prime tests. The surviving pair cost is at most $K_\theta t^2/4$ in units of $N$, using the triangular shift mass $H^2/2+O(H)$ and the factor $1/2$ for the sign. This gives $\liminf W_\pm/N\ge t/2-K_\theta t^2/4$. Here $W_\pm$ is the sum of true gaps with the indicated sign of their right endpoint. For each fixed $\epsilon$, optimize at $t=1/K_\theta$ to obtain $1/(4K_\theta)$. Then take the supremum of these bounds as $\epsilon\downarrow0$. This uses the theorem separately for each positive $\epsilon$. The GF-29 transfer $f_{0^L}=W_+/N+o(1)$, $f_{1^L}=W_-/N+o(1)$ gives the result and the complementary upper bounds. This reproduces D1.3(b)'s ratio exactly:
$$
 \frac{1}{4K_{1/2}}=\frac{e^{3\gamma_E/4}}{2^{3/4}\Gamma(1/4)A_{3/4}}
 =\frac{A_{\rm Sel}}{3\pi A_{3/4}},
$$
using $\Gamma(7/4)\Gamma(1/4)=3\pi\sqrt2/4$. [GF-43, from pairs to gap lengths](../../phase25/euler-square-and-theta-powers.md#theorem-1-a-lower-frequency-greater-than-one-tenth) · [GF-53, D1.3–D1.5](../../phase26/euler-square-and-modular-determinants.md)

The Track G observations about Dirichlet-only GRH and fixed-shift correlations concern separate questions about the full signed sequence. Its wording $1/(3\pi)$ “upper bound” refers at best to a method ceiling for the old constant, as in D1.4. The established frequency statement uses it as a lower bound. Also, with the usual $q=e^{2\pi i\tau}$, the exponent in $\eta(12\tau)^2$ is $m$. With $r_Q$ counting all signed integer representations, the coefficient is $(r_{x^2+36y^2}(m)-r_{4x^2+9y^2}(m))/2$, as is already forced at $m=1$. These conventions have no effect on the sieve. Objective 3 receives a strict quantitative improvement. The gap-weighted sign limit and binary simple normality remain **Open**. [Track G, G3.2B](../../phase27/determinants-and-external-analytic.md) · [GF-43, signed survival tests](../../phase25/euler-square-and-theta-powers.md#corollary-11-signed-survival-tests-with-a-small-common-modulus) · [GF-53, D1.4 and D2.1](../../phase26/euler-square-and-modular-determinants.md)

## 5. Reproducible rational interval certificate

All interval endpoints are integers in units of $10^{-72}$. Powers, arithmetic and square roots are rounded outward. Taylor bounds enclose $\exp$ and $\mathrm{Ein}$ at the nodes. The $\mathrm{Ein}$ remainder is bounded by its first omitted positive term via Taylor's theorem applied to $e^{-tx}$ and integration in $0\le t\le1$. The Machin arctangent series, the alternating Euler–Maclaurin remainder for $H_{64}-\log64$, and a Taylor integration of $4e^{-u^4}$ enclose $\pi,\gamma_E,\Gamma(1/4)$.

For quadrature in the adjoints, set $x=u^2$. The integrands for $p$ and the integral in $q$ become $2u e^{-su^2-\kappa\mathrm{Ein}(u^2)}$ and $2e^{-su^2}(e^{\kappa\mathrm{Ein}(u^2)}-1)/u^2$. The latter extends analytically at zero with value $3/2$. On the complex strip $|\Im u|\le1/2$ each is bounded in modulus by $256$ for real $3/8\le s\le1/2$. To see this, write $u=a+ib$, $x=u^2$, so $\Re x\ge a^2-1/4$ and $|x|\le a^2+1/4$. The integral representation of $\mathrm{Ein}$ gives $\Re\mathrm{Ein}(x)\ge-1/3$ and $|\mathrm{Ein}(x)/x|\le4/3$ using $e^{1/4}<4/3$. Splitting its integral where $t=1/\max(1,|x|)$ gives
$$
 \Re\mathrm{Ein}(x)\le4/3+(7/3)\log\max(1,|x|).
$$
Then $|(e^{\kappa\mathrm{Ein}(x)}-1)/x|\le3\max(1,|x|)^2$, by integrating the exponential along the segment from $0$ to $\kappa\mathrm{Ein}(x)$. For $a^2+1/4\ge1$, $e^{-s\Re x}(a^2+1/4)^2\le e^{s/2}\,2/s^2\le256/9$. For $a^2+1/4<1$ the corresponding bound with $\max(1,|x|)^2$ is $2$. The first integrand is bounded directly by $2(|a|+1/2)e^{-sa^2+s/4+\kappa/3}$, also below $256$.

On each Boole panel of width $4h$ the centered Taylor polynomial of degree five integrates exactly by the quadrature rule. The Cauchy coefficient bound on the disk of radius $1/2$ gives a uniform remainder $256(4h)^6/(1-4h)$. Both the integral and the quadrature have positive weights of total mass $10$ on $[0,10]$. The absolute discretization error is therefore at most twice $10$ times this remainder. The tails beyond $u=10$ are nonnegative and at most $8e^{-75/2}$. For $x\ge100$, use $\mathrm{Ein}(x)\le1+\log x$ and bound the original $q$-integrand by $3e^{-sx}$. The $p$-tail is smaller. These bounds control integration and truncation independently of the arithmetic precision. The certificate and both solver comparisons were reproduced on Hail. The certificate applies to the analytic constants, with the limiting digit claim following from the paper argument above.

```python
from fractions import Fraction as Q
from math import factorial, isqrt
from typing import NamedTuple

S = 10**72

class I(NamedTuple):
    lo: int
    hi: int

    def __add__(a, b):
        return I(a.lo+b.lo, a.hi+b.hi)

    def __neg__(a):
        return I(-a.hi, -a.lo)

    def __sub__(a, b):
        return a + (-b)

    def __mul__(a, b):
        products = (a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi)
        return I(min(products)//S, -(-max(products)//S))

    def __truediv__(a, b):
        assert b.lo > 0
        floors = [(x*S)//y for x in a for y in b]
        ceilings = [-((-x*S)//y) for x in a for y in b]
        return I(min(floors), max(ceilings))

    def scale(a, n, d=1):
        assert d > 0
        if n < 0:
            return (-a).scale(-n, d)
        return I(a.lo*n//d, -((-a.hi*n)//d))

    def sqrt(a):
        assert a.lo >= 0
        return I(isqrt(a.lo*S), isqrt(a.hi*S)+1)

def rational(x):
    x = Q(x)
    return I(S*x.numerator//x.denominator, -((-S*x.numerator)//x.denominator))

ZERO, ONE = rational(0), rational(1)

def enclose(value, lo, hi):
    assert Q(lo) < Q(value.lo, S) <= Q(value.hi, S) < Q(hi), (lo, hi, value)
    print(lo, hi)

def exp(x):
    reductions = 0
    while max(abs(x.lo), abs(x.hi)) > S:
        reductions += 1
        x = x.scale(1, 2)
    term = total = ONE
    for n in range(1, 65):
        term = (term*x).scale(1, n)
        total += term
    assert 3*S < factorial(65)
    total += I(-1, 1)
    for _ in range(reductions):
        total *= total
    return total

def ein(x):
    assert 0 <= x.lo <= x.hi <= 100*S
    term, total = ONE, ZERO
    for n in range(1, 385):
        term = (term*x).scale(1, n)
        total += term.scale((-1)**(n+1), n)
    error = (term*x).scale(1, 385**2)
    return total + I(0, error.hi)

def atan_inverse(n):
    partial = sum((Q((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(60)), Q(0))
    error = Q(1, 121*n**121)
    return rational(partial) + I(0, rational(error).hi)

pi = atan_inverse(5).scale(16) - atan_inverse(239).scale(4)
a, b = rational("0.398111524"), rational("0.398111527")
assert rational(Q(3, 8)).hi <= a.lo < b.hi <= rational(Q(1, 2)).lo
N = 8192
h = Q(10, N)
ratio = 4*h
error = rational(20*256*ratio**6/(1-ratio)).hi
tail = exp(rational(Q(-75, 2))).scale(8).hi
p_a = p_b = j_a = j_b = ZERO
for i in range(N+1):
    u = rational(i*h)
    x = rational((i*h)**2)
    e = ein(x).scale(3, 4)
    minus = exp(-e).scale(2)*u
    plus = (exp(e)-ONE).scale(2)/x if i else rational(Q(3, 2))
    at_a, at_b = exp(-(a*x)), exp(-(b*x))
    weight = 7 if i in (0, N) else (14, 32, 12, 32)[i % 4]
    p_a += (minus*at_a).scale(weight)
    p_b += (minus*at_b).scale(weight)
    j_a += (plus*at_a).scale(weight)
    j_b += (plus*at_b).scale(weight)

def finish(total):
    return total.scale(2*h.numerator, 45*h.denominator) + I(-error, error+tail)

q_a = a.sqrt() - finish(j_a).scale(1, 2)/pi.sqrt()
q_b = b.sqrt() - finish(j_b).scale(1, 2)/pi.sqrt()
enclose(q_a, "-0.000000002", "-0.0000000001")
enclose(q_b, "0.0000000001", "0.000000003")
p_alpha = I(finish(p_b).lo, finish(p_a).hi)
A = rational(2)/(I(a.lo, b.hi).sqrt().sqrt()*p_alpha)
enclose(A, "2.20201381", "2.20201385")

def gamma_quarter():
    # Integral on [0,3] of 4*exp(-u**4), plus the positive tail in x=u**4.
    partial = sum((Q(4*(-1)**n*3**(4*n+1), factorial(n)*(4*n+1))
                   for n in range(513)), Q(0))
    error = Q(4*3**2053, factorial(513)*2053)
    return rational(partial) + I(-rational(error).hi, exp(rational(-81)).hi)

n = 64
log_two_partial = sum((Q(2, (2*j+1)*3**(2*j+1)) for j in range(60)), Q(0))
log_two_tail = Q(9, 4*121*3**121)
gamma_upper = sum((Q(1, j) for j in range(1, n+1)), Q(0)) - 6*log_two_partial
gamma_upper -= Q(1, 2*n) - Q(1, 12*n**2) + Q(1, 120*n**4) - Q(1, 252*n**6)
gamma_E = I(rational(gamma_upper - 6*log_two_tail - Q(1, 240*n**8)).lo,
            rational(gamma_upper).hi)
two_quarter = rational(2).sqrt().sqrt()
gamma_14 = gamma_quarter()
A_sel = rational(2).sqrt()*two_quarter*exp(gamma_E.scale(3, 4))
A_sel = A_sel * (pi*rational(2).sqrt()).scale(3, 4)/gamma_14
enclose(A_sel, "2.38302577", "2.38302578")
frequency = two_quarter*exp(gamma_E.scale(3, 4))/(gamma_14*A).scale(2)
enclose(frequency, "0.114825293", "0.114825297")
```

**Review status.** The analytic conclusion is a **Paper proof** using published **External input**. The numeric enclosure is a **Finite certificate**. Cross-model review is not independent human peer review.
