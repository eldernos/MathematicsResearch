# Quadratic digit counts and the range of an unrestricted additive 2-basis

1. **Desired conclusion.** Determine the least squared mass $\beta_2$ of a positive Borel measure $\mu$ on $[0,1]$ whose convolution square dominates $\sigma=dt|_{[0,1]}$, and bound the largest interval $[0,n(k)]$ of integer sums from $k$ nonnegative integers including zero.
2. **Strongest established input.** Phase 51 gives $110369/100000<\beta_2\le4/\pi$, with equality to the upper endpoint in the optimization over nonincreasing densities and an arbitrary atom at zero. Its quadratic-digit theorem gives $\liminf C_e(N)/\sqrt N\ge\sqrt{\kappa(q)\beta_2}$ for each binary digit. [Interval transfer and Abel comparison](../phase51/w1-a1-quadratics-extremal-sol.md) · [Quadratic projection](../phase51/w2-exchange-quadratics-degree-d-astra.md)
3. **First missing implication.** For unrestricted $\mu$, positivity of $\mu*\mu-\sigma$ has yet to imply the Abel mass bound. In the finite-basis application one must first account for sums represented only on the diagonal before treating the residual as positive.
4. **Proposed new arithmetic input.** Keep the arguments of the first four even Fourier coefficients. In each angular sector a real projection bounds the corresponding modulus from above. The discrete version uses quarter-shifted basis elements, so every target sum lands at the midpoint of a uniform cell.
5. **Smaller result worth keeping.** **Paper proof** with **Finite certificate** gives $\beta_2>28621/25000$, $n(k)+1<(12500/28621)(k^2+4k)$, and a binary digit liminf greater than $\sqrt{28621/12500}$ in the monic case. The unrestricted limsup of $n(k)/k^2$ is strictly below $12500/28621=0.4367422521\ldots$.
6. **Closest previous attempt and its exact countermodel.** Phase 51 bounds every even mode of a positive excess of mass $d$ separately by $d$. The single measure $d\delta_{1/8}$ saturates all those modulus bounds simultaneously, while prescribing their arguments. This is a countermodel to improving the individual modulus cap from positivity alone. It need not be the excess of an admissible convolution square. On the primal side the one-bin relaxation of Phase 51 also admits mass $1$ at zero. Its square gives zero mass to $(0,1]$.

## Phase 51 audit and the Fourier comparison

**Paper proof.** For a positive finite $\mu$ supported on $[0,1]$, put $m=\mu([0,1])$, $\nu=\mu*\mu$, and $\widehat\lambda(f)=\int e^{i\pi ft}\,d\lambda(t)$. Write $\widetilde\mu$ for reflection through zero. Integration of $\cos(\pi ft)$ against $\mu*\widetilde\mu$ gives $|\widehat\mu(f)|^2=|\widehat\nu(f)|$ for every real $f$. The difference measure is positive, supported on $[-1,1]$, and has mass $m^2$. Suppose
$$
 W(t)=a+\sum_{\ell=1}^{6}p_\ell\cos(2\pi\ell t)-\sum_j w_j\cos(\pi f_jt)\ge0
 \qquad(-1\le t\le1)
$$
with nonnegative weights. Let $G_0(t)=\sum_j w_j s_j\cos(\pi[f_j(t-1/2)+h_j/8])$ with $s_j=\pm1$. The projection of a complex number onto a unit vector is bounded above by its modulus. Therefore
$$
 \int G_0\,d\nu\le\sum_j w_j|\widehat\nu(f_j)|
 \le a m^2+\sum_\ell p_\ell|\widehat\nu(2\ell)|.
 \tag{1}
$$
Admissibility means that $\rho=\nu-\sigma$ is positive on all of $[0,2]$, including its atoms, since $\sigma$ vanishes outside $[0,1]$. Set $d=m^2-1$. At $2\ell\ne0$, the transform of $\sigma$ vanishes, giving $|\widehat\nu(2\ell)|\le d$. If $L$ bounds $a+\sum p_\ell-G_0$ above on $[0,2]$, (1) gives $\int G_0\,d\sigma-a\le Ld$.

