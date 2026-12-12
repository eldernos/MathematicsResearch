# Phase 52 W2-Ex-Q — Sector bounds for convolution powers and finite bases

**Paper proof** with **Finite certificate.** Let $\beta_D$ be the infimum of $\mu([0,1])^D$ over positive finite Borel measures $\mu$ supported on $[0,1]$ with $\mu^{*D}\ge dt|_{[0,1]}$. The bounds are
\[
 \beta_2>\frac{2297}{2000},\qquad
 \beta_3>\frac{57}{50},\qquad
 \beta_4>\frac{229}{200},\qquad
 \inf_{D\ge4}\beta_D>\frac{1121}{1000}.
\]
The limsup for unrestricted nonnegative additive 2-bases is strictly below $1000/2297<0.43536$. A separate seven-row quadratic certificate gives $\beta_2>111/100$ with weights in multiples of $1/1000$ and quadrant splitting at just the first two even modes. The monic binary per-digit constants exceed $1.515585$, $1.506637$, and $1.925292$ in degrees two, three, and four, respectively.

The starting inputs are [W1-Q2](w1-q2-extremal-bases-astra.md), [W1-Q1](w1-q1-quadratic-rigidity-sol.md), [W1-W2, Theorem 4](w1-w2-wildcard-neon.md), and the [Phase 51 exchange](../phase51/w2-exchange-quadratics-degree-d-astra.md). The finite calculations below are self-reviewed. Cross-model review is not independent human peer review.

## 1. A difference test with upper and lower Fourier estimates

**Paper proof.** Write $\nu=\mu^{*D}=\sigma+\rho$, where $\sigma=dt|_{[0,1]}$, $\rho\ge0$, and $\delta=\rho(\mathbb R)=\mu([0,1])^D-1$. Use $\widehat\lambda(f)=\int e^{i\pi ft}\,d\lambda(t)$. For $1\le k\le D/2$, put $q=2k/D$ and $\eta=\mu^{*k}$. Reflection is denoted by a tilde. Then
\[
 \int\cos(\pi ft)\,d(\eta*\widetilde\eta)
 =|\widehat\nu(f)|^q,\qquad
 (\eta*\widetilde\eta)(\mathbb R)=(1+\delta)^q .
\]
The positive difference measure has support $[-k,k]$. Take an even cosine polynomial $W$ with constant $a\ge0$, positive terms of weights $p_f$, and negative terms of weights $w_f$. If $W\ge0$ on $[-k,k]$, the integral of $W$ gives a nonnegative linear combination of these Fourier powers. The function $W$ may use quarter-integer frequencies when $k=1$. With integer frequencies its 2-periodicity and evenness reduce global positivity to $[0,1]$.

Test the closed mass hypothesis $\delta\le d$. At nonzero even frequencies $\widehat\sigma(f)=0$. In a sector of center $\theta$ and half-width $\alpha$, the quantity $z=\widehat\nu(f)=\widehat\rho(f)$ satisfies
\[
 |z|\le \sec(\alpha)\Re(e^{-i\theta}z),
 \qquad
 \Re\!\left(e^{-i(\theta\pm(\pi/2-\alpha))}z\right)\ge0 .
\]
The second pair is available as independent nonnegative integrals in the upper estimate. At a zero coefficient any sector applies, and boundaries admit either neighboring sector. An even-mode power with positive weight may use the cap $d^q$, or the upper tangent
\[
 |z|^q\le (1-q)x_0^q+
 q x_0^{q-1}\sec(\alpha)\Re(e^{-i\theta}z),\qquad x_0>0 .
 \tag{1}
\]
The tested pivots are $d,3d/4,d/2$. Positive combinations of the cap and tangents are allowed for one frequency by allocating its weight across them. At $q=1$ the tangent is the W1-Q2 sector projection. In particular, with only an even cap and projection terms, moving the selected projections to the other side of the difference test recovers W1-Q2's envelope on $a+P-\Gamma$. For $q<1$ an endpoint chord is a *lower* estimate by concavity, so it works on the negative terms.

