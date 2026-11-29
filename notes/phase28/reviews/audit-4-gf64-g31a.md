# Phase 28 Stage 0.3 Deep Audit 4 — GF-64, Theorem G3.1A

**Verdict — VALIDATED WITH REFINEMENTS.** The four stated bounds follow with the published exponent, including every moving window of length $H\ge N^a$ for fixed $a>1/3$ and the choice $C'=12$. The large-square error has no saving in the growing modulus. The fixed power gap above $1/3$ absorbs the full loss. The written proof needs an explicit window restriction and injectivity argument, as well as a corrected estimate for the infinite forward tail. The derivation below supplies both.

**Evidence.** G3.1A is a **Paper proof**. Shiu's published, unconditional Theorem 1 is an **External input** in part (iii). The Windows script is a **Finite certificate**. Cross-model review is not independent human peer review. [Phase 27, §3.1](../../phase27/determinants-and-external-analytic.md) · [GF-52, Theorem C5.3](../../phase26/mesoscopic-carry-correlations.md) · [G3 certificate, §5](../../../scripts/phase27_determinants_analytic.py#L1374)

## Findings

- **Critical — 0.** The squarefree split and Shiu application are uniform in the actual CRT construction. The recovery of the counts uses the stated positive slack in $C'$.
- **Major — 1. Window placement and distinctness** (Phase 27, lines 534, 539, 562–567). A block of $\lfloor H/(kM_0)\rfloor$ progression indices does not by itself put the variable word starts in the window. The start is displaced left by $V_0+\ell+1$, and distinctness also needs a bound on the variation of $V_0$. Choose candidates by $N+R\le k m_0(t)<N+H$. This loses $O(1)$ candidates relative to $H/(kM_0)$, gives wholly contained words, and lets the CRT spacing prove injectivity. Use the same restriction when averaging over starts in part (iv).
- **Minor — 1. Forward-tail cutoff** (lines 552–559). The bound $2\sqrt{2X}$ on $\tau(m_0+j)$ cannot be used uniformly for unbounded $j$. Apply the hyperbola or Shiu estimate up to $j_1$ in each regime and sum the geometric tail with $2\sqrt{m_0+j}$.
- **Minor — 2. Prime truncation and squarefree notation** (lines 547–549). Center the variance on the sum over the same primes used in the indicators. Adding back omitted planted primes changes the center by $O(1)$, which is absorbed in the final $O(T)$ error. The squarefree condition is $p^2\mid u(t)$. The elementary short-prime sum is at most $T/\lfloor L^2\rfloor$, and the displayed prime-count bound only needs an absolute implied constant.
- **Minor — 3. Slack and Shiu hypotheses** (lines 507, 553–557, 658). The cited certificate with $+\eta$ does not directly certify the displayed inequality with $+4\eta$ at the same $\eta$. Taking $\eta<1/4000$ at $C'=12$ uses the certified bound directly. For Shiu, write the length as $q_jT$, verify the reduced class and both size conditions, and record $\varphi(q_j)/q_j$ after cancellation.
- **Minor — 4. Scope of the comparison** (lines 497, 505, 569–572, 578–581). The $1/2$ comparison concerns the scale of the cited GRH-based methods. The proof establishes no general GRH barrier. The $L^3$ corollary is asymptotic. The deterministic cutoff is $o(L)$ when $\log T/(\log X/L)\to\infty$. A lower bound by a fixed multiple of $\log X/L$ gives $O(L)$, with the constant relevant to the $\eta L$ margin.

## CRT, exponent and digit transfer

Fix $k,w,C'$, and fix $a$ in part (iii). Use $x=(N+H)/k$ as a coefficient-index ceiling for moving windows, $x=N/k$ for the prefix, and $x=3X/k$ for the entire averaging range in part (iv). Write $L=\log\log x$. At each scale the difference from the theorem's $L_N$ or $L_X$ is $O_k(1/\log x)$, uniformly in the allowed windows. Thus the change to $L^2\log L$ is $o(1)$.

Put $b=1+1/\ln 2$ and choose a fixed $0<\eta<10^{-3}$ with $2(b+4\eta)^2<C'$. The construction sets $Z_0=\lfloor L^2\rfloor$, $r=L/\ln 2+O(\log L)$ with $2^r\ge(\log x)L^2$, $R=\lceil(b+2\eta)L\rceil+\ell+6$, and $S=\lfloor(R-1)/k\rfloor$. The block $P_0$ uses $r$ primes and $Q_s$ uses $R-ks$. Summing gives $K=r+SR-kS(S+1)/2=R^2/(2k)+O_k(L)$. The elementary Chebyshev bounds give $\pi(z)\asymp z/\log z$ and $\sum_{p\le z}\log p=O(z)$. In particular $\pi(Z_0)=o(K)$, and the $K$-th prime above $Z_0$ has size $\Theta_k(L^2\log L)$. Every planted prime has $\log p=2\log L+O_k(\log\log L)$. The product $P_{\rm sm}$ of primes from $5$ through $Z_0$ costs $O(L^2)$ in the logarithm. The squares on the planted blocks give