**Finite certificate.** The new verifier imports neither predecessor. Using the Phase 51 data, it checks $W$ on the full difference interval by evenness, and checks $a+\sum p_\ell-G_0\le1000200$ on the full sum interval. It bounds each signed integral by integrating its centered cosine explicitly. At frequency 3 the two negative signed projections have lengths $A=69336$, $H=50540$ and angle $\pi/8$ between them. Replacing $A$ by $A+2260$ in $G_0$ is permitted because
$$
 (A+2260)^2+H^2+2(A+2260)H\cos(\pi/8)<(A+H)^2 .
$$
Thus the original negative weight $A+H$ in $W$ still pays for their combined projection. The increment is $+2260\sin(3\pi t)$. Its integral is $4520/(3\pi)>0$, and $L=1000200+2260$ suffices. The certified numerator exceeds $10369L/100000$. This gives a uniform strict separation, including when an infimum is taken. **The Phase 51 quadratic certificate and the coordinator's weak-limit inequality below are proved as written.** The Fourier identity, sign of the combined projection, range of both envelopes, integral normalization, and strict margin pass. The original W1 verifier and the original W2 quadratic routine also ran successfully at the revision recorded below. [Original W1 checker](../../scripts/phase51_a1_quadratics_extremal_sol.py) · [Original W2 checker](../../scripts/phase51_w2_exchange_astra.py)

## A stronger certificate from the arguments of the even modes

**Paper proof.** For each $\ell=1,\ldots,4$, put the argument of $\widehat\nu(2\ell)$ in one of eight closed sectors centered at $\theta_\ell=j_\ell\pi/4$, of half-width $\pi/8$. A boundary point may take either adjacent index, and a zero may take any index. With $c=10824/10000>\sec(\pi/8)$, each selected mode satisfies
$$
 |\widehat\nu(2\ell)|\le c\,\Re(e^{-i\theta_\ell}\widehat\nu(2\ell)).
$$
A row uses a prefix of these four indices, of length $r$. Put
$$
 P=\sum_{\ell>r}p_\ell,\qquad
 \Gamma(t)=G_0(t)-c\sum_{\ell\le r}p_\ell\cos(2\pi\ell t-\theta_\ell).
$$
Equation (1) now gives $\int\Gamma\,d\nu\le am^2+Pd$. All subtracted modes integrate to zero against $\sigma$. Let $I$ be a certified lower bound on $\int G_0\,d\sigma$, $L>0$ an upper bound on $a+P-\Gamma$, and $U$ an upper bound on $\Gamma$, both on $[0,2]$. Positivity of $\rho$ yields
$$
 I-a\le Ld,\qquad m^2\ge1+(I-a)/L .
 \tag{2}
$$
The choice of row depends on the actual measure. Every measure has an applicable row.

**Finite certificate.** The 85 rows in the verifier consist of 5 prefixes of length 1, 19 of length 2, 37 of length 3, and 24 of length 4. The checker enumerates all $8^4=4096$ full index tuples and checks that each has exactly one recorded prefix. The six even weights in a row correspond to positive frequencies $2,4,\ldots,12$. Each triple $(F,h,w)$ encodes $f=F/4$, centered phase $h\pi/8$ and weight $w$. The sign is $(-1)^{\lfloor F/8\rfloor}$. All $F$ in these triples are positive, less than 48, and indivisible by 8. The program multiplies raw weights by 10000 to keep the sector corrections integral. For discovery, a linear program maximized the signed integral minus $a$, with $W\ge0$ and $a+P-\Gamma\le1$ imposed on meshes of width $1/180$. It used quarter-integer frequencies below 12 and centered phase indices $-2,\ldots,2$. A sector with objective at most $0.145$ was subdivided in the next even frequency, through depth four. The raw weights were rounded to the nearest multiple of $10^{-4}$ and rescaled to integers. Only the resulting integer lists and their exact continuous replay enter the proof. [Standalone verifier and all coefficients](../../scripts/phase52_q2_extremal_bases_astra.py)

