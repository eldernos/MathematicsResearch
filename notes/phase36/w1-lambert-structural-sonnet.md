# Structural, stationary-flow and transducer attack on ordinary $E(4)$ and signed $E_+(8)$

Phase 36, Wave I, Tracks B and D (Sonnet 5.5 High; repaired per [R4 review](reviews/r4-sonnet-tracks-be-sol.md)). Baseline `4f395ec6d521132d9c0a890c9ed2c083138691c0`. Evidence labels follow the repository scale: **Paper proof**, **Finite certificate**, **Conditional**, **External input**, **Open**. Finite digit statistics are finite measurements and are used for no limit. Cross-model review is not independent human peer review. Binary simple normality of $E(4)$ and of $E_+(8)$ remains **Open**: nothing below decides either. The deliverable is (i) exact structure that makes the loss terms of the Phase 35 chain visible, (ii) sharp barriers, with explicit stationary controls, against each improvement the brief proposed, and (iii) a precise list of the arithmetic inequalities that would be needed. Companion script: [phase36_lambert_structural_sonnet.py](../../scripts/phase36_lambert_structural_sonnet.py) (1.1 million exact checks, 4 seconds). Inputs: [Phase 35 aggregation](../phase35/lambert-aggregation.md) · [Phase 34 discrepancy](../phase34/lambert-discrepancy.md) · [Phase 35 affine transfer](../phase35/affine-transfer.md) · [Phase 25 carry correlations](../phase25/e4-carry-correlations.md).

## Results at a glance

| ID | Statement | Label |
| --- | --- | --- |
| B1 | Exact stationary calculus: $c_{j-1}=\lfloor(R_j+c_j)/2\rfloor$, carry-free cut points with block values, free suffix of every zero run, $P(c=0)=1-\rho+f_1+\mathbb E(c-1)_+$ | Paper proof; Finite certificate on 39,960 digits |
| B2 | The Phase 35 occupancy chain, written exactly, loses two terms $\delta=\mathbb E(c-1)_+$ and $B=P(c_j\ge1,d_{j+1}=1)$. Its output is at most $(O-f_1)/(G-1)$ | Paper proof |
| B3 | **Transition-floor barrier.** The orbit of $1/(2^{135}-1)$ meets both floors and has arc discrepancy $0.947743$, versus the proved $0.947849$. The 8-phase arc test is optimal for its input to $1.1\times10^{-4}$. A floor of at most $1/59$ cannot give $D^+\le0.9$ | Paper proof; Finite certificate (exact) |
| B4 | On the checked integer grid ($8\le G<80$, integer cap) with fixed Phase 35 sieve constants, the ramp-with-cap coverage family is maximised at $(G,\text{cap})=(24,20)$ (floor $0.0074049$). Allowing rational caps (e.g. $79/4$) or improved sieve constants yields stronger bounds (see [Wave II](w2-lambert-stretch-discrepancy-sol.md)) | Finite certificate |
| B5 | $f_1\in[0.0074049,\,C/2)$ is all that the proved premises give. Every $\varphi\in[0.074,C/2)$ is realised by an i.i.d.-digit packet stream satisfying stationarity, mean $\rho$, qualitative concentration, occupancy $>0.83987$, and positive words and raw multiplicities | Paper proof |
| B6 | **Sufficient three-column decisive observable** is the window carry mean $m_3=\mathbb E\lfloor(4R_1+2R_2+R_3)/8\rfloor>\theta$. The length-one balanced control ($L\in\{0,1\}$) has $m_W=\theta$ exactly for every $W$ | Paper proof; Finite certificate; decisiveness cites Phase 25 (Conditional) |
| B7 | Entropy bridge $h(d)\ge h(R)-H_{\max}(\rho-f_1)$; a zero-entropy raw process satisfies every window premise. Positive dimension needs raw entropy | Paper proof; Finite certificate |
| D1 | Transducer calculus: $I_j$ is the first-disagreement indicator, eight local configurations, atoms of $Z$ at the integer point $\Leftrightarrow$ mass of $(x,y)$ on the diagonal | Paper proof; Finite certificate on 71,940 digits |
| D2 | Exact alignment: $X$'s source $2m$ equals $Y$'s source $m$ for odd $m$; $Z=P-Q$; common raw substreams cancel | Paper proof; Finite certificate |
| D3 | Haar obstruction and **excess-borrow criterion**: $f_1(Z)=f_1(X)+\xi$ with $\xi=\mathbb EI-\mathbb Ey$; simple normality of $Z$ needs $\xi\ge1/2-C/3\ge0.053628$ | Paper proof |
| D4 | **Neither GF-145 control is eliminated** by transducer, ordinary first-moment budgets for $X,Y$, seam and word floors, and the NAF ceiling. Explicit joint extensions | Paper proof; Finite certificate (local rules) |
| D5 | Finite diagnostic: $f_1(Z)=0.3356$ and $(K_Y-K_X)/N+\bar I=0.1125$ at $N=71{,}940$, against $1/2$ and $0.2768$ | Finite measurement only |