```math
\log M_0
=\left(\frac{2(b+2\eta)^2}{k}+o(1)\right)L^2\log L
\le \frac{C'-\delta}{k}L^2\log L
```

for some fixed $\delta>0$. Here $M_0=2\cdot3^W P_{\rm sm}P_0^2\prod_s Q_s^2$. This proves $M_0=x^{o(1)}$ and $kM_0/L\to\infty$. The leading threshold for this accounting is $2b^2\in[11.933518,11.933519]$. Since $L^2\log L=o(L^3)$, any positive constant in the corresponding $L^3$ form eventually suffices.

Take $W$ with binary digits $1w1$. The pairwise coprime congruences impose $m_*\equiv1$ modulo $2$ and $P_{\rm sm}$, $m_*\equiv3^{W-1}\bmod 3^W$, $m_*\equiv P_0\bmod P_0^2$, and $m_*\equiv s+Q_s\bmod Q_s^2$. With $D=3^{W-1}P_0$ and $m_0=m_*+M_0t$, each prime dividing $P_0$ has valuation exactly one in $m_0$. At each prime $p\mid Q_s$, $m_0\equiv s\not\equiv0\bmod p$ because $p>Z_0>S$, and $m_0-s$ has valuation exactly one. Consequently $\gcd(m_*,M_0)=D$, and $u=m_0/D=u_*+M't$ satisfies $M'=M_0/D$, $\gcd(u_*,M')=1$. Every prime at most $Z_0$ divides $M'$, and $M'$ retains every prime dividing $M_0$.

For a squarefree $u$ with $\omega(u)\le(1+\eta)L$, all three coefficients at $m_0$ equal $W2^{V_0}$ with $V_0=r+\omega(u)\le R-\ell-4$ for large $L$. For $1\le s\le S$ the odd primes of $Q_s$ force $2^{R-ks}\mid a(m_0-s)$, including for the signed coefficients $(1-v_2(n))\tau(n/2^{v_2(n)})$. Upon scaling $F$ by $2^{k m_0-V_0}$, each of these earlier terms is a multiple of $2^{R-V_0}$. The same holds for more distant terms because $k(S+1)\ge R$. If the forward sum weighted by $2^{-r-kj}$ is less than one, the scaled $F$ is an integer multiple of $2^{R-V_0}$ plus $W+\varepsilon$ with $|\varepsilon|<1$. The floor of $W+\varepsilon$ is $W$ or $W-1$, which have the same middle $\ell$ bits. Thus the zero-based start is $J(t)=k m_0(t)-V_0(t)-\ell-1$. With the guarded candidates from the Major finding, $N\le J(t)$ and $J(t)+\ell<N+H$, including the prefix with $N$ replaced by $0$ and $H$ by the prefix length. For good $t_2>t_1$, $J(t_2)-J(t_1)\ge kM_0-O(L)>0$.

## Squarefree and prime-factor estimates

Let $T$ be the actual number of candidates in the consecutive block of $t$'s. For each $p>Z_0$ coprime to $M'$, the condition $p^2\mid u$ selects one residue modulo $p^2$. For parts (i), (ii), and the global range of (iv), the union bound is $O(T/L^2+\sqrt{x})=O(T/L^2)$ because $T\ge\sqrt{x}L^2$ eventually. This uses even the trivial count of primes up to $\sqrt{x}$.

For part (iii), the proof does use the required two-sided split. With $B=\lfloor x^{1/3}\rfloor$, the primes $Z_0<p\le B$ contribute at most $T/Z_0+B$. For the larger primes, enclose the $u$'s in an interval of length $V\le M'T$ ending at the last $u$, with upper endpoint at most $x$. Drop the congruence and count pairs $(d,m)$ with $u=d^2m$, allowing every integer $d>B$. In $P<d\le2P$, $m\le x/P^2$. For fixed $m$ the admissible interval for $d^2$ has length at most $V/m$, and $d\mapsto d^2$ grows at rate at least $2P$ there. Hence there are at most $1+V/(2Pm)$ choices for $d$, including when $d>\sqrt V$. Summing first over $m$, then over $P=2^iB$, gives

```math
\#\{(d,m):d>B,\ d^2m\text{ in the enclosing interval}\}
\le \frac{4x}{3B^2}+\frac{V(1+\log x)}{B}.
```

The additive term is proportional to $x/B^2$ with **no modulus denominator**. Relative to $T$, the squarefree failures are bounded by

```math
O\!\left(L^{-2}+\frac{x^{1/3}}{T}
             +\frac{M'(1+\log x)}{x^{1/3}}\right)=o(1).
```

Indeed, $T\asymp H/(kM_0)$ and the last two terms are $O_{a,k}(x^{1/3-a+o(1)}+x^{-1/3+o(1)})$, uniformly in $H$ and the window start. In general progression variables with ambient ceiling $x$, window length $V\asymp M'T$ and cutoff $B$, making both $B=o(V/M')$ and $x/B^2=o(V/M')$ requires $(xM'/V)^{1/2}=o(B)$ and $B=o(V/M')$. Equivalently $V/(M'x^{1/3})\to\infty$. In raw variables this is the review's $H/(MN^{1/3})\to\infty$ condition. It holds here for every fixed $a>1/3$. The dyadic estimate also accounts for the length term $V(1+\log x)/B$ before division by $T$.