For a signed centered cosine of frequency $f$, its integral with its weight included is
$$
 w s\,\frac{2\sin(\pi f/2)}{\pi f}\cos(\pi h/8).
$$
Both $s\sin(\pi f/2)$ and $\cos(\pi h/8)$ have certified positive lower enclosures. The lower enclosure on the sum is $I$. For the two pointwise inequalities the checker computes certified extrema of a trigonometric sum $T$ on a mesh of width $1/1024$. Linear interpolation between adjacent nodes incurs error at most $\|T''\|_\infty/(8\cdot1024^2)$, by the two-node interpolation remainder. Each term of weight $v$ and frequency $F/4$ contributes at most $10|v|F^2/16$ to $\|T''\|_\infty$. The cosine table uses symmetries to reduce to $[0,\pi/2]$, a degree-20 Taylor polynomial (the odd Taylor terms vanish, so the remainder starts at degree 22), and integer rounding at scale $10^{12}$. Machin's identity with alternating arctangent bounds encloses $\pi$ between consecutive multiples of $10^{-15}$. The resulting absolute cosine error is below $2\cdot10^{-12}$, including rounding. These margins apply uniformly between all nodes and are subtracted or added in the unfavorable direction.

The checker chooses $a$ by rounding up a bound for minus the minimum of $W-a$, and $L$ by rounding up $a+P-\inf\Gamma$ using the certified enclosure. For example, the weakest row is the prefix $12$ with phase centers $\pi/4,\pi/2$. It gives $a=30824147,\ P=12200000,\ L=100023556,\ \lfloor I\rfloor=45312396$, yielding $1+(I-a)/L > 1.14484837$, which exceeds $B = 28621/25000 = 1.14484$ by a deliberate tight margin of $8.37\cdot 10^{-6}$. Across every row,
$$
 \min\{1+(I-a)/L\} > B=\frac{28621}{25000},\qquad
 \max\{(P-a+L+U)/L\}\le4 .
 \tag{3}
$$
The minimum of finitely many certified lower bounds strictly exceeds $B$, so (2) proves $\beta_2>B$ without an attainment assumption. The second inequality supplies the finite diagonal error.

**Paper proof, quadratic digits.** Let $A=2^s q>0$ be the leading coefficient of the primitive minimal polynomial of a real quadratic irrational $\alpha$, with $q$ odd. Define $\kappa(q)$ as $2/q$ times the least mean of a cycle of doubling modulo $q$, using $1,\ldots,q$ as representatives. Write $C_e(N;\alpha)$ for the number of occurrences of $e$ in the first $N$ fractional binary digits. The Phase 51 interval theorem and its weak-limit normalization give, for each $e=0,1$,
$$
 \liminf_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}
 \ \ge\sqrt{\kappa(q)\beta_2}>\sqrt{\frac{28621}{25000}\kappa(q)} .
$$
For $A$ a power of two, $\kappa(1)=2$, giving $\sqrt{28621/12500}=1.51316886\ldots$, in particular for $\sqrt2$ and the golden ratio. The general digit transfer uses **External input** from Ridout's dyadic approximation theorem. **No permanent benchmark status changes (`BC-01`–`BC-04` and `BF-22` remain Open for normality, frequency, and discrepancy).** The convolution and finite-basis inequalities use no Diophantine approximation theorem. [Phase 51, interval (1) and its weak limit](../phase51/w1-a1-quadratics-extremal-sol.md) · [Ridout](https://doi.org/10.1112/S0025579300001182)

## The independent finite-basis transfer