At a non-even frequency write $\widehat\sigma(f)=s e^{i\phi}$, where $s>0$. Then $r=|\widehat\nu(f)|$ lies in $[\max(0,s-d),s+d]$. For a negative term, choose a chord $A+b r\le r^q$ on an enclosing interval with $b\ge0$. For any angle $\psi$,
\[
 r^q\ge A+b\Re(e^{-i\psi}\widehat\nu(f)).
 \tag{2}
\]
The chosen $\psi$ is $\phi-h\pi/8$, where $h$ is an integer with $|h|\le2$. This permits multiple negative projections at a single frequency. For a positive term at such a frequency, set $u=e^{-i\phi}\widehat\rho(f)$. The tangent of $v^{q/2}$ at $s^2$, with $v=|s+u|^2$ and $|u|^2\le d^2$, gives
\[
 |s+u|^q\le s^q+\frac q2 s^{q-2}d^2+q s^{q-1}\Re u .
 \tag{3}
\]
Equation (3) permits positive quarter harmonics as well as positive even harmonics. It uses the sum-side quadratic identity $|s+u|^2=s^2+2s\Re u+|u|^2$.

Substitute (1)–(3) into the integral of $W$. Add any nonnegative linear combination of the two sector half-plane integrals for each selected even frequency. The result has the form
\[
 0\le \int W\,d(\eta*\widetilde\eta)
 \le a(1+d)^q+J+\int V(t)\,d\rho(t)
 \le a(1+d)^q+J+d\max(0,\sup V).
 \tag{4}
\]
Here $J$ contains the cap and tangent constants and the projected $\sigma$-integrals from (2), with their signs. The same positive $\rho$ occurs throughout. The envelope is on $[0,D]$, or $[0,2]$ when its frequencies are integers. Maximizing over $\delta\le d$ requires the maximum with zero even when $\sup V$ is negative.

## 2. Finite verification and search outcomes

**Finite certificate.** The [standalone verifier](../../scripts/phase52_w2_ex_q_sol.py) chooses $a$ by bounding the negative of the nonconstant part of $W$. It computes a separate envelope for $V$. The rational tests give the following upper enclosures in (4), in units of $10^{-6}$, at the displayed $d$.

- Compact quadratic, $d=11/100$, $k=1$. Seven prefixes with four quadrants through depth two give an upper enclosure of $-2108$. The only length-two rows refine the quadrant centered at $\pi/2$ for $f=2$. These rows use caps and quadrant projections with no half-plane multiplier or positive non-even term. The weights are integer multiples of $1/1000$. The test beats $110369/100000$ and is a smaller candidate for Lean formalization.
- Quadratic, $d=297/2000$, $k=1$. Eight octants through depth four and 85 prefixes give $-1302$. This exceeds W1-Q2's mass threshold by $183/50000$.
- Cubic, $d=7/50$, $k=1$. Eight octants through depth three and 22 prefixes give $-4191$.
- Quartic, $d=29/200$, $k=1$. Eight octants through depth three and 29 prefixes give $-4798$.
- Quintic, $d=121/1000$, $k=1$. The integer-frequency test uses 22 prefixes over two octant-split modes and gives $-5434$. For $D\ge6$, six integer-frequency cap-only rows, across 90 exponent cells, give $-7185$ at the same $d$.

For the uniform part choose $k=\lfloor(D+2)/6\rfloor$ for $D\ge6$ except $k=1$ at $D=10$. The cases $6\le D\le15$ are checked individually. For $D\ge16$ this choice has $k\ge3$ and $6k-2\le D\le6k+3$. At $k=3$, $D\ge16$ gives $q\le3/8$. For $k\ge4$, $2k/(6k-2)\le3/8$. The upper bound on $D$ gives $q=2k/D\ge 2k/(6k+3)\ge 1/5$. Thus the cells $[j/512,(j+1)/512]$, $102\le j<192$, cover all needed exponents. For a cell $[q_-,q_+]$ use $q_-$ in the positive caps at $d<1$, $q_+$ in the negative chords on intervals contained in $[0,1]$, and $q_+$ at the zero mode. The code checks the chord domain for each row. The exponent anchors choose a row and play no role in the inequalities.

The code exhausts the Cartesian index grid at the deepest represented level, checking one applicable prefix per cell. Every row uses exact rational weights. It encloses $\pi$ by Machin's identity and alternating arctangent tails. It reduces cosine arguments to $[0,\pi/2]$, uses the degree-22 Taylor polynomial, and rounds the Taylor recurrence at scale $10^{12}$. The initial argument error is less than $2\cdot10^{-12}$. After the first term each recurrence multiplier in absolute value is at most $(8/5)^2/12<1/4$, so accumulated rounding in the sum is below $16\cdot10^{-12}$. The first omitted term is smaller than $10^{-12}$. The cosine enclosure $100\cdot10^{-12}$ also covers all these errors together. Rational power bounds are obtained by binary search with exact integer powering. The chord uses the line through lower bounds at the two enclosing endpoints. The code groups each resulting cosine and sine frequency, accounts for the coefficient and tabulation errors, and uses linear interpolation at spacing $1/1024$. The error for a term of frequency $F/4$ and absolute amplitude $A$ is at most $10AF^2/(128\cdot1024^2)$. This certifies the continuous bounds used in (4).