The CRT forces $3^{W-1}\mid m_0$, so the theorem concerns the reduced cofactor $u$ (or the absence of unplanted large prime squares). A residue class forcing $p^2\mid m_0$ would have zero squarefrees. After division by $D$, the CRT leaves a coprime cofactor class that excludes every prime factor of the new modulus. The large-pair bound uses no coprimality hypothesis once the congruence is dropped.

For the shifted Turán–Kubilius step, let $Y=T^{1/3}$ and $\mu=\sum_{Z_0<p\le Y,\ p\nmid M'}1/p$. The first moment for each prime is $T/p+O(1)$, and for each pair of distinct primes it is $T/(pp')+O(1)$. Expanding the square of the centered sum gives the diagonal main term $T\sum_p (1/p)(1-1/p)$, zero off-diagonal main terms, and total error $O(Y^2)$ with absolute constants. The reciprocal-prime estimate $\sum_{p\le z}1/p=\log\log z+O(1)$ is elementary here. For example $\log(\lfloor z\rfloor!)=\sum_{n\le z}\Lambda(n)\lfloor z/n\rfloor$, the error from removing floors is $O(z)$ by Chebyshev's bound, and removing the convergent prime-power contribution and applying partial summation gives this estimate. Thus the variance is $O(TL)$. Also $\omega_{>Y}(u)\le3\log x/\log T=O(1)$ on these polynomial-size candidate blocks, uniformly for fixed $a$ in (iii). Chebyshev's inequality then makes the excess $\omega(u)>(1+\eta)L$ occur at most $O_\eta(T/L)$ times. Part (iv) uses this argument on the global candidate block.

## Divisor averages and all forward shifts

For $g_j=\gcd(m_*+j,M_0)$ write $m_0+j=g_jv_j(t)$, with $v_j$ a reduced progression of step $q_j=M_0/g_j$. The factor $\tau(g_j)$ bounds the cost of $\tau(m_0+j)\le\tau(g_j)\tau(v_j)$ even when the two arguments share primes. For $j\le Z_0-S$, the planted primes cannot divide $j$ or $s+j$, and the small-prime part of $g_j$ divides $j+1$. Hence $\tau(g_j)\le2(W+1)(j+1)$. Up to $Z_0^2-S$, each of $j,s+j$ has at most one prime factor exceeding $Z_0$, giving $\tau(g_j)\le 2(W+1)(j+1)3^{S+1}$. Above that cutoff use $\tau(g_j)\le\tau(M_0)=\exp(O(L^2\log L))$. The last two ranges have geometric weights starting, respectively, at $j\asymp L^2$ and $j\asymp L^4$. Summing these bounds gives $\sum_{j\ge1}\tau(g_j)2^{-kj}=O_{k,w}(1)$.

Use $j_1=\lceil 4\log x/(k\ln 2)\rceil$ in all regimes. For $j\le j_1$, $v_j(t)\le2x$ eventually. In (i), (ii) and the global block of (iv), the divisor hyperbola bound gives $2\sum_{d\le\sqrt{2x}}(T/d+1)=O(T\log x)$. Indeed a divisor $d$ sharing a prime with $q_j$ cannot occur and every other $d$ gives a single class modulo $d$. This estimate retains the same constant as the shift and modulus vary.