## 1. The exact stationary calculus (Track B)

Notation as in Phase 35. A joint subsequential limit of the windows of $(R_j,c_j,d_j)$ is stationary, satisfies $R_j+c_j=d_j+2c_{j-1}$ with $d_j\in\{0,1\}$, and in every ergodic component has $\mathbb ER=\rho=C/2$ and $\mathbb Ed=\rho-\mathbb Ec$. Put $T_j=\sum_{i\ge1}2^{-i}R_{j+i}=c_j+x_j$ with $x_j=\{2^jx\}$. Write $\theta=\rho-1/2=(C-1)/2\in[0.169551,0.169558]$.

**B1 (Paper proof).**

1. *Reverse recursion.* $c_{j-1}=\lfloor(R_j+c_j)/2\rfloor$ and $d_j=(R_j+c_j)\bmod2$. Hence $c$ is a backward functional of the raw stream and $\sigma(R)=\sigma(d,c)$, since $R_j=d_j+2c_{j-1}-c_j$.
2. *Cut points.* $c_j=0\iff T_j<1$. For consecutive cut points $j<j'$ with $m=j'-j$, the integer $V=\sum_{i=1}^m2^{m-i}R_{j+i}$ satisfies $2^mT_j=V+x_{j'}$ and $T_j=x_j$. So $V=\lfloor2^mx_j\rfloor<2^m$ is exactly the integer whose binary digits are $d_{j+1},\dots,d_{j'}$.
3. *Cut density.* Because $c\ge0$ is integer, $\mathbb Ec=P(c\ge1)+\mathbb E(c-1)_+$. So $P(c=0)=1-\rho+f_1+\delta$ with $\delta=\mathbb E(c-1)_+$.
4. *Zero runs.* Let the digits $d_{p+1},\dots,d_{p+m}$ be a maximal zero run. If $c_i=0$ for some $i\in[p,p+m]$ and $i^*$ is the least such, then $R_i=c_i=0$ for $i^*<i\le p+m$, by forward induction in $R_i+c_i=2c_{i-1}$. Otherwise all $c_i\ge1$ on the run, and the interval identity gives $\sum R=\sum_{i=p}^{p+m-1}c_i+c_p-c_{p+m}\ge m+c_p-c_{p+m}$. So **every zero run is a carry-active prefix followed by a free suffix with empty raw columns**.

The script rebuilds $E(4)$ from the divisor sieve with an integer enclosure of the digit prefix ($N=39{,}960$), recovers every $c_j$ by backward parity (all 39,960 steps even), checks $c_j=\lfloor T_j\rfloor$ in exact integer arithmetic at sampled columns, verifies all 33,076 cut-point blocks, the 10,885 zero-run decompositions and the interval identity. *Finite measurements*: $f_1=0.4966$, $P(c>0)=0.1723$, $\max c=1$, $\max R=3$.

**B2 (Paper proof). The chain, exactly.** Let $t$ be the density of zero runs, equal to that of 01 transitions. Let $F_G=P(c_j=0,\ R_{j+1}=\dots=R_{j+G}=0)\le1-O$. A column with $c_j=0$ and $d_{j+1}=0$ either has at least $G$ zeros ahead, so lies in $F_G$ by B1.4, or is among the last $G-1$ starts of its run. Hence $P(c_j=0,d_{j+1}=0)\le F_G+(G-1)t$. Exactly,