**Paper proof, strictness and uniformity.** The Abel witness $\mu(dt)=t^{1/D-1}dt/\Gamma(1/D)$ on $(0,1]$ is feasible by the beta integral, so the infimum is finite. Bounded positive measures on a compact interval are weakly sequentially compact. Convolution powers are continuous here by product weak convergence, and domination is closed when tested on nonnegative continuous functions. A minimizer exists for each $D$. Excluding $\delta\le d$ therefore gives strictness for each claimed threshold. For the uniform statement one can keep the existing finitely many rows (22 quintic rows and 90 uniform-cell rows) and the existing exponent cells and increase $d$ by a sufficiently small common amount: each per-row upper bound in (4) is a continuous function of $d$ (its underlying power and chord coefficients vary continuously with $d$, the periodic chord tops $z_{\mathrm{hi}}+d\le 2/\pi+0.121<0.76$ stay strictly below 1, and the supremum of a trigonometric polynomial over a fixed compact interval varies continuously with its coefficients). Since every one of these finitely many continuous functions is strictly negative at $d=121/1000$ (at most $-5434\cdot 10^{-6}$), there is a common $\varepsilon>0$ giving $\inf_{D\ge 5}\beta_D\ge 1121/1000+\varepsilon>1121/1000$, and $D=4$ already has $\beta_4>229/200>1121/1000$. The compactness argument for a single degree already suffices for the other applications.

**Open, scope of the search.** Floating-point LP was used only to find coefficients. The LP imposed the difference and residual envelopes on uniform meshes and used signed non-even projections at centered phases with indices $-2,\dots,2$. The compact experiment used quadrants. The main certificate used octants and quarter harmonics through frequency 14. With only the original projection and caps, a 16-sector search on the first two even modes gave a worst sampled objective near $0.13083$. A 12-sector search to depth five gave about $0.15690$ in the same dictionary with early termination of easier branches. An octant search through the first five modes with eighth harmonics to frequency 16 gave about $0.15560$ with the original envelopes. Those three searches used 100 mesh intervals per unit. The added quadratic tangent and half-plane constraints led to the exact certificate above. At trial mass excesses $0.152$ and $0.163$, the augmented eighth-harmonic search with 140 intervals per unit and coefficients bounded by 2 still had nonnegative sampled upper objectives in difficult octants, including prefix $(2,2,3,3)$. These readings are exploratory mesh results for specific dictionaries and branch policies. The unrestricted sector-dual ceiling, the $0.430$ target (which requires a mass threshold of at least $50/43$), and Abel optimality remain open in this lane.

## 3. Transfer to finite additive bases

**Paper proof.** Fix $h\ge2$. Let $n_h(k)$ be the maximum $n$ such that a set of $k$ nonnegative integers covers every integer in $[0,n]$ by $h$ summands with repetition. Such a set contains zero, so at most $h$ is equivalent to exactly $h$. Elements larger than $n$ can be discarded for this interval. Put $N=n+1$, let $A'$ be the retained set, and let $r_j$ count its ordered representations. A column with a representation by $h$ distinct elements has $r_j\ge h!$. A column without one has a witness with equal entries in some pair of coordinates. The number of ordered tuples with a collision is at most $\binom h2 |A'|^{h-1}$ by a union bound over coordinate pairs. This also bounds the number of exceptional columns.

