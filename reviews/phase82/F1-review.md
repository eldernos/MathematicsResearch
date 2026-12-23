# Phase 82 Wave 2 · Adversarial review of F1

Reviewed commit `1bb88c29360fab9487ebbfdda8630d24e4a58374`, tree `84c6f0b5c075bc6aedbeea0267035310c4e7c943`. Both matched before any edit and the checkout was clean. Scope follows [the dispatch](../../docs/phase82-dispatch.md#f--three-independent-arithmetic-and-source-assignments) and [the package](../../notes/phase82/Bases/README.md). Cross-model review is not independent human peer review. Finite checks prove finite facts only.

| Claim | Verdict | First issue or decisive evidence |
|---|---|---|
| F1a-1 · Power separation | ACCEPT | An integer recurrence defect has modulus strictly below one. The trace representation and dominance force field membership under failure. |
| F1a-2 · Greedy-orbit separation | ACCEPT WITH MINOR REVISIONS | The norm argument works for all stated algebraic bases. The prose after the table overclaims that the good point itself has a nonzero next digit. |
| F1a-3 · Six constants | ACCEPT | Exact root brackets and the conjugate vertex bound give all six integer constants. |
| F1a-4 · Pisot field exceptions | ACCEPT WITH MINOR REVISIONS | The conjugate error needs the coefficients from the conjugates of the cleared field element. |
| F1a-5 · Periodic and terminating controls | ACCEPT WITH MINOR REVISIONS | The checker takes a maximum over cycle points. The README prints a minimum, which vanishes on the cycles through $1/2$ when $Q\ge2$. |
| F1b-1 · Squares | ACCEPT WITH MINOR REVISIONS | The unreduced denominator has scale $b^{n_{j+1}+2n_j}$. The gcd bound needs an eventual qualification. The exponent remains 3. |
| F1b-2 · Cubes | REVISE | The gcd bound needs an eventual qualification. Range II leaves $Q^*$ undefined and the proof omits the Legendre and successor steps that justify the continued-fraction bounds. All three ranges close with the local details below. |
| F1b-3 · Geometric positions and higher powers | ACCEPT WITH MINOR REVISIONS | The displayed geometric Padé bound is for squares. Specify the spacing and tail hypotheses and keep the exact geometric exponents and $r\ge4$ open here. |
| F1c-1 · Bruiltet sources and heights | ACCEPT WITH MINOR REVISIONS | The Corollary and Theorem B′ agree with the primary text. Philippon's Corollary 2 is a product bound, and the two polynomial-height conventions differ. |
| F1c-2 · Waldschmidt measures and heights | ACCEPT WITH MINOR REVISIONS | The measures and $C_{22}$ agree with the primary text. Correct the locator and distinguish the analytic cutoffs from their small-height extensions. |
| F1c-3 · Transition transfers | REVISE | The BC-14 and BC-15 recurrences omit $+n$. The displayed BC-15 formula also drops the height clamp at $n=1,2$. The corrected recurrences preserve the onset scales and the asymptotic orders. |
| F1c-4 · Missing estimates and benchmark scope | ACCEPT WITH MINOR REVISIONS | Correct the printed recurrence $T_{k+1}\approx T_k^\mu$ and describe the height-parameter dependence precisely. The benchmark diff is empty. |
| Checker and replay | ACCEPT WITH MINOR REVISIONS | Both runs reproduce the exact expected bytes. The computational evidence needs the scope and display corrections below. |

The blocking issues for integration are the missing proof steps in §2.3 and the absolute-position recurrences in §4. The repaired arguments below retain the cube exponent and all four onset scales.

## F1a · Separation theorems

For Theorem A let $q_n$ be a positive integer at most $Q$ and choose the integer $a_n$ with $|q_n\beta^nx-a_n|<\delta=1/(HQ^d)$ at every $n\ge N$ under the negation. In a block of $d+1$ terms put $\Pi=\prod_{i=0}^d q_{n+i}$. The integer $\Pi(r_{n+d}-\sum_{i=1}^d c_i r_{n+d-i})$, with $r_m=a_m/q_m$, has modulus below $HQ^d\delta=1$ because the $\beta^m x$ terms cancel and each $\Pi/q_m\le Q^d$. The trace pairing on $\mathbb Q(\beta)$ is nondegenerate. The basis $\beta^N,\ldots,\beta^{N+d-1}$ therefore gives the unique $\theta$ matching the first $d$ trace values. The recurrence propagates $r_n=\operatorname{Tr}(\theta\beta^n)$ throughout the tail. Dominance removes every other embedding from the limit of $r_n/\beta^n$, which equals $x$. This proves the stated bound. For the Pisot field converse, choose $D$ with $u=Dx\in\mathbb Z[\beta]$. Then $\|D\beta^nx\|\le\sum_{i=2}^d|\sigma_i(u)|\,|\beta_i|^n\to0$ by the integral trace. For each fixed $Q\ge D$ this eventually lies below $1/(HQ^d)$.

For Theorem B use the negation to obtain $q_n,a_n,e_n$ with $q_nT^nx=a_n+e_n$, $0\le a_n\le q_n$ and $|e_n|<\delta$. Choose an arbitrarily late index $n$ with $t_n\ge1$. Clearing $q_nq_{n+1}$ from the one-step greedy relation gives

$$
A-\beta B=-q_ne_{n+1}+\beta q_{n+1}e_n,\qquad
A=q_na_{n+1}+t_nq_nq_{n+1},\quad B=q_{n+1}a_n.
$$

Here $1\le A\le MQ^2$ and $0\le B\le Q^2$. If $B=0$ the norm is $A^d\ne0$. Otherwise a zero factor would make a conjugate equal to the rational $A/B$, contrary to irreducibility. The norm is a nonzero integer because $\beta$ is integral. Convexity bounds each nonidentity factor by its largest vertex value $Q^2\max(M,|\beta_i|,|M-\beta_i|)$, including when $|\beta_i|\ge1$ or $|\beta_i|\ge\beta$. The product is strictly below $(1+\beta)Q\delta\prod_{i=2}^d(Q^2K_i)=1$, a contradiction. The vertex argument uses integrality and degree, with no restriction on units or conjugate moduli. For example, $\beta=\sqrt 2$ has the conjugate $-\sqrt 2$ of equal modulus and the proof still gives $C_{\rm orb}=(1+\sqrt 2)(2+\sqrt 2)$. Under the small-error hypothesis on a pair, each late nonzero digit forces one of the two adjacent orbit states to be good. The proof permits the second state to be the good one.

If $\operatorname{Re}\beta_i\le0$, expansion of $|M-\beta_i|^2$ gives $K_i=|M-\beta_i|$. Real conjugates contribute positive $M-\beta_i$, and complex conjugates pair, so the product is $P(M)/(M-\beta)$. I substituted the rational endpoints of the P0 root brackets into $P$ and $(1+\beta)P(M)/(M-\beta)$ to confirm the integer constants using the Routh checks in P0. For the quartic, irreducibility also follows modulo 2 because $X^4+X^3+X^2+X+1$ has no linear factor and is indivisible by $X^2+X+1$.

| Base | $M$ | $P(M)$ | Power bound | Orbit bound |
|---|---:|---:|---|---|
| Golden | 2 | 1 | $1/(3Q^2)$ | $1/(7Q^3)$ |
| $1+\sqrt2$ | 3 | 2 | $1/(4Q^2)$ | $1/(12Q^3)$ |
| $1+\sqrt3$ | 3 | 1 | $1/(5Q^2)$ | $1/(14Q^3)$ |
| Plastic | 2 | 5 | $1/(3Q^3)$ | $1/(18Q^5)$ |
| Tribonacci | 2 | 1 | $1/(4Q^3)$ | $1/(18Q^5)$ |
| Tetranacci | 2 | 1 | $1/(5Q^4)$ | $1/(41Q^7)$ |

**Periodic witnesses.** I recomputed the orbit of $1/2$ with exact polynomial reduction and rational interval comparisons in each row below. The digits return exactly to $1/2$. Each listed $q_i$ at the corresponding state satisfies $\|q_iT^i(1/2)\|<1/((1+\beta)Q)$, including Tribonacci with its tight last comparison.

| Base | Repeated digits | $Q$ | Witness $q_i$ in orbit order |
|---|---|---:|---|
| Golden | 010 | 5 | 2, 5, 3 |
| $1+\sqrt2$ | 10 | 5 | 2, 5 |
| Tribonacci | 0110 | 4 | 2, 1, 3, 4 |
| Tetranacci | 01110 | 8 | 2, 1, 7, 3, 4 |

The finite statistic is $S(c,Q)=\max_{z\in c}\min_{1\le q\le Q}\|qz\|$, as implemented in P8–P9. The quantifiers in Theorem B agree with that expression. For the two bases with no witness in P9, the reported search is restricted to its coordinate box and eleven $Q$ values. Termination means eventual zero. A positive state followed forever by zero digits would grow by repeated multiplication by $\beta>1$ and leave $[0,1)$. The point $1/\beta$ gives a terminating example in every stated base.

## F1b · Lacunary rational powers

Use positive integer positions and reduced $p/q$ with $q\ge2$. Write $n=n_j$, $s=n_{j+1}$, $v=n_{j+2}$, $t=b^{-s}$ and $w=x_j/t$. Then $1<x_j<x\le2$, $w$ is integral, $\gcd(U_j,b)=1$, and $x-x_j\le2t$. The prior registered GF-603 witness is in base **10**. Its square separation uses reduced-fraction spacing and a distinct Padé landmark. [Phase 81 §1](../../notes/phase81/Bases/README.md#1-the-liouville-witness-the-nonsquare-exponent-is-exactly-3) · [GF-603](../../docs/registry/GF.toml#L10789)

**Square lower bound.** Multiplying $(1+1/w)^2$ by $2w-1$ leaves $2w+3-1/w^2$. Thus $r_j-x_{j+1}^2=t^3/(2x_j-t)$. For $w\ge2$, the product $(2w+3)(2w-1)=(2w+1)^2-4$ lies strictly between consecutive integer squares, which excludes rational squares since multiplying by $(2w-1)^2$ preserves that property. In the displayed numerator and denominator, $U_j$ is coprime to $b(2w-1)$ and $2w+3$ is coprime to $2w-1$ by the odd denominator and their difference of 4. Only a power of 3 from $b^{2n}$ can cancel. If $s-n\ge2$ and $3\mid b$, then $9\mid w$ and this cancellation is exactly 3. With $b=3$ and $(n_1,n_2)=(1,2)$ the raw fraction is $432/207$, with gcd 9. This prefix can be extended to the stated asymptotic family. Qualify the gcd sentence by $s-n\ge2$.

The reduced denominator has $\log_b q(r_j)=s+2n+O(1)$. For $v\ge3s+5$, the positive square tail after $x_{j+1}^2$ is at most $8b^{-v}\le t^3/4$, while $t^3/(2x_j-t)>t^3/4$. The error is strictly below $t^3$ and is asymptotic to $t^3/(2x)$ under $s/n\to\infty$. The denominators diverge and the exponents tend to 3.

**Square upper bound.** The reduced square $x_j^2$ has denominator $b^{2n}$. Eventually $x<2$ and $(x-x_j)/t\to1$, so $0<x^2-x_j^2<4t$. For $q\le Q'_j=b^{s-2n}/8$ and a nonsquare $p/q$, subtraction from the distinct landmark gives $|x^2-p/q|\ge1/(2qb^{2n})$. The windows $Q'_{j-1}<q\le Q'_j$ cover all sufficiently large denominators because $n_{j+1}/n_j\to\infty$. Taking logs gives the stated upper exponent tending to 3. Include the eventual $4t$ estimate to justify the factor 8 in $Q'_j$.

**Cube landmarks and primitivity.** Multiplying $(1+1/w)^3$ by $w-1$ leaves $w+2-(2w+1)/w^3$. Thus $r'_j-x_{j+1}^3=t^3(2w+1)/(w-1)$. The integer $(w+2)(w-1)^2=w^3-3w+2$ is strictly between $(w-1)^3$ and $w^3$ for $w>1$. Clearing the denominator by the cube $(w-1)^3$ shows that $r'_j/x_j^3$ is a noncube. In the raw fraction $U_j^3(w+2)/(b^{3n}(w-1))$, $U_j$ is coprime to $b(w-1)$, $w-1$ is coprime to $b$, and $\gcd(w+2,w-1)\mid3$. If $2\mid b$ and $s-n\ge2$, then $4\mid w$ and $v_2(w+2)=1$, so the total gcd divides 6. At $b=2$, $(n_1,n_2)=(1,2)$ gives $216/40$, with gcd 8. The cube truncation $S_j=x_j^3$ itself is reduced with denominator $b^{3n}$.

Let $y=x^3$, let $D_j$ be the **reduced** denominator of $r'_j$, and put $D_j^*=2b^{s+3n}$. For $s-n\ge2$, $w\ge2$ and $1<x_j\le2$ give

$$
b^{s+3n}/12\le D_j\le D_j^*,\qquad
0<y-S_j<24b^{-s}.
$$

For $v\ge3s+6$ and $w\ge4$, the cube tail after $x_{j+1}^3$ is at most $24b^{-v}\le(3/8)b^{-3s}$. The Padé term is $(2+3/(w-1))b^{-3s}$. It follows that $b^{-3s}<|y-r'_j|<3b^{-3s}$, including the $w=4$ endpoint because the tail is positive. In the stated lacunary family, $y$ is irrational. A fixed rational distinct from $S_j$ is separated from it by at least a fixed positive constant times $b^{-3n}$, whereas $y-S_j=o(b^{-3n})$ and stays positive. The reduced denominators and the two-sided error yield $\mu_{\rm cb}(y)\ge3$.

**Cube upper bound, including all endpoints.** Put $V_j=b^{s-3n}/48$ and partition the window $[b^{3n/2},b^{3s/2})$. Impose the three integer inequalities printed in B4, along with $n\ge2$, $s-n\ge2$ and $v\ge3s+6$. The first B4 inequality gives $b^{3n/2}\le V_j$, while $V_j<D_j$ follows directly from the denominator lower bound. The third gives $b^{(s-6n)/2}\ge288$, so $D_j\le D_j^*<b^{3s/2}$. It also gives $b^{s-6n}>24$, which implies $2D_j^2|y-r'_j|<24b^{6n-s}<1$. By Legendre's theorem the reduced $r'_j$ is a convergent. These facts establish the order of the endpoints and supply the missing continued-fraction input before Range II.

1. **Range I** ($b^{3n/2}\le q\le V_j$). A noncube differs from $S_j$. Its separation from $S_j$ is at least $1/(qb^{3n})$, and $24b^{-s}\le1/(2qb^{3n})$. Thus $|y-p/q|\ge1/(2qb^{3n})\ge1/(2q^3)$. The factor 2 allows exponent $3+o(1)$.
2. **Range II** ($V_j<q<D_j$). A reduced nonconvergent has $|y-p/q|\ge1/(2q^2)$ by Legendre, which is at least $q^{-3}$ for $q\ge2$. For a convergent of denominator $q$, its immediate successor has denominator $q_+\le D_j$ because $r'_j$ is a later convergent. The consecutive-convergent lower bound gives
   $$
   |y-p/q|>\frac1{q(q+q_+)}\ge\frac1{2qD_j^*}.
   $$
   The second B4 inequality gives $b^{s-9n}\ge9216=4\cdot48^2$, exactly what is needed for $V_j^2\ge 2D_j^*$. This makes the last bound greater than $q^{-3}$. The direction of the needed bound on the landmark denominator is **upper**.
3. **Range III** ($D_j\le q<b^{3s/2}$). Let $D_{j,+}$ denote the denominator of the immediate successor of $r'_j$. Applying the same consecutive-convergent lower bound to $r'_j$, together with the Padé upper error, gives
   $$
   D_{j,+}>\frac{b^{3s}}{3D_j}-D_j
   \ \ge\ \frac{b^{2s-3n}}6-2b^{s+3n}
   \ \ge\ \frac{b^{2s-3n}}{12}
   \ >\ b^{3s/2}.
   $$
   The penultimate inequality uses $b^{s-6n}\ge24$. The last uses the stronger factor 288 from B4. Therefore $r'_j$ is the sole convergent in this window. Its error exceeds $b^{-3s}>D_j^{-3}$ because $b^{9n}>12^3$ for $n\ge2$. All other reduced fractions satisfy the Legendre lower bound for nonconvergents. The equality endpoint $q=b^{3s/2}$, when integral, belongs to Range I of the next window.

The three B4 inequalities and the extra tail and primitivity conditions hold eventually for each allowed superexponential sequence. For $n_j=cj!$, integer $c\ge1$, the three left sides are $(2j-7)n_j$, $(j-8)n_j$ and $(j-5)n_j$, respectively. They are positive and increasing for $j\ge9$ and already exceed the worst right sides at $b=2$ ($12,14,18$). The extra conditions also hold there for every $b\ge2$. This proves the factorial onset beyond the checker's finite $j\le39$ window. A general superexponential sequence may postpone the onset. The delayed tail has upper exponent at most 3 by the three ranges, and the noncube landmarks give the reverse inequality. Add these details to support the claimed equality as a paper proof.

**Geometric case.** For squares and integer $\theta\ge3$ with $n_j=\theta^j$, the numerator of the log exponent is at least $3n_{j+1}\ln b-O(1)$ because $n_{j+2}\ge3n_{j+1}$ and the two errors are each $O(b^{-3n_{j+1}})$. The denominator is $(n_{j+1}+2n_j)\ln b+O(1)$. This proves the square lower bound $3\theta/(\theta+2)$, including the tested $\theta=5$ case. At $\theta=2$ the Padé tail has order $b^{-2n_{j+1}}$, so that same Padé argument does not give the stated expression. Even there $\mu_{\rm sq}(x^2)\ge2$: $x$ is irrational by separation from its truncations, and $b^{2n_j}(x^2-x_j^2)\to2x$ rules out rational $x^2$ because rational $x^2$ would put each term of this convergent sequence on one fixed rational lattice. Consecutive positive reduced square convergents would have an integer difference of squares of magnitude one in their determinant, which is impossible for positive operands. Hence infinitely many convergents are nonsquares. Restrict the direct Padé statement to its tail regime and distinguish the square denominator penalty $2n_j$ from $3n_j$ in the cubic calculation.

## F1c · Primary statements and transition transfers

**Sources checked on 2026-12-21.** Bruiltet's published pp. 244–245 and §5.4 establish the distinction in F1c-1. In the Corollary, for reduced $p/q$ with $q>0$, the absolute logarithmic height is $h=\ln\max(|p|,q)$ and the bounds are $(qe)^{-\mu}$ for $h\ge h_0$ with $(h_0,\mu)=(10^{75},10^{143})$ or $(10^{79},10^{151})$. In B′ the polynomial has coefficient height $H$. For $P=qY-p$, $d=1$ and $H=\max(|p|,q)$, and division by $q$ gives the uniform $q^{-1}(2H)^{-c}$ with $c=10^{326}(\ln2)^2$ or $10^{330}(\ln2)^2$, approximately $4.80453\cdot10^{325}$ or $4.80453\cdot10^{329}$. A′ and its two printed constants agree. The threshold-only Corollary still implies the two finite upper bounds on ordinary irrationality exponents. The four GF-501 coefficients in C2 are correct downward truncations using natural logs. [Bruiltet, published version](https://www.impan.pl/shop/publication/transaction/download/product/82616#page=2) · [GF-501](../../docs/registry/GF.toml#L8712)

Philippon's 1999 Theorem 1 uses a height with an archimedean Euclidean norm on the vector. Its Corollary 2 gives a bound for the product of the two polynomial values and explicitly states the two non-Liouville consequences. Retain this qualitative attribution, distinguish the product from individual formulas of Bruiltet and leave Philippon's constant unspecified. The 2004 survey §2.3 and the remark following Conjecture 4.15 support the historical open-problem attribution. The necessary $B\gtrsim\ln q$ in the fixed-coefficient application makes $\ln B$ cost $\ln\ln q$. The 2004 remark and the explicit 1978 measures are distinct inputs. [Philippon, pp. 113–114](https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8822.pdf#page=1) · [Waldschmidt, survey v2](https://arxiv.org/pdf/math/0312440v2)

Waldschmidt's 1978 printed p. 456 gives the $2^{60}$ bound for $e^\pi$ in **§4.1**, starting at $q>(e^\pi+1)^2$, and explicitly extends it to $3\le q<583$ via the continued fraction. The resulting measure applies for every reduced $q\ge3$. The two other formulas are correctly identified as Theorem 4.1 and Corollary 4.2. Theorems 4.1 and 4.6 use Mahler measure $M$ of the primitive minimal polynomial, with $M\ge16$ as the parameter convention. For reduced $p/q$, $M(p/q)=\max(|p|,q)$ and $h(p/q)=\ln M(p/q)$. Theorem 4.6 and the expression for $C_{22}$ on pp. 458–459 reduce at $N=1$ to $C_{22}(\ln M)(\ln\ln M)$. For $\alpha=2,\beta=\sqrt2$, use $d=2$, $h(\alpha)=\ln2$, $h(\beta)=\tfrac12\ln2$, and the real logarithm of 2. This gives $C_{22}\approx4.0734\cdot10^{19}$. A far approximation outside $|\alpha^\beta-p/q|\le|\alpha^\beta|/3$ satisfies the bound immediately here. For small measure, the rational check with $\max(|p|,q)<16$ gives $8/3$ as the closest candidate. For example, the interval $(2.6651,2.6652)$ puts $8/3$ within $0.002$ and all other such rationals farther than $0.002$, by integer comparisons. The distance to $8/3$ exceeds $0.0014$, enough for the clamp to 16. Treat these as explicit range and extension statements. [Waldschmidt, published version, pp. 447–449 and 456–459](https://doi.org/10.1017/S1446788700021431)

I checked the statements in Giraudin v1 and the scope of Nesterenko–Waldschmidt's arXiv version. The first gives the two quoted threshold claims. Its proof and ancillary verifier remain **UNVERIFIED** in this review. The latter's theorems require the indicated algebraic arguments or a simultaneous comparison and supply no standalone measure used here for $e^\pi$ or $2^{\sqrt2}$. The dossier names the rest as **UNVERIFIED**, including the Baker, Cijsouw, Chudnovsky, Philibert, Reyssat, Nesterenko algebraic-independence, Cohen–Zudilin, Matveev and Waldschmidt (2000) inputs. Preserve that label and keep the 1978 account of earlier papers as second-hand. I found no later finite-exponent result for $e^\pi$ or $2^{\sqrt2}$ in a targeted search, which leaves the claim open within the sources checked. [Giraudin v1, Theorem 1](https://arxiv.org/html/2611.01711v1) · [Nesterenko–Waldschmidt v1](https://arxiv.org/pdf/math/0002047v1)

**Run transfer and indexing.** If a run of digit $d$ fills positions $n+1,\ldots,n+L$, the comparison with an infinite tail of that digit gives Lemma R with error at most $b^{-n-L}$. Use $t$ for the last digit before a switch ($d_t\ne d_{t+1}$). In base 2, at such a $t$ the numerator $\lfloor 2^t x\rfloor+d_{t+1}$ is odd and the reduced denominator is $2^t$. From an arbitrary $n$ the reduced denominator need only divide $2^n$. The next switch after $n$ is at position $n+L$ under this convention.

- **Gamma.** For a binary run, $q\le 2^n$, $H\le (x_{\rm hi}+1)2^n$, so B′ gives $n+L<(1+c)n+K$ where $K=c\ln(2(x_{\rm hi}+1))/\ln2$. The numerical bounds $x_{\rm hi}=3.7,2.7$ are valid. At any switch $t\ge n_0=\lceil h_0/\ln2\rceil$, the Corollary gives $t_{\rm next}<\mu(t+1/\ln2)$. The B′ bootstrap from $n_0$ puts a switch past the threshold below $(1+c)n_0+K$, giving $\log_{10}$ upper endpoints about $400.8408$ and $408.8408$. These imply the clean bounds $10^{401}$ and $10^{409}$ for a switch beyond the threshold. The B′-only route from $n=1$ already guarantees a first switch below $10^{327}$ and $10^{331}$, respectively. Both routes give $\Omega(\log N)$ switches, including the quoted combined-route examples. [NIST DLMF §5.4, 5.4.7 and 5.4.9](https://dlmf.nist.gov/5.4)
- **Base 10.** The reduced denominator need not equal $10^t$, so the binary threshold shortcut fails. The sentence claiming there is no base-10 threshold transfer is too strong. Since $q\le(b-1)b^t$ and $\ln q\le\ln H$, B′ and the run lemma yield $(1+c)\ln H+c\ln2>t\ln b$. Thus the Corollary applies once $t\ln b\ge(1+c)h_0+c\ln2$, even with cancellation. It then bounds the next switch by $\mu(t+(\ln(b-1)+1)/\ln b)$. This is a delayed threshold transfer using B′.
- **BC-14.** Put $C=2^{60}$. At an arbitrary binary starting position $n\ge2$, a reduced $q\ge3$ satisfies $\ln q\ln\ln q\le(n\ln2)\ln(n\ln2)$. The published continued fraction prefix also puts $e^\pi$ more than $0.14$ from every reduced rational of denominator at most 2. Those rationals satisfy the weaker uniform estimate at $2^n$. The resulting bound is $L<Cn\ln(n\ln2)$, so the next position is bounded above by $F(n)=n+Cn\ln(n\ln2)$. Start at $n=2$ and iterate $F$. The first bound is about $7.53\cdot10^{17}$, below $10^{18}$.
- **BC-15.** Use $\lambda(n)=\ln\max(16,3.67\cdot2^n)$, since $H\le3.67\cdot2^n$ for the run approximant. The run bound is $L<C_{22}\lambda(n)\ln\lambda(n)/\ln2$. The next position is bounded above by $F(n)=n+C_{22}\lambda(n)\ln\lambda(n)/\ln2$. Start at $n=1$ and iterate this $F$. At $n=1,2$ the clamp is active. The first bound is about $1.66\cdot10^{20}$, below $2\cdot10^{20}$. The code C13 clamps but still omits $+n$, and the displayed formula omits both. Update both recurrence tables from the corrected maps.

For each of the Waldschmidt constants, the corrected map is increasing on its starting domain and satisfies $F(n)\le A n\ln n$ eventually for an effective $A$. Taking logs gives $u_{k+1}\le u_k+\ln u_k+O(1)$ and comparison with a sufficiently large multiple of $k\ln(k+1)$ yields $\log T_k=O(k\log k)$. Inverting yields $\Omega(\log N/\log\log N)$. The gamma maps are affine in the digit position, giving the logarithmic count. The erroneous $T_k^\mu$ in §4.1 would describe a power growth in denominator, while the digit index grows by a multiplicative factor. These deductions certify no positive transition density, normality or fixed discrepancy gap. The next approximation input for BC-14 and BC-15 is a finite power bound in $q$. For the Gamma values a threshold-free Corollary-scale bound would improve the small-height bootstrap, and a linear transition guarantee would require a stronger digit argument.

The package-base-to-target diff restricted to `docs/benchmarks` is empty. BC-14, BC-15, BC-19 and BC-20 retain their recorded open digit statuses and `no_barrier_recorded`.

## Checker review and Hail receipt

- **Exact coverage.** P0–P9 use integer, rational and certified real-root interval arithmetic. P2 gives 150 synthetic instances per base, P3 gives 60 coefficient comparisons per base, and P4 checks the 624 nonzero points of its integer box per base and nine factorization evaluations. P5 checks terminal subwindows through 160, with the individual starts in the receipt. P6 checks $n\le120$ at five $Q$ values. P7–P9 follow the specified coordinate boxes and eleven cycle $Q$ values. P3's exact computation is a coefficient rearrangement, and P8's maximum is the statistic in the theorem.
- **Lacunary coverage.** B1/B3 check concrete Padé identities, gcds and nonpower witnesses by integer arithmetic. B4 checks the three spacing inequalities for the configured factorial cases through $j=39$. It does not test Legendre's hypotheses for $y$, the ordering of its actual convergents or the infinite conclusion. B5's `a.bit_length() < 40` filter admits $2^{39}\le a<2^{40}$, so replace it by an explicit comparison with $2^{40}$ or relabel the output. Its row count counts convergents with a following quotient, excluding the initial partial quotient from the quotient count. The exponents are proxy values on $x_7^3$.
- **Numerical displays.** C0 uses exact rationals. C8 and C11–C14 use rounded `Decimal` evaluation, including the continued fraction of a decimal surrogate and the small-measure distance enumeration. C2–C7 and C9–C15 do not implement outward interval propagation throughout. In particular C3–C4/C9/C13 print downward-truncated logarithms of upper endpoints, and C4's ceiling of an approximate quotient need not equal the exact $n_0$. The tabulated scales have large margins, and the analytic inequalities above justify the coarse bounds. Label the recurrence numbers as displays, or certify claimed strict numerical endpoints with directed bounds. The footer is the count of successful `require` calls, which includes the decimal-surrogate comparison in C8 as well as exact mathematical checks.

I streamed the pinned Git archive of `notes/phase82/Bases` over `ssh -o BatchMode=yes hail` and extracted it to private `/tmp/p82-f1-review.F0IvzN`. Hail reported Linux `7.0.0-43-generic` and Python `3.14.4`. No WSL or `~/wave3b-timing` was used. The private directory was removed and its absence was checked.

| Command or check | Result |
|---|---|
| AST scan of `check_bases82.py` | 0 `Assert` nodes |
| `python3 -I -B check_bases82.py` | Exit 0, 5.369 s |
| `python3 -I -B -O check_bases82.py` | Exit 0, 5.412 s |
| `cmp` on both outputs and on each output against the fixture | All equal, 21,623 bytes, 112 LF bytes, zero CR bytes |
| Footer | `=== done: 7722 exact checks passed (zero assertion statements) ===` |

| Artifact | SHA-256 |
|---|---|
| `check_bases82.py` | `fd08622a82a971d11376c936e6b2b563ce44845dc4228150e702323d52586cd8` |
| `inputs.json` | `d7651158b5798f96dc4a6470e5cda40e178ad24f9dff621673fb767fff709e21` |
| Fixture and each Hail output | `b51e419f0bf3a32d1843932111ad3e793983d48fde320d322221b4ed17184291` |