~~~math
P(c_j=0,d_{j+1}=0)=1-\rho+\delta+B,\qquad B=P(c_j\ge1,\ d_{j+1}=1).
~~~

To see this, write $P(c_j\ge1,d_{j+1}=0)=P(c\ge1)-B$ and use B1.3. Therefore

~~~math
t\ \ge\ \frac{O-\rho+\delta+B}{G-1}.
~~~

Phase 35's bound is the case $\delta=B=0$. Since $\delta+B\le\mathbb Ec=\rho-f_1$, the chain can never output more than $(O-f_1)/(G-1)$. With $O=0.839870$ and $G=24$:

- For a simply normal orbit it gives at most $0.014777$.
- To reach the floor $1/59=0.016949$ of B3 it needs $f_1\le0.4500$ and $\delta+B$ essentially all of the carry mass, at least $0.2195$.

On the prefix, $\delta=0$ and $B=0.0056$ (finite measurement), and the identity $P(c=0,d_{+1}=0)=1-\rho_N+\delta+B$ holds to the digit. Both $\delta$ and $B$ are collision-with-carry statistics. No quantitative lower bound is available for either, only the positive-density statements of GF-136 with implicit constants.

## 2. Discrepancy: the transition-floor barrier (B3, B4)

**B3 (Paper proof; Finite certificate).** For $n\ge2$ the orbit of $x=1/(2^n-1)$ is the periodic invariant measure on $n$ points. It carries no atom at the integer point, has both transition frequencies exactly $1/n$, and by exact integer arithmetic over all $n^2$ arcs has arc discrepancy $D_n=\max_{i,t}\big(t/n-\operatorname{len}\big)$. The script finds

~~~math
D_{135}=0.947743\ \ (1/135\ge37/5000),\qquad D_{59}=0.90095,\qquad D_{58}\le0.9.
~~~

*Consequences.*

- The Phase 35 bound $9705969/10240000=0.947849$ is within $1.1\times10^{-4}$ of the best possible from transition floors alone. The 8-phase arc test is sharp for its input.
- Doubling the count by using both orientations is invalid: the extremal periodic orbit is one-sided because a one-sided arc $[0,\ell)$ also loses every phase starting with 1. (The replay checks the periodic orbits $1/(2^n-1)$ and does not classify all nearly extremal measures.)
- **No argument whose only inputs are the two transition floors proves $D^+\le0.9$ unless the floor exceeds $1/59=0.016949$.** The Phase 35 occupancy chain with $G=24$ has ceiling $(1-\rho_{\rm lower})/23<0.014368$ even with perfect coverage and $\delta=B=0$. Together with B2, the milestone $0.9$ needs new input of a different kind, not just integer-cap parameters on the Phase 35 sieve.
- The multi-transition flow, higher-width run charging and exact stationary LP variants I considered are relaxations of the same floor constraint. The periodic measure above satisfies all of them, so none can beat $D_n$.

**B4 (Finite certificate).** Over the checked integer grid ($8\le G<80$ and integer caps) with all other Phase 35 constants fixed, the ramp-with-cap family $w_i=\min(2i-1,\,2(G-i)+1,\,\mathrm{cap})$, which satisfies the displacement-loss inequality for all shifts (checked exactly for every $G$ used), maximizes $(O_{G,\mathrm{cap}}-0.669558)/(G-1)$ at $(24,20)$ with value $0.0074049>37/5000$. (Allowing rational caps such as $79/4$ at $G=24$ already yields a slightly larger value, and improving the sieve/second-bit constants in Wave I/II improves the bound further.)

**Remark (Conditional; superseded unconditionally in Wave II).** Extending the weighted coverage verbatim to stretch $k$ gives $O_k=(aL-8)^2/(kB+SL^2)$ and an optimised floor $0.01671$ for $k=3$ ($G=18$) — note that $0.01671<1/59$, so a transition-only argument at that floor could not beat $0.9$. Unconditional Wave II proofs retaining a second bit and the full capped run count now establish $D^+(E(4);2)<0.929$, $D^+(E(8);2)<0.869$, and $D^+(E(16);2)<0.844$; see [w2-lambert-stretch-discrepancy-sol.md](w2-lambert-stretch-discrepancy-sol.md).