Place at each $(a+1/(2h))/N$, $a\in A'$, an atom of mass $(h!N)^{-1/h}$. The resulting $\mu_N$ is supported on $[0,1]$. Its $h$-fold convolution puts mass $r_j/(h!N)$ at $(j+1/2)/N$. Let $\sigma_N$ be the probability measure on the $N$ target midpoints and $E_N$ add mass $1/N$ at each exceptional column. Then $\mu_N^{*h}+E_N\ge\sigma_N$ and $E_N(\mathbb R)=O_h(k^{h-1}/N)$. The unordered multiset count gives $N\le\binom{k+h-1}{h}$, so the maximum range is finite. Along a subsequence realizing a positive $\tau=\limsup n_h(k)/k^h$, $E_N$ vanishes in mass and $\mu_N$ has bounded mass. Extract a weak limit $\mu$, pass the domination inequality to the limit using midpoint sums and product weak convergence, and use $\mu([0,1])^h\le1/(h!\tau)$. The conclusion also holds for $\tau=0$:
\[
 \limsup_{k\to\infty}\frac{n_h(k)}{k^h}
 \le\frac{1}{h!\beta_h}<\frac{1}{h!B_h},
 \qquad (B_2,B_3,B_4,B_{h\ge5})
  =\left(\frac{2297}{2000},\frac{57}{50},\frac{229}{200},\frac{1121}{1000}\right).
\]
The bounds give $1/(h!\cdot 1121/1000)$ for every $h\ge5$; specifically at $h=2,3,4,5$ the thresholds are $1000/2297$, $25/171$, $25/687$, and $25/3363$ respectively. In particular $1000/2297=0.435350457\ldots$.

**External input, conventions and comparison.** Kohonen's introduction attributes the unrestricted quadratic upper ratio $0.4585$ to Yu (*J. Number Theory* 156 (2015), 95–104) in the nonnegative-set convention containing zero (the publisher DOI landing page for Yu's abstract was not independently re-verified in `R2-Ex-Opus`). Faust–Tait v1, Theorem 1.2 gives Yu's reported lower ratio $h!/(1-\epsilon_h)$ for the minimum-cardinality normalization, with $\epsilon_3=0.0724$, $\epsilon_5=0.0789$, $\epsilon_h=0.0830$ for even $h$, and $\epsilon_h$ increasing to $0.0830$ for odd $h$ (hence $\epsilon_h\le0.0830$ throughout). These figures are quoted from that secondary account for $h>2$. Our normalized multiplier is $B_h$, which exceeds $1/(1-0.0830)$ in every degree. For nonnegative bases, adjoining zero changes cardinality by at most one, and the lower liminf for cardinality to the $h$-th power divided by range is the reciprocal of the upper limsup for range divided by cardinality to the $h$-th power. This follows by taking extremal ranges in one direction and minimum-cardinality bases in the other. Faust–Tait v1 introduces nonnegative denominations but literally defines $F_h(n)$ in the ambient group $\mathbb Z$. The comparison transfers in the nonnegative denomination convention. Adjoining zero handles the number of summands and does not eliminate negative denominations. The latest arXiv version v2 was withdrawn and records a gap in the lower-bound proof, so its proposed asymptotic improvement is not used. [Yu 2015 publisher record](https://doi.org/10.1016/j.jnt.2015.04.007) · [Kohonen v2, §1](https://arxiv.org/pdf/1606.04770v2) · [Faust–Tait v1, §1](https://arxiv.org/html/2507.23627v1) · [Faust–Tait v2 withdrawal](https://arxiv.org/abs/2507.23627v2)

## 4. Digit and coupled constants

**Paper proof**, using the [Phase 51 weak-limit transfer](../phase51/w2-exchange-quadratics-degree-d-astra.md) with **External input** Ridout. An interval lower bound of coefficient $\kappa$ for ordered tuple counts of the support yields a $\liminf$ lower bound $(\kappa\beta_D)^{1/D}$ on the $N^{1/D}$ scale. For a quadratic algebraic integer in base $b$, the constants for departures from $e$ are $\sqrt{\kappa_e B_2}$. At the endpoints the general coefficient is $\kappa_e=\gcd(2,b)/(b-1)$, improved to 1 in base four by binary grouping. For $0<e<b-1$, in lowest terms write $e/(b-1)=p_0/q_0$, let $M_e=\max(e,b-1-e)$, and let $m_0$ be the least centered cycle mean of multiplication by $b$ on residues prime to $q_0$ modulo $2q_0^2$. Then $\kappa_e=(b-1)m_0/(q_0^2 M_e^2)$. A quadratic with primitive leading coefficient $2^s q_0$ in binary uses W1-A1's original $\kappa(q_0)$ in place of 2. [Ridout](https://doi.org/10.1112/S0025579300001182)

**Finite certificate.** The following exact radicals are strict thresholds. Decimal floors have six digits and are checked by integer powering.