In (iii), write the block exactly as the reduced class in $(x_j-y_j,x_j]$, with $x_j=v_j(t_{\rm last})\asymp_k x/g_j$ and $y_j=q_jT\asymp H/(kg_j)$. The left endpoint is positive because $m_0(t_{\rm first})\asymp_k x$ and $M_0=x^{o(1)}$. Uniformly for the relevant $j$, $x_j=x^{1-o(1)}$, $y_j\ge x^{a-o(1)}$, and $q_j\le x^{o(1)}$. Taking $\alpha=1/4$ and $\beta=a/4$ gives Shiu's size conditions $x_j^\beta<y_j\le x_j$ and $q_j< y_j^{1-\alpha}$. The original statement uses $0<\text{residue}<q_j$. Here $q_j>1$ eventually. Indeed $Q_1\ge (Z_0+1)^{R-k}>j_1+1$ for large $x$, and $Q_1\mid g_j$ would imply $Q_1\mid j+1$. The divisor function satisfies $\tau(p^e)=e+1\le2^e$. It also satisfies $\tau(n)\ll_\epsilon n^\epsilon$ by using $e+1\le p^{\epsilon e}$ for $p\ge2^{1/\epsilon}$ and bounding the ratio over exponents at the finitely many smaller primes. [Shiu (1980), Theorem 1, p. 163](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0313/LOG_0015.pdf#page=3)

Every prime factor of $q_j$ is at most $x_j$. Applying the reciprocal-prime estimate and $\log(1-1/p)=-1/p+O(p^{-2})$ gives

```math
\exp\!\left(\sum_{p\le x_j,\,p\nmid q_j}\frac{2}{p}\right)
\ll (\log x_j)^2\left(\frac{\varphi(q_j)}{q_j}\right)^2.
```

Thus Shiu's upper bound is $O_a\big(T\log x_j\,\varphi(q_j)/q_j\big)=O_{a,k}(T\log x)$, with no hidden residue or modulus dependence. Shiu is used for $\tau(v_j)$ in the forward tail only. The elementary split handles squarefree failures and the elementary second moment handles $\omega(u)$.

For $j>j_1$ the absolute forward sum at each candidate is bounded before normalization by

```math
\sum_{j>j_1}2\sqrt{x+j}\,2^{-kj}
\ll_k(\sqrt x+\sqrt{j_1+1}+1)\,2^{-kj_1}
=O_k(x^{-7/2}).
```

This follows by writing $j=j_1+h$ and summing the geometric weights against $1+\sqrt h$. Combining the ranges, the total sum over candidates with the extra $2^{-r}$ factor is $O(T(\log x)2^{-r})=O(T/L^2)$. Markov's inequality bounds the number of forward-tail failures by the same quantity.

## Window counts and quantifiers

In (i), $T=N/(kM_0)+O(1)$ for the guarded prefix. In (ii), the slack in $\log M_0$ gives $T/(\sqrt{x}L^2)\to\infty$ uniformly at and above the stated window threshold. In (iii), $T\asymp H/(kM_0)\ge x^{a-o(1)}$. Each block loses $o(T)$ candidates. For large scales at least $H/(2kM_0)$ remain in moving windows, or $N/(2kM_0)$ in the prefix. The slack absorbs $2k$ and gives the claimed exponent in each bound.

For (iv), form one bad set $\mathcal B$ among the global progression candidates with $X\le k m_0(t)<3X$. The global polynomial-size block gives $|\mathcal B|=O_{k,w,C'}(X/(kM_0 L_X))$. Fix a length $H$ in the stipulated range. Each bad candidate can belong to at most $H+1$ guarded windows starting at integers in $[X,2X]$. Hence the sum of bad-candidate counts over starts is $O(HX/(kM_0 L_X))$. Markov at $H/(4kM_0)$ gives $O(X/L_X)$ exceptional starts, with a constant uniform in $H$. The nominal candidate count is $H/(kM_0)+O(1)$, and the lower bound on $H$ plus modulus slack implies $H/(kM_0)\to\infty$ uniformly. Subtracting the bad count leaves at least $H/(2kM_0)$, which suffices as above. The statement quantifies $\forall H\,\exists\mathcal E(X,H)$. The double count and Markov step control this set for each $H$. A single common exceptional set would require a further argument.

## Windows verification

Ran `python -B scripts/phase27_determinants_analytic.py` in Windows PowerShell. Exit code $0$. The script reported **5,086** zero-float assertions, comprising **5,035 exact**, **47 enclosure**, and **4 consistency** checks. Section 5 covers the constant, toy gcd and planting computations, and nine finite square-divisor bounds. The analytic estimates above establish the uniformity. A separate exact rational check using the script's lower enclosure for $\ln 2$ also verified $2(b+4/1000)^2<12$. [Certificate implementation](../../../scripts/phase27_determinants_analytic.py#L1374)