## 3. The one-frequency interval and a sufficient decisive observable (B5, B6)

**B5 (Paper proof).** The proved premises give $f_1\ge t\ge0.0074049$ and $f_1\le\rho-\mathbb Ec<C/2<0.669558$. *Barrier.* For any $\varphi\in[0.074,\rho)$ let the digits be i.i.d. Bernoulli($\varphi$), and replace each 1 at $i$ by $2^{L_i}$ raw units at $i+L_i$, with $L_i$ i.i.d., independent of the digits, supported on all of $\mathbb N$ with finite exponential moment, and $\mathbb E2^{L}=\rho/\varphi>1$. Choose $P(L=0)$ arbitrarily close to $1$ (placing tiny mass on a sufficiently large $L$ and still smaller positive masses on all remaining lengths so $\mathbb E2^L=\rho/\varphi$). The true digits are the $D_i$, so $f_1=\varphi$, raw mean is $\rho$, window averages converge in $L^1$ by ergodicity, seam atoms vanish, and all words and all raw collision multiplicities have positive frequency. Arrivals from $L=0$ sources alone give window occupancy $1-(1-\varphi P(L=0))^{24}$, which exceeds $0.83987$ for $\varphi\ge 0.074$ since $(1-0.074)^{24}<0.16013$. (At the endpoint $\varphi=\rho$, $\mathbb E 2^L=1$ forces $L=0$ a.s. and raw collisions are impossible.) Thus **every $\varphi\in[0.074,\rho)$ is consistent with stationarity, mean $\rho$, qualitative concentration, the $0.83987$ occupancy bound, and positive words and raw multiplicities** (it does not match every arithmetic lower bound or quantitative carry floor). Any improvement of the interval needs a lower bound on carry multiplicity: $f_1\le\rho-m_W$ for every window carry mean $m_W=\mathbb E\lfloor\sum_{i\le W}2^{-i}R_i\rfloor\le\mathbb Ec$.

**B6 (Paper proof; Finite certificate).** Take the $k=2$ length-one balanced control with $L\in\{0,1\}$, $\ell_1=C-1$. Exact enumeration over all $3^{W+1}$ source states for $W=1,\dots,4$ shows

~~~math
m_W=P(c^{(W)}\ge1)=\theta=\mathbb Ec\quad(W=1,\dots,4),\qquad \mathrm{Var}\,R=0.7845,
~~~

with window coverage $0.444,\ 0.722,\ 0.861$ at widths $1,2,3$. The window carry already equals the full carry for this length-one packet model, because a packet from source $j$ lands at $j+1$ with weight exactly 1. (By contrast, a fair-marginal model with $L\in\{0,2\}$ and $P(L=2)=(C-1)/3$ has $\mathbb Ec=\theta$ but $m_1=(C-1)/3<\theta$; the all-$W$ equality is specific to $L\in\{0,1\}$.) Candidate inequalities against this control:

| Observable | Control | Status for the actual orbit | Decides $f_1\gtrless\frac12$? |
| --- | --- | --- | --- |
| every proved Phase 35 premise | satisfied | proved | no |
| per-column $\mathrm{Var}\,R\le\rho+(S-1)\rho^2=0.6717$ | **violated** (0.7845) | needs an exact-offset pair bound (**Open**); window-averaged form uses the crude diagonal $w_*^2$ | no: Phase 25 Thms 5.1–5.3 give Poisson-dominated countermodels with $f_1=\frac12$ |
| coverage at widths 1–3 of Poisson size | violated | needs a local-limit law at lattice scale (**Open**) | no |
| $m_3>\theta+\eta$ | **violated** ($m_3=\theta$) | holds under the comparison law ($\ge0.216670$, Phase 25 Thm 2.4, **Conditional**); unproved | **yes**: $f_1\le\rho-m_3<\frac12-\eta$ |
| $m_2>\theta+\eta$ | violated | Phase 25: not enough under the comparison law | n/a |