**Paper proof.** Let a finite set $A\subset\mathbb Z_{\ge0}$ cover every integer in $[0,n]$ by two summands, allowing repetition. Write $N=n+1$, $A'=A\cap[0,n]$, $k'=|A'|\le k=|A|$. By nonnegativity every representation of a target uses $A'$. For $0\le j<N$, the number $r_j$ of ordered representations in $(A')^2$ satisfies
$$
 r_j+\mathbf1_{\{j\in2\cdot A'\}}\ge2,\qquad 2\cdot A'=\{2x:x\in A'\}.
$$
Indeed an unequal pair contributes two orders. The sole equal pair in its column contributes one order. There are at most $k'$ diagonal columns, including zero. Let $y_j=(j+1/2)/N$ and put
$$
 \mu_N=\frac1{\sqrt{2N}}\sum_{x\in A'}\delta_{(x+1/4)/N},\quad
 \sigma_N=\frac1N\sum_{j=0}^{N-1}\delta_{y_j},\quad
 E_N=\frac1{2N}\sum_{0\le j<N,\ j\in2\cdot A'}\delta_{y_j}.
$$
The basis support lies in $[0,1]$. Its square $\nu_N=\mu_N*\mu_N$ places mass $r_j/(2N)$ at $y_j$, including positive mass beyond the target if appropriate. Thus $\rho_N=\nu_N+E_N-\sigma_N\ge0$, with $e=E_N(\mathbb R)\le k'/(2N)$. These exact positions handle both endpoints without rounding.

For the asymptotic assertion take extremal ranges along a sequence $k\to\infty$ for which $n(k)/k^2\to\tau=\limsup n(k)/k^2$. The unordered-pair count $N\le k(k+1)/2$ bounds this ratio and ensures that a maximal integer range exists. If $\tau=0$, the result follows at once. Otherwise $N\to\infty$, $e\to0$, and the measures have bounded mass. On the compact interval pass to a further subsequence along which $\mu_N$ converges weakly to $\mu$ and $k'/\sqrt{2N}$ converges. Product measures converge weakly by uniform approximation with finite sums of products of continuous functions, hence their pushforwards under addition converge to $\mu*\mu$. Integrating any nonnegative continuous test on $[0,2]$ in $\nu_N+E_N\ge\sigma_N$ gives $\mu*\mu\ge\sigma$, since midpoint sums converge to the integral and $E_N$ vanishes in mass. Testing the constant function gives
$$
 \sqrt{\beta_2}\le \mu([0,1])=\lim\frac{k'}{\sqrt{2N}}
 \le\lim\frac{k}{\sqrt{2N}}=\frac1{\sqrt{2\tau}} .
$$
Consequently $\tau\le1/(2\beta_2)<12500/28621$. Using only the Phase 51 certificate gives the proposed strict $50000/110369=0.4530257590\ldots$.

**Paper proof, finite inequality.** Suppose $N\ge7$. For $1\le\ell\le6$, $\widehat{\sigma_N}(2\ell)=0$ by the sum of a full set of $N$-th roots at a nontrivial character. Put $m=k'/\sqrt{2N}$, $d=m^2-1$. The positive residual has mass $d+e$. Unselected even modes have $|\widehat{\nu_N}(2\ell)|\le d+2e$ by $\nu_N=\sigma_N+\rho_N-E_N$. For selected modes choose the sector of $\widehat{\nu_N}(2\ell)$ itself. Applying (1) gives
$$
 \int\Gamma\,d\nu_N\le am^2+P(d+2e).
$$
The projected even terms have zero $\sigma_N$-integral. For each individual signed cosine mode of frequency $f=F/4$ ($F\le47$), integration over each cell $[j/N,(j+1)/N]$ satisfies the exact identity $\int_{j/N}^{(j+1)/N}\cos(\pi[f(t-1/2)+h/8])\,dt = N^{-1}(\sin x/x)\cos(\pi[f(y_j-1/2)+h/8])$ with $x=\pi f/(2N)$. Summing over $j=0,\dots,N-1$ shows that the midpoint sum equals $(x/\sin x)$ times the continuous integral over $[0,1]$ for each term separately. Since $f/(2N)\le47/56<1$ for every $N\ge7$, we have $0<x<\pi$ and $x/\sin x>1$; because every individual term's integral over $[0,1]$ is certified positive, its midpoint sum is at least its continuous integral, even when individual midpoint values change sign. Summing gives $\int\Gamma\,d\sigma_N\ge I$. The bounds $a+P-L\le\Gamma\le U$ now give
$$
 I+(a+P-L)(d+e)-Ue
 \le\int\Gamma\,d\nu_N\le a(1+d)+P(d+2e).
$$
This argument allows $d<0$. Rearranging gives $I-a\le Ld+(P-a+L+U)e$. Equation (3) implies $B<m^2+4e\le(k'^2+4k')/(2N)$. For $N\le6,\ k'\le2$ use the unordered-pair count. For $N\le6,\ k'\ge3$, $k'^2+4k'\ge21>12B$. This proves for **every** $k\ge1$
$$
 n(k)+1<\frac{12500}{28621}(k^2+4k).
$$
It also proves $k>\sqrt{2B(n+1)+4}-2$ for any basis covering $[0,n]$. The verifier checks the universal coefficient and the three small-range comparisons. Its 1024 small-set checks are regressions for the pair and endpoint conventions.

## Nonmonotone competitors and an extension of Abel optimality

**Paper proof.** If $\mu=a\delta_0+f\,dt$ with rational step heights $c_i$ on intervals $I_i$, the atomic part of the square is $a^2\delta_0$. Its absolutely continuous part has density
$$
 2af(t)+\sum_{i,j}c_ic_j\,|I_i\cap(t-I_j)|.
$$
The overlap changes slope only at sums of endpoints. Split $[0,1]$ at all endpoints and their pairwise sums in the interval. On each resulting open cell the displayed density is affine. Both one-sided values taken **from within that cell** must be at least one. This is equivalent to domination as measures since individual endpoints have Lebesgue mass zero. The atom at zero cannot compensate for a deficit on its right.

**Finite certificate.** On an equal $J$-cell mesh write $b_{-1}=0,\ b_s=\sum_{i=0}^s c_i c_{s-i}$ for $0\le s<J$. The two one-sided densities on cell $i$ are $2ac_i+b_{i-1}/J$ and $2ac_i+b_i/J$. The verifier also has an independent overlap-length implementation for arbitrary rational endpoints. On thirds, $a=1/2,\ c=(1,3/2,0)$ passes every left endpoint but falls to $3/4$ at $1^-$. With $a=1/3,\ c=(1,3/2,1/2)$ every right endpoint passes, but $0^+$ gives $2/3$. A positive unequal-mesh check uses $a=1/2$, breakpoints $0,1/3,3/4,1$, and heights $1,7/8,1$, splitting also at $2/3$.

For $(J,H)=(3,12),(4,8),(5,6)$, enumerate every shape $a=u/J,\ 1\le u\le H,\ 0\le c_i\le H$ with integer $u,c_i$, retaining every density having at least one strict rise. Duplicate proportional shapes count as separate parameter tuples. If $b$ is the minimum of the $2J$ one-sided values, a shape with $b>0$ has optimal squared mass $(u+\sum c_i)^2/(J^2 b)$ under common rescaling by any positive real. If $b=0$ it cannot be scaled to feasibility. Of 179694 tuples, 167502 have a rise and 124492 can be scaled. The best squared mass is $529/360>4/\pi$, at $J=5,\ u=6,\ c=(6,3,4,2,2)$. The search excludes only the specified finite collection of rays.

A finer, genuinely nonmonotone rational example has $J=128,\ a=1/16$. Start the zero-indexed cell $i$ with height $8\binom{2j}{j}/4^j,\ j=\lfloor(i+1)/2\rfloor$, then increase the height on cell 2 by $1/1024$. The first three heights are $8,4,4+1/1024$. All 256 one-sided values are checked, with minimum exactly one. The separate convolution atom has mass $1/256$. The squared total mass of the 128-cell measure is strictly between $1.278220$ and $1.278221$, above $4/\pi$.

**Paper proof, larger class.** Let $\lambda=u(t)\,dt,\ u(t)=(\pi t)^{-1/2}$ on $(0,1]$. Then $\lambda*\lambda=\sigma$ on $[0,1]$ by the beta integral, and $\lambda([0,t])=2\sqrt{t/\pi}$. Suppose $\mu=a\delta_0+f\,dt$ is feasible and $g=f+u$ has a nonincreasing representative. The positive reciprocal-kernel lemma in the Phase 51 Abel proof applies directly to $H=\mu+\lambda=a\delta_0+g\,dt$, after extending the density by zero past 1. It gives a positive locally finite $K$ supported on the nonnegative ray, with $K*H=dt$ on that ray (Laplace transform $1/s$). Therefore
$$
 K*(\mu*\mu-\lambda*\lambda)=dt*(\mu-\lambda)
 =\big(\mu([0,t])-\lambda([0,t])\big)\,dt .
$$
The left side is positive on $[0,1]$. Continuity on $(0,1]$ gives $\mu([0,t])\ge2\sqrt{t/\pi}$ throughout. Thus the infimum in this enlarged class is exactly $4/\pi$. It contains every previously allowed density. It also contains the feasible example $a=1/2,\ f(t)=1+\min(t,1-t)/8$, which rises and falls. Indeed $2af\ge1$ and $u'(t)=-1/(2\sqrt{\pi}\,t^{3/2})<-1/8$. [Positive reciprocal-kernel lemma and construction](../phase51/w1-a1-quadratics-extremal-sol.md)

**Paper proof, arbitrary late perturbations.** Suppose a feasible positive measure agrees with $\lambda$ on $[0,1/2)$. The signed difference $\eta=\mu-\lambda$ is supported on $[1/2,1]$, hence $\eta*\eta$ vanishes on $[0,1)$. There $2\lambda*\eta=\mu*\mu-\lambda*\lambda\ge0$. Convolving again with the positive $\lambda$ gives $2\,dt*\eta\ge0$ on $[0,1)$, so $\eta([0,t])\ge0$ almost everywhere there. Right continuity gives this at every $t<1$. At $1$ take the left limit and add $\mu(\{1\})\ge0$. This gives the same Abel mass bound even for arbitrary singular changes on the second half. A sub-Abel witness would have to change the initial half. **Open.** Whether the unrestricted infimum equals $4/\pi$, and the sharp unrestricted basis-range coefficient, remain unresolved.

## Priority and the numerical benchmark

**External input.** The unrestricted problem here has $0\in A$ and permits repeated summands. A list of $s$ positive stamp denominations with at most two stamps has the same attainable positive values after adjoining zero and allowing exactly two summands, with $k=s+1$. A first missing value is $n+1$ in our convention. Both shifts matter in finite formulas and disappear after division by $k^2$. Requiring a basis to cover through $2\max A$ defines a restricted basis. Negative denominations, coverage modulo a group, and covering an interval by differences change the family of feasible sets. The direction of a range bound reverses on passage to a minimum required cardinality.

- **Earlier journal upper bounds.** Yu (2009), Theorem 1.1, gives $0.46972$ for unrestricted bases (quoted from Alzahrani's table; full AMS text unavailable to reviewer). His separate Theorem 1.2 concerns restricted bases. Habsieger (2014) gives $0.46906$ (quoted via secondary table). Yu (2015), *JNT* **156**, 95–104, is the strongest applicable peer-reviewed upper benchmark identified here, with coefficient $0.4585$ (nonnegative interval convention from the publisher abstract; full publisher text unavailable; the numerical constant $0.4585$ is corroborated via Kohonen's arXiv v2 introduction, Alzahrani's thesis table, and Faust–Tait Theorem 1.2's lower cardinality form $h!/(1-\epsilon_h)$ with $\epsilon_2=0.0830$, reciprocal $0.9170/2$). Yu's 2009 Lemmas 2.1–2.2 already compare the Fourier transforms of sums and differences and allow an $O(k)$ diagonal error. Güntürk–Nathanson already give a finite quadratic upper estimate with linear remainder. The point of the present finite inequality is its improved leading coefficient and explicit diagonal correction. [Yu 2009](https://doi.org/10.1090/S0002-9939-08-09430-6) · [Habsieger](https://doi.org/10.1090/S0002-9947-2014-06357-5) · [Yu 2015](https://doi.org/10.1016/j.jnt.2015.04.007) · [Kohonen, p. 1](https://arxiv.org/pdf/1606.04770v2#page=1) · [Faust–Tait, Theorem 1.2](https://arxiv.org/html/2507.23627v1#S1) · [Güntürk–Nathanson](https://cims.nyu.edu/~gunturk/gunturk_nathanson.pdf)
- **Stronger historical claim in a thesis.** Sultan M. Alzahrani, Kent State, December 2016 (inspected directly against the OhioLINK PDF), Theorem 1.1 states $0.45504$. Section 6, printed p. 21, ends at $0.4550452314$, which is greater than the stated upper bound. There is a second, larger discrepancy. Writing $B_{\rm th}$ for the quantity the thesis denotes by $B$ (to avoid confusion with our $B=28621/25000$), for the sine polynomial $T(t)=\sum b_{2j+1}\sin((2j+1)\pi t)$ on pp. 19–21 the displayed definition of $B_{\rm th}$ gives $\int_0^1T=B_{\rm th}/2$. Thus the continuous maximum $M$, or the limit of the increasingly fine grid maxima used there, is at least $B_{\rm th}/2$. The given $B_{\rm th}=0.6412020796$ forces $M\ge0.3206010398$, whereas the final page prints a single grid evaluation $H=0.0910416766417302$ rather than a maximum. Using $H$ as $M$ in (6.6) cannot certify the conclusion. With the other printed parameters the right side of (6.6) increases with $M$ because $B_{\rm th}>a_0$. Already at $M=B_{\rm th}/2$ it exceeds $0.45933$ (above Yu's $0.4585$). This identifies a gap in the printed calculation. The historical claim predates this work even though that calculation fails. Finch (2024, arXiv v4 §2.20, p. 26) cites the thesis and repeats $0.45504$, counting the first missing integer. The thesis also attributes a conjecture of $\pi/8$ for the range coefficient to an unpublished note of Kevin Ford motivated by a continuous analogue. That note and its precise continuous hypotheses were unavailable. Equality $\beta_2=4/\pi$, if proved, would only give the upper direction of that discrete conjecture. [Thesis pp. 3, 19–21](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=kent1479595346428957&disposition=inline) · [Finch v4, p. 26](https://arxiv.org/pdf/2001.00578v4#page=26)
- **Constructions and adjacent results.** Kohonen's 2016 preprint, published in *JNT* **174** (2017), 518–524, constructs bases giving $\liminf n(k)/k^2\ge85/294$. Its numerical upper comparator is credited to Yu. Kohonen–Koivunen–Rajamäki (2018), §6.1, use $0.45851$ and $0.41983$ for the unrestricted and restricted one-dimensional inputs to their planar bounds (reported from the arXiv preprint; not re-fetched during review). The latter number cannot be used for all bases. Faust–Tait's 2025 improvement in the lower bound on required cardinality applies for sufficiently large $h$. A finite cyclic basis and a symmetric array with a contiguous sum co-array impose different conditions. Kravitz's continuous correspondence for generalized difference sets concerns $A-A$ and $f*\widetilde f$. These results give no competing unrestricted upper coefficient here. [Kohonen v2](https://arxiv.org/pdf/1606.04770v2) · [Journal publication](https://doi.org/10.1016/j.jnt.2016.11.011) · [Planar bases, §6](https://arxiv.org/pdf/1711.08812) · [Faust–Tait](https://arxiv.org/html/2507.23627v1) · [Symmetric arrays](https://doi.org/10.1109/TSP.2021.3057982) · [Generalized difference sets](https://doi.org/10.4064/aa200903-12-1)

**Search scope and priority.** On 2026-12-05 (America/Chicago) I checked publisher and arXiv records, the OhioLINK primary PDF, English title and author searches, and the terms “unrestricted finite additive 2-bases”, “postage stamp”, “range”, “minimum cardinality”, “continuous analog”, “0.4585”, and “0.45504”. A second pass enumerated the forward-citation lists returned by OpenAlex and Semantic Scholar for Yu 2015, Kohonen and Alzahrani, merging duplicate planar-paper entries. For Yu, the two indexes returned seven and eight citing records, respectively. For the thesis, OpenAlex returned Finch and Semantic Scholar returned none. The additional hits concerned Nathanson's structure problems, algorithms for local/global postage stamps, counting bases, upper Buck density, finite groups, symmetric arrays, a research-problems book, Finch's errata and an unrelated cryptography index hit. The targeted author and subject searches also found Faust–Tait and the 2026 counting paper. The direct overlap of the $0.436742\ldots$ bound with prior results is **apparently new within the stated search scope**. The Fourier sum/difference method and the continuous analogy have earlier antecedents. Citation indexes can omit theses, manuscripts, non-English sources and recent papers. Historical priority beyond this coverage remains open. Cross-model review is not independent human peer review. [OpenAlex, Yu citations](https://api.openalex.org/works?filter=cites:W964999425&per_page=100) · [Semantic Scholar, Yu citations](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.jnt.2015.04.007/citations?fields=title,year&limit=100) · [Nathanson](https://arxiv.org/abs/2605.26425) · [Colisson Palais et al.](https://arxiv.org/abs/2601.21423) · [Weltge–Zyhalko](https://arxiv.org/abs/2605.19449)

## Verification

**Finite certificate.** The independent checker has no third-party dependency or input data file. Its embedded syntactic AST audit rejects assertions, true division, inexact literals, and float/complex constructors (line-by-line review in `r1-q2-extremal-bases-review-opus.md` independently confirmed zero float paths). Both runs on Windows 11 AMD64, CPython 3.13.13, exited zero with empty stderr. In a subprocess byte capture they produced identical 490-byte LF-terminated stdout. The verifier source hash was the same before and after both invocations. The Phase 51 source revision audited was `8b257de4eaae2111205008410a41394956066071`. Cross-provider review (`r1-q2-extremal-bases-review-opus.md`, Verdict: Accept with minor fixes, 0 Critical/Major) was completed and all Minor/Nit findings repaired. Cross-provider AI review is not independent human peer review.

```console
python -I -B scripts/phase52_q2_extremal_bases_astra.py
python -I -B -O scripts/phase52_q2_extremal_bases_astra.py
```

- Verifier SHA-256 is `7e1fac3ba21c8d58bb08f80c5a0650cb361dbe0d869368b45e473bda1835abef`.
- Stdout SHA-256 is `a6e9103b96305a4f052bcb0b428f9f996c99ff2331ae13ed6c8fc1d2468af4f3`.
- The OhioLINK PDF inspected in memory, accession `kent1479595346428957`, had SHA-256 `07798b480a3de255f0a6da1e3e6e6e3cbc325d11e8369e611a60e917f3cc9c7d`.