- Monic quadratic binary, either digit, $\sqrt{2297/1000}>1.515585$. Ternary departure from 1 and quaternary departure from 0 or 3 each give $\sqrt{2297/2000}>1.071680$. Ternary endpoint departures give $\sqrt{2297/4000}>0.757792$. Quaternary interior departures give $\sqrt{16079/36000}>0.668310$.
- For $x=1/\sqrt5$, binary transitions $T_2$ and equal-pair count $C_{00}+C_{11}$ each give $\sqrt{6891/10000}>0.830120$. Each oriented transition gives half of this, $>0.415060$, because the oriented counts differ by at most one. The ternary weighted sum $2C_1(N;x)+C_1(N;2x)$ gives $\sqrt{2297/10000}>0.479270$. The reciprocal ternary pair $C_1(N;x)+C_1(N;5x)$ gives $\sqrt{2297/10000}/3>0.159756$. For each of digits 0 and 3 the base-4 triple $(x,-x,2x)$ gives $\sqrt{2297/15000}/3>0.130440$.
- The ternary middle-digit pair sums from the affine partition for $\varphi$ and $\sqrt2$ give the same $\sqrt{2297/2000}$ threshold where the omitted stream is a quadratic algebraic integer. Each of the three-translate base-4 sums for $\varphi$ and $\sqrt2$ gives $\sqrt{2297/2000}$ at the endpoints and $\sqrt{16079/36000}$ in the interior. The Phase 51 implication for the ternary endpoint counts on a subsequence with $C_1=o(\sqrt N)$ likewise gives the $\sqrt{2297/2000}$ threshold for each endpoint under its stated hypothesis.
- Monic cubic binary gives $(171/50)^{1/3}>1.506637$, for both digits of $\sqrt[3]2$ and the plastic constant. Monic quartic binary gives $(687/50)^{1/4}>1.925292$, for both digits of $\sqrt2+\sqrt3$ and $\sqrt[4]2$.

**Paper proof and Finite certificate, W1-W2 Theorem 4.** Keep the existing quotient coprimality and carry inequalities. For a base $b$ and quotient $v$, let $m$ be the minimum centered cycle mean modulo $v^DD!$ on residues prime to $v$, and $\kappa=m/[v^D(b-1)^{D-1}]$. If $c_*$ is the carry charge, the upgraded constant is exactly $(\kappa B_D)^{1/D}/c_*$. The entries below give $\kappa$ and the six-place floor in the order $D=2,3,4$. The verifier recomputes all 21 cycle minima by following each residue to its periodic cycle and checks all floors.

- Binary $T_2(N;\alpha/3)$ on BC-01, 03–07. With $c_*=1$ the coefficients are $(14/27,1094/729,39368/6561)$ and the floors are $(0.771698,1.196001,1.618991)$.
- Binary $T_2$ and $E_2$ of $\alpha/5$ on BC-01, 02, 04–07. With $c_*=1$ the coefficients are $(63/125,4687/3125,468748/78125)$ and the floors are $(0.760817,1.195776,1.618969)$.
- Binary $E_2(N;\alpha/7)$ on BC-01–07. With $c_*=1$ the coefficients are $(172/343,25210/16807,4941256/823543)$ and the floors are $(0.758896,1.195810,1.618971)$.
- Ternary 1 in $(\alpha/5,\alpha)$ on BC-01, 02, 04–07. With $c_*=3$ the coefficients are $(31/125,2343/6250,937479/1250000)$ and the floors are $(0.177897,0.251079,0.320880)$. For BC-03 the same pair equals the reciprocal pair above and has floor $0.159756$.
- Quaternary 0 or 3 in $(\alpha/7,5\alpha/7,\alpha)$ on BC-01–07. With $c_*=5$ the coefficients are $(172/1029,75620/453789,14823728/66706983)$ and the floors are $(0.087629,0.114972,0.142045)$.
- Decimal 2 or 7 in the same W1-W2 14-tuple on BC-01–07. With $c_*=6$ the coefficients are $(172/3087,25210/1361367,4941256/600362847)$ and the floors are $(0.042160,0.046062,0.051928)$.
- Alternate quaternary triple $(\alpha/5,\alpha,7\alpha/5)$ on BC-01, 02, 04–07. With $c_*=5$ the coefficients are $(62/375,937/5625,93748/421875)$ and the floors are $(0.087151,0.114957,0.142044)$.

Shifting the finite count by the fixed lag has the same normalized limit. The coupled estimates apply to the stated sums (or weighted sums) of counts. The Theorem 4 limsup bounds use its original Abel constant.

## 5. W1-Q1 saturation and the true squared tail