Thus $m_3=\mathbb E\lfloor(4R_1+2R_2+R_3)/8\rfloor$ is a **sufficient three-column decisive observable** (no minimality ordering over all decisive observables is established here). Its minimal forcing raw patterns $(R_1,R_2,R_3)$ with entries at most 3 are exactly $(2,*,*)$, $(1,2,*)$, $(1,1,2)$ and $(0,3,2)$. A proved lower bound $P(4R_1+2R_2+R_3\ge 8)\ge\theta+\eta$ uniformly over all prefix limits would give $f_1^+<1/2$, that is, simple nonnormality of $E(4)$. Its lattice-scale comparison law cites Phase 25 and remains **Conditional**; the arithmetic three-column law is **Open**.

## 4. Entropy and dimension (B7)

**Entropy bridge (Paper proof).** For an ergodic stationary limit, $\sigma(R)=\sigma(d,c)$ gives $h(R)=h(d,c)\le h(d)+H(c_0)$, hence

~~~math
h(d)\ \ge\ h(R)-H_{\max}(\rho-f_1),\qquad H_{\max}(m)=(m+1)\log_2(m+1)-m\log_2m.
~~~

Here $H_{\max}$ is the maximum entropy of an $\mathbb N$-valued variable of mean $m$. Values in bits: $H_{\max}(0.1696)=0.698$, $H_{\max}(0.27)=0.948$, $H_{\max}(0.6696)=1.622$. Positive digit entropy would follow from raw entropy above these, but a lower bound on $h(R)$ is not available. Window concentration does not supply one.

**Barrier (Paper proof; Finite certificate).** Let $R_j=\mathbf 1[\{j\alpha\}<\lambda_1]+2\cdot\mathbf 1[\{j\beta\}<\lambda_2]$ with $1,\alpha,\beta$ rationally independent (for example $\sqrt2-1,\sqrt3-1$), $\lambda_2=1/10$ and $\lambda_1=\rho-2\lambda_2$.

- It has mean exactly $\rho$ and uniform long-window concentration (unique ergodicity).
- It has zero entropy, and so do its digits, as a factor.
- Every window of 24 is occupied: for $\alpha=\sqrt2-1$ and $\lambda_1=\rho-1/5$, if $x\ge\lambda_1$ and $x+\alpha\ge 1$ then $x+\alpha-1<\alpha<\lambda_1$, while otherwise $x+2\alpha\ge\lambda_1+2\alpha>1$ wraps into $[0,\alpha)\subset[0,\lambda_1)$, proving occupancy within three steps directly for the irrational rotation itself (verified also on 10,001 sample points and 30,000 columns in the script).
- Collisions $R\ge2$ occur with frequency $0.1$.
- The Phase 35 zero-run and one-run exclusion applies to it, since that proof uses only stationarity, mean $\rho$ in each ergodic component and $L^1$ concentration.

So **stationary flow, raw-window concentration, occupancy and collision positivity do not force positive finite-state dimension**. This is stronger than the digit-level zero-entropy full-support control, because the zero-entropy statement holds at the raw level. It does not assert the GF-134 word floors. Those are compatible with zero entropy at digit level by the Phase 35 resonance note, and combining the two was not carried out.

## 5. Track D: the common-clock subtraction transducer

$X=E(8)$, $Y=2E(64)$, $Z=E_+(8)=X-Y$. Digits $a_j,b_j,d_j$; $I_j=\mathbf 1[x_j<y_j]$; $f_1$ with a subscript for the one-frequency.

**D1 (Paper proof; Finite certificate).**

1. $I_j=1$ iff the first disagreement after $j$ is $(a,b)=(0,1)$. If it occurs at $i$, then $x_j-y_j=2^{-(i-j)}(x_i-y_i\mp1)$ has the sign of $\mp1$. A tail with $a=b$ forever would make $z_j\in\{0,1\}$ and the digits of $Z$ eventually constant, contradicting GF-134 (word $01$ in every late window).
2. $d_j\in\{0,1\}$ cuts the 16 combinations $(I_{j-1},a_j,b_j,I_j)$ to eight $(u,a,b,v\to d)$: $(0,00,0\to0)$, $(0,10,0\to1)$, $(0,10,1\to0)$, $(0,11,0\to0)$, $(1,00,1\to1)$, $(1,01,0\to1)$, $(1,01,1\to0)$, $(1,11,1\to1)$. In particular a $0\to1$ switch of $I$ forces $(a,b,d)=(1,0,0)$, and a $1\to0$ switch forces $(0,1,1)$. Stationarity gives equal frequencies of the two switches. $(a,b)=(0,1)$ never occurs with $I_{j-1}=0$, and $(1,0)$ never with $I_{j-1}=1$.
3. $f_1(Z)=f_1(X)-f_1(Y)+\bar I+O(1/N)$, since the signed sum of $2I_{j-1}-I_j$ is $\bar I$.
4. Equivalently $I_j$ is the carry of $Z+Y=X$ at position $j$, namely $z_j+y_j\ge1$.
5. **The $Z$-orbit has an atom at the integer point iff the joint circle law of $(x_j,y_j)$ has positive mass on the diagonal** $x=y$ (which may be diffuse along the diagonal; on that diagonal set, the limiting recorded borrow $I$ in an empirical cluster can differ from the pointwise strict-comparison indicator $\mathbf 1[x<y]$, splitting across the two symbolic constant tails $0^\infty$ and $1^\infty$).

The script verifies the eight-element table (all eight occur, no other) and the first-disagreement characterisation at every $j<71{,}860$, using $I_j=\lfloor2^jX\rfloor-\lfloor2^jY\rfloor-\lfloor2^jZ\rfloor$ with $Z$ obtained from its own signed coefficients. It also checks that the first $3\cdot(2\cdot220-40)$ binary digits of $Z$ agree with an independent rational enclosure $\sum_{n\le220}1/(8^n+1)+8^{-220}/7$.

**D2 (Paper proof; Finite certificate). Exact raw alignment.** $E(8)$ has source $n$ at columns $3n-e$ and $Y$ has source $m$ at $6m-1-e'$. For odd $m$, $\tau(2m)=2\tau(m)$ ($m\le23{,}999$ checked), so the bits of $X$'s source $2m$ and of $Y$'s source $m$ coincide column for column and cancel. In general, for even $N$ (while odd $N$ has subtrahend $0$ and positive coefficient $\tau(N)$),

~~~math
\tau(N)-2\tau(N/2)=(1-v_2(N))\,\tau(\mathrm{odd}(N))\qquad(N\le48{,}000\text{ checked}),
~~~

so $Z=P-Q$ with $P=\sum_{n\text{ odd}}\tau(n)8^{-n}\ge0$ and $Q=\sum_{4\mid N}(v_2(N)-1)\tau(\mathrm{odd}(N))8^{-N}\ge0$. To transfer GF-165 concentration to $Q$ (whose weights $(v_2(N)-1)\mathbf 1_{4\mid N}$ are unbounded), cap $v_2(N)\le A$ to obtain finite periodic profiles and pay for the omitted average popcount by $O(\sum_{e>A}2^{-e}s_2(e-1))=o_A(1)$ via $s_2((e-1)\tau(m))\le s_2(e-1)G(m)$ and the bounded mean of $G$. Hence Phase 35 window concentration applies to both $P$ and $Q$ with means $\rho_P$ and $\rho_Q$. Writing $W=\sum_{m\text{ odd}}2\tau(m)64^{-m}$ gives $X=P+W+X'$, $Y=W+Y'$. $X$ and $Y$ share the common raw substream $W$. **Adding the same raw substream, or any integer $N$, to $X$ and $Y$ leaves $Z$ unchanged**, and the borrow identity is preserved (200 exact random instances).

**D3 (Paper proof). Haar obstruction and the excess-borrow criterion.** Let $\xi=\bar I-\mathbb Ey_0=f_1(Z)-f_1(X)$, using $\mathbb Ey_0=f_1(Y)$. In every ergodic component of the joint limit the $X$-marginal is ergodic, so $f_1(X)=\rho_X-\mathbb Ec_X\le C/3<1/2$. Hence:

- (a) **No ergodic component has $z_0$ uniform and independent of $y_0$.** Otherwise $x_0=z_0+y_0\bmod1$ is uniform and $f_1(X)=1/2>C/3$.
- (b) **Simple normality of $Z$ is equivalent to $\xi+f_1(X)=1/2$ in every joint subsequential law (converging as prefix observables, not necessarily separately on each ergodic component of a simply normal mixture), and forces $\liminf \xi\ge1/2-C/3\ge0.053628$.** For Haar $Z$ independent of $Y$ one has $\xi=0$.