**Paper proof.** Under W1-Q1's saturation hypothesis for one orientation, $S(N)\sim c\sqrt N$ with $c=\sqrt{8/\pi}$ and $\sum_{j\le N}|r_j-2|=o(N)$. The measures $(2N)^{-1/2}\sum_{i\in E,\,i\le N}\delta_{i/N}$ then converge to $dt/\sqrt{\pi t}$ on $(0,1]$. Indeed their distribution functions converge at every $t\in[0,1]$ to $2\sqrt{t/\pi}$ using the counting asymptotic. The convolution square of this Abel limit is exactly $\sigma$ on $[0,1]$, and the limit has squared mass $4/\pi$, above the new $\beta_2$ lower threshold. The basis bound therefore leaves the saturated mass allowed even if one could repair its missing columns with negligible cost.

The line where the Fourier argument loses the tail is the test against bounded functions: for every bounded $g$ on $[0,1]$,
\[
 \left|\frac1{2N}\sum_{j=1}^N (r_j-2)g(j/N)\right|
 \le \frac{\|g\|_\infty}{2N}\sum_{j=1}^N|r_j-2|=o(1).
 \tag{5}
\]
Every tested Fourier projection, including the sector and quadratic projections, sees this same vanishing first-moment error on the covered interval. Equation (4) then bounds residual integrals by residual mass. Neither step bounds the squares of the individual scaled-back column errors. For example, increasing one coefficient by $2\lfloor\sqrt N\rfloor$ preserves parity, changes (5) by $O(N^{-1/2})$ for any fixed bounded $g$, and adds a limiting squared error of 4 if the starting coefficient is 2. This is a perturbation of the coefficient array in (5). Whether such a perturbation can occur in a true convolution requires a separate argument.

The diagonal contribution to additive energy also cancels at the needed scale. Inheriting W1-Q1's conventions $a_j\in\{0,1\}$ and $a_0=0$ ($E\subset[1,\infty)$), write $F(z)=\sum_{j\ge1} a_jz^j$, $H(z)=F(z)^2-2z/(1-z)$, and $s=t^2$ for the circle of radius $t$. The Fourier coefficients of $|F|^2$ at positive differences are sums of nonnegative terms. Squaring each coefficient and retaining each squared summand, then using the negative differences and the zero difference, gives
\[
 \|F^2\|_2^2=\||F|^2\|_2^2\ge 2F(s)^2-F(s^2).
\]
Here the circle uses normalized angular measure. The exact defect identity is
\[
 \|H\|_2^2=\|F^2\|_2^2-4F(s)^2+\frac{4s}{1-s}.
\]
Inserting the diagonal lower bound leaves $-2F(s)^2-F(s^2)+4s/(1-s)$. Under saturation $F(s)\sim\sqrt2(1-s)^{-1/2}$, so this lower bound times $1-s$ tends to zero. It gives no improvement on W1-Q1's radial argument based on the $L^1$ norm.

The true pair cap does give a consequence when combined with W1-Q1's existing tail result. For $j\le N$, $r_j\le 2S(\lfloor N/2\rfloor)$, since an ordered pair has one entry at most $j/2$, and each possible entry there has at most two orders. Thus for any fixed $R\ge2$,
\[
 \sum_{j\le N,\ r_j>R}(r_j-2)^2
 \le 2S(\lfloor N/2\rfloor)
       \sum_{j\le N,\ r_j>R}(r_j-2).
\]
W1-Q1's limsup of at least 2 for the left side divided by $N$ implies a limsup of at least $\sqrt2/c=\sqrt\pi/2$ for the tail absolute sum divided by $\sqrt N$. This is compatible with $o(N)$ absolute error. Ordinary ordered-pair counts and the Fourier mass test give no stronger lower bound than 2 for the squared tail and no upper bound that would force a contradiction. A constraint on the high columns of the true convolution beyond the pair cap remains **Open**.

## 6. Replay receipt

**Finite certificate.** Run from the repository root.

    python -I -B scripts/phase52_w2_ex_q_sol.py
    python -I -B -O scripts/phase52_w2_ex_q_sol.py

The only persisted inputs to the verifier are its embedded rational data. It audits its own AST for assertions, true division, and inexact literals. Both commands exited zero with empty stderr and byte-identical stdout of 3,536 bytes. The Windows replay used CPython 3.13.13 and base revision `8b257de4eaae2111205008410a41394956066071`. The normal and optimized runs took about 8.8 seconds each.

- Script SHA-256 `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`.
- Stdout SHA-256 `33016eb070182b0f9134bb5bcfe851a75f81f16265c82e88f7e3604dde215308`.