So $Z$'s digits must be dependent on $Y$'s with an excess-borrow of at least $0.0536$. This restates Phase 35's criterion $\frac{K_Y-K_X}{N}+\bar I\to\frac12-\frac C6$: expanding it with $f_1(X)=\frac C3-\frac{K_X}N$ and $\mathbb Ey_0=\frac C6-\frac{K_Y}N$ gives exactly $\xi\to\frac12-f_1(X)$. The upper bound $\xi<0.0536$ would prove $E_+(8)$ not simply normal.

**D4 (Paper proof; Finite certificate). The GF-145 controls survive.** Constraint set: the exact local transducer (with limiting borrow on the seam components); per ergodic component, raw representability of $X$ and $Y$ with exact means $C/3,\ C/6$ and $L^1$ window concentration (hence $f_1(X)\le C/3$, $f_1(Y)\le C/6$); no seam atom for $X,Y$ except as produced by $a=b$ components; all-word positive frequency for $X$ and $Y$; the NAF ceiling and word floors for $Z$, which hold because the $Z$-marginal is the GF-145 control itself. Raw representability holds for any ergodic digit process with $0<f_1<\rho$, by the packet construction of B5.

*Fair component* ($Z$ i.i.d. fair, weight $3/4$ or $63/100$). Put a unit of $Y_0$ on the last 1 of every run of at least two 1s of $Z$, let $X_0=Z+Y_0$, and add the same i.i.d. Bernoulli($\varepsilon$) noise integer to both, $\varepsilon=1/50$, so $Z=X-Y$ is unchanged. The script verifies exactly, on all $2^{14}$ padded blocks, the local rules

~~~math
x_p=\mathbf 1[z_{p-1}z_pz_{p+1}=010]+\mathbf 1[z_pz_{p+1}z_{p+2}=011],\qquad y_p=\mathbf 1[z_{p-1}z_pz_{p+1}=110],
~~~

the exact carry count (total carries equal the total length of the runs of at least two 1s, hence $\bar I_0=\sum_{m\ge2}m2^{-m-2}=3/8$) and the popcount identity. Then $f_1(X_0)=1/4$, $f_1(Y_0)=1/8$, $\bar I_0=3/8$, giving $1/4-1/8+3/8=1/2$. With noise, $s_2(A+B)\le s_2(A)+s_2(B)$ gives $f_1(X)\le1/4+\varepsilon$ and $f_1(Y)\le1/8+\varepsilon$, both within budget. Words are all positive in $X$ and $Y$ through the noise (choosing a block whose next base digit is zero, forcing the next noise digit to zero, and selecting the unique noise block realizing the target word).

*Seam components* (weight $1/8$ each for the simple control). $X=Y$ with i.i.d. Bernoulli($1/5$) digits, using the limiting borrow convention $I\equiv0$ for $0^\infty$ and $I\equiv1$ for $1^\infty$ (approached from the indicated sides; the local transducer identity $1=0+2-1$ holds). Both budgets hold ($0.2\le0.2231$).

*Third-order control* (periodic components). For $(1110)^\infty$ use run-end units with probability $3/4$: $f_1(X)=3/4-3/8=3/8$, $f_1(Y)=3/16$, each plus $\varepsilon$. For $(0001)^\infty$ take $Y$ i.i.d. sparse (density $1/10$): $f_1(X)\le1/4+1/10$. All fit the budgets. The script asserts both $Z$-mixtures give $f_1(Z)=1/2$ exactly.

*Not verified*, so survival is relative to the stated constraint set only: (i) the actual common source alignment and the $P,Q$ pair laws beyond a common additive substream; (ii) the stretch-3 and stretch-6 occupancy constants; (iii) moving-window uniformity of the word floors; (iv) the Hail run: this note's script ran locally only.

**D5 (Finite measurement).** At $N=71{,}940$: $f_1(X)=0.4086\le0.4464$, $f_1(Y)=0.2229$, $f_1(Z)=0.3356$, $\bar I=0.1499$, $(K_Y-K_X)/N=-0.0374$, so $(K_Y-K_X)/N+\bar I=0.1125$ against the required $0.2768$. Pair frequencies $(a,b)$: $(0,0)$ 0.511, $(1,0)$ 0.266, $(1,1)$ 0.142, $(0,1)$ 0.081. The same figures are $f_1(Z)=0.334,\,0.335,\,0.339$ at $N=8{,}940,\,29{,}940,\,299{,}940$. These are finite measurements in the lattice regime ($\log\log n\approx2.5$) and are used for no limit. The same caution applies to $E(4)$: $\mathrm{Var}\,R=0.4403$ at $N=39{,}960$ against the Poisson value $0.6696$, and Phase 25's comparison law predicts $f_1(E(4))\to0.4047$ while the prefix has $0.4966$. Asymptotic statements cannot be read from either.

## 6. Failed approaches and alternatives

- **Both-orientation arc count.** Invalid and not needed: B3 shows the one-sided count is near-optimal.
- **Raising $O$ by parameter search** over $(G,\text{cap})$: exhausted (B4). Changing $(J,P)$ would need the GF-106 sieve constants, which I did not re-derive.
- **A Jensen bound $\mathbb Ec\le\mathbb E T^2$** from the window second moment: gives a value above $\rho$, so is useless.
- **Per-column Poisson second moment $\mathrm{Var}\,R\le\rho+(S-1)\rho^2$.** It would remove the packet control (0.7845 exceeds 0.6717), but Phase 35 proves only the window-averaged form with the crude diagonal $w_*^2$. It would also not decide $f_1$, by Phase 25's countermodels.
- **Mass-balance exclusion of $Z$-atoms via $Z=P-Q$.** The signed carries (integers of mean $\rho_P-\rho_Q>0$) absorb the imbalance, so unlike the ordinary case no raw-mass contradiction arises.
- **Independent $Y$ and Haar $Z$.** Eliminated by D3(a), the one place where an independence-type guess is wrong.
- **Entropy through carry entropy.** Needs $h(R)>0$, unavailable (B7).

## 7. Missing inequalities for Track A and Wave II

1. **$E(4)$, decisive.** $P\big(4R_1+2R_2+R_3\ge8\big)\ge\theta+\eta$ for some $\eta>0$, that is a lattice-scale three-column collision law for the patterns of B6 (Phase 25's $H_3$).
2. **$E(4)$, floor.** A lower bound on $\delta+B\ge0.2195$ would be needed for the milestone $0.9$ through B2. This exceeds the carry mass available at simple normality ($\theta=0.1696$), so the milestone is out of reach by this route. Two-column quantities with explicit lower constants (not merely positive density) would improve the floor only to $(O-\rho+\delta+B)/23$.
3. **$E_+(8)$, decisive.** $\limsup\xi<1/2-C/3=0.053628$, i.e. quantitative asymptotic independence of the $Y$-orbit and the $Z$-orbit at the one-point level. By D3(a) independence of a Haar $Z$ is already contradictory, so what is needed is an upper bound on how far $P(z_j+y_j\ge1)$ exceeds $\mathbb Ey_j$.
4. **Stretch-$k$ occupancy** for $k=3$ and $6$ (the $k$-extension of the coverage argument), which gives the Conditional floors of Section 2.
5. **Exact-offset pair upper bound** $\mathbb ER_j(R_j-1)\le S\rho^2(1+\epsilon)$ and its lower counterpart. Both are necessary for any control-eliminating inequality of Poisson type, and neither alone decides $f_1$.

## Verification and scope

`python -B scripts/phase36_lambert_structural_sonnet.py` exits 0 in about 4 seconds. Exact certificates, by section: A (123,931: prefix identities, cut points, zero-run structure), B (170,554: coverage optimisation, loss inequality, exact arc discrepancy of periodic orbits, threshold search), C (11: exact packet-control laws), D (39,980: rotation control), E (323,746: alignment, coefficient identity, borrow, transducer, first disagreement, independent enclosure of $Z$), F (468,162: joint extensions), G, H (conditional constants). Floating point appears only in printed finite measurements and the entropy table. The raw digit statistics and the lattice-regime caution are finite measurements. Section 5 (D4) is a construction relative to the listed constraints, not a statement about the actual orbit. No Lean statements, registry entries or benchmark updates are part of this assignment. Independent review is pending.
