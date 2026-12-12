# Lower bounds for convolution powers and simultaneous digit counts

**Paper proof.** Let $\sigma$ be Lebesgue measure restricted to $[0,1]$. For an integer $D\ge2$, minimize $m^D$ over finite positive measures $\mu$ supported on $[0,1]$, of mass $m$, subject to $\mu^{*D}\ge\sigma$. Write $\beta_D$ for the infimum. Then
$$
 \beta_2>B=\frac{110369}{100000},\qquad
 \beta_3>\frac{1107}{1000},\qquad
 \beta_D>\frac{223}{200}\quad(D\ge4).
$$
In particular, if $C_e(N;x)$ counts digit $e$ in the first $N$ fractional binary places of $x$, then for **each** $e=0,1$,
$$
 \liminf_{N\to\infty}\frac{C_e(N;x)}{N^{1/3}}>
 \left(\frac{3321}{1000}\right)^{1/3}
$$
for the cube root of two (BC-05) and the plastic constant (BC-06). For $\sqrt2+\sqrt3$ (BC-07), and for every real quartic algebraic integer (including $\sqrt[4]2$, which is not on the 50-constant roster), the liminf on the $N^{1/4}$ scale exceeds $(669/50)^{1/4}$. The two explicit constants exceed 1.49195 and 1.91255 respectively. The proof for $D\ge4$ uses one trigonometric polynomial for infinitely many degrees. No benchmark status change follows.

**Paper proof.** In base three, with $x=1/\sqrt5$,
$$
 \liminf_{N\to\infty}
 \frac{C_1(N;x)+C_1(N;\sqrt5)}{\sqrt N}
 >\frac{1}{3}\sqrt{\frac B5}.
$$
This improves the polylogarithmic order in W1-F for this reciprocal pair. For the base-four endpoint triple in W1-F2.2(4), a periodic prefix confirms the repaired bound $T_4 \le 3K_d+1$ and shows that the coefficient 3 is asymptotically sharp.

The inputs are the [W1-A1 Fourier certificate](w1-a1-quadratics-extremal-sol.md), the [W1-A2 interval theorem](w1-a2-quadratics-words-deg-astra.md), the [W1-B Ostrowski readouts](w1-b-ostrowski-automata-sonnet.md), and the [W1-F partition and carry graphs](w1-f-synthesis-obligations-neon.md). Revised after cross-provider adversarial review [`R2-Exchange-Opus`](r2-exchange-review-opus.md). Their evidence levels are **Paper proof** and, where indicated, **Finite certificate**. Ridout's theorem in the interval input is **External input**. There is no new **Kernel-verified** or **Lean-supported paper proof** claim. Cross-model review is not independent human peer review. No benchmark status change follows.

## 1. A difference test for all convolution powers

Use $\widehat\lambda(f)=\int e^{i\pi f t}\,d\lambda(t)$. Write $\nu=\mu^{*D}=\sigma+\rho$, with $\rho\ge0$ supported on $[0,D]$ and $\delta=\rho(\mathbb R)=m^D-1$. For $1\le k\le D/2$ put $\eta=\mu^{*k}$ and $q=2k/D$. Reflection about zero is denoted by a tilde. Multiplicativity and complex conjugation give
$$
 \int\cos(\pi f t)\,d(\eta*\widetilde\eta)(t)
 =|\widehat\mu(f)|^{2k}=|\widehat\nu(f)|^q.
$$
The left measure is positive, has mass $(1+\delta)^q$ and support $[-k,k]$. In particular the test with $k=1$ works for every $D$. At nonzero even integers $f$, $|\widehat\nu(f)|\le\delta$. For any phase, $|\widehat\nu(f)|^{2/D}\ge m^{2-D}|\widehat\nu(f)|$, since $r^{2/D}\ge r$ on $[0,1]$ applied to $r=|\widehat\nu(f)|/m^D$.

More explicitly, take $W=a+\sum p_f\cos(\pi ft)-\sum w_j\cos(\pi f_jt)\ge0$ on $[-1,1]$, all weights nonnegative, the $p_f$ at nonzero even integers. Let $G$ sum the $w_j$ times arbitrary signed, phase-shifted cosine projections at $f_j$. Integrating $W$ and multiplying by $m^{D-2}$ gives
$$
 \int G\,d\nu\le a m^D + m^{D-2}\delta^{2/D}\sum p_f .
$$
For the stronger certificates below we retain the fractional powers on the *negative* terms. A secant on their restricted range gives a lower bound usable with those signs. A tangent to the concave power gives an upper bound.

### The quadratic projection

Keep the polynomial $W$, its constant $a=135600$, the even-frequency weights and the envelope $L=1000200$ from W1-A1. Its $G$ uses two negative-sign projections at frequency 3, of weights $A=69336$ and $H=50540$, with centered phases 0 and $\pi/8$. Increase the first projection in $G$ by $E=2260$, keeping $W$ fixed. The new combined complex coefficient has modulus at most $A+H$, because
$$
 (A+E)^2+H^2+2(A+E)H\cos(\pi/8)<(A+H)^2 .
$$
Consequently its combined projection is bounded by $(A+H)|\widehat\nu(3)|$. This spends the slack that came from splitting one frequency into two different directions. The added mode in $G$ is $E\sin(3\pi t)$. Its integral on $[0,1]$ is $2E/(3\pi)$, and the envelope for $a+\sum p_f-G_{\rm new}$ on $[0,2]$ increases by at most $E$. Thus
$$
 \delta\ \ge\ \frac{\int_0^1G(t)\,dt-a+2E/(3\pi)}{L+E}
 >\frac{10369}{100000}.
$$
**Finite certificate.** The verifier replays both W1 pointwise bounds, bounds the cosine in the coefficient test by $924/1000$ and re-derives the signed integral sum of the W1 modes from the closed form. The certificate uses the original half-integer frequencies.

### The cubic and higher-degree certificates

For a vector of nonnegative integers $v=(v_0,\ldots,v_s)$ set
$$
 W(t)=\left|\sum_{j=0}^s(-1)^jv_j e^{i\pi jt}\right|^2
 =c_0+\sum_{j=1}^s(-1)^jc_j\cos(\pi jt).
$$
Here $c_0=\sum v_i^2$ and $c_j=2\sum_i v_i v_{i+j}$ for $j>0$, extending $v$ by zero. Global positivity permits grouping $k$ factors even when the difference support is larger than $[-1,1]$.

* For $D=3$ take $k=1$, $v=(2,4,5,6,5,4,2)$ and test $\delta\le d=107/1000$.
* For $D\ge4$ take $k=\lfloor D/4\rfloor$, $v=(2,4,5,5,4,2)$ and test $\delta\le d=23/200$. Writing $D=4k+r$, $0\le r\le3$, gives $2/7\le q=2k/D\le1/2$.

For $j=1,3,5$ let $z_j=2/(\pi j)$. The imaginary part of $\widehat\sigma(j)$ equals $z_j$ and its real part vanishes. Hence $z_j-d\le r_j=|\widehat\nu(j)|\le z_j+d$ and $r_j\ge z_j+\int\sin(\pi jt)d\rho(t)$. All three ranges lie strictly inside $(0,1)$. Choose an affine minorant $A_j+b_j r\le r^q$ on this range with $b_j\ge0$. Put $P(t)=\sum_{j\ {\rm odd}}c_jb_j\sin(\pi jt)$. The exact upper estimate under the mass hypothesis is
$$
\begin{aligned}
 0\le\int W\,d(\eta*\widetilde\eta)
 &\le c_0(1+d)^q+\sum_{j>0\ {\rm even}}c_j d^q\\
 &\quad-\sum_{j\ {\rm odd}}c_j(A_j+b_j z_j)+d\sup_t|P(t)|.
\end{aligned}
$$
The last term bounds a single integral against the *same* excess measure at all three frequencies. Bounding each odd term separately loses this information.

**Finite certificate.** Use the W1 rational Machin enclosure $\pi_-<\pi<\pi_+$ and let $M=10^7$. For an exponent cell $[q_-,q_+]$, set $\ell=2/(j\pi_+)-d$, $h=2/(j\pi_-)+d$ and $u(x)=\lfloor M x^{q_+}\rfloor$. Use the integer slope $\lfloor(u(h)-u(\ell))/(h-\ell)\rfloor$ and the smaller of the two endpoint intercepts, then divide both coefficients by $M$. Concavity puts this line below $x^{q_+}\le x^q$. Integer powering tests each rational-power floor. Bound $(1+d)^q$ at $q_+$ and $d^q$ at $q_-$. The cubic uses a singleton cell. In the other case the 110 cells of width $1/512$ from $146/512$ to $256/512$ cover the entire exponent range, including $D=7$ and multiples of four.

With $y=\sin(\pi t)$ the three sine modes are $y$, $3y-4y^3$ and $5y-20y^3+16y^5$. For their weighted sum $L_1y+L_3y^3+L_5y^5$, use oddness and the grid $i/256$ on $[0,1]$. The secant interpolation error is at most $(6|L_3|+20|L_5|)/(8\cdot256^2)$. After all rounding **upward** in the final upper bound, $M$ times that bound is at most $-222029$ for degree three and at most $-1035080$ uniformly for $D\ge4$. Both contradict positivity.

The Abel witness below bounds the infimum. Positive measures of bounded mass on $[0,1]$ are weakly sequentially compact. Convolution powers are continuous here by product weak convergence, and the domination inequality is closed under testing with nonnegative continuous functions. Total mass is continuous. A minimizer therefore exists in each degree, so rejecting the closed mass hypothesis yields the strict inequalities stated above.

## 2. The Abel bound and the scope of the Sonine comparison

**Paper proof.** Put $p=1/D$ and $g_s(t)=t^{s-1}/\Gamma(s)$ on the positive half-line, for $s>0$. Euler's beta integral gives $g_s*g_r=g_{s+r}$. Truncating $g_p$ to $(0,1]$ gives $\mu_0$ with $\mu_0^{*D}=dt$ on $[0,1]$ because the measures are supported on $[0,\infty)$ (values at $t\le 1$ use only $[0,t]$), while nonnegativity ensures domination on $(1,D]$. Integration gives
$$
 \beta_D\le \Gamma(1+1/D)^{-D}.
$$
**External input.** The beta-gamma identity used here holds for all the positive real parameters in this calculation. [NIST DLMF, Eq. 5.12.1](https://dlmf.nist.gov/5.12.E1)

**Finite certificate.** The upper witnesses for degrees 2, 3 and 4 respectively lie in $[1.27323,1.27324)$, $[1.40435,1.40436)$ and $[1.48154,1.48155)$ (with true values $4/\pi\approx 1.2732395$, $1.4043505$, and $1.4815478$ strictly inside). The first is $4/\pi$. Write $\Gamma(1+1/D)=\int_0^\infty e^{-u^D}du$. Integrate the two enclosing Taylor polynomials of orders 128 and 129 through $a=5,3,9/4$ respectively. Convexity of $u^D$ at $a$ bounds the remaining integral by $2^{-\lfloor a^D\rfloor}/(Da^{D-1})$.

**Paper proof, restricted optimality in every degree.** The Abel bound is exact among measures $a\delta_0+f(t)dt$ with $a\ge0$ and $t^{1-1/(D-1)}f(t)$ nonincreasing on $(0,1)$. Every such feasible measure has $\mu([0,t])\ge t^p/\Gamma(1+p)$ for $0<t\le1$. At $D=2$ the hypothesis is precisely that $f$ be nonincreasing.

To prove it, factor $\mu^{*D}-\mu_0^{*D}=(\mu-\mu_0)*H$, where
$$
 H=\sum_{j=0}^{D-1}\mu^{*j}*\mu_0^{*(D-1-j)}
$$
and zeroth powers are $\delta_0$. On $(0,1)$ the density of $H$ is nonincreasing. Indeed write each density as $t^{s-1}h(t)$ with $s=1/(D-1)$ and $h$ nonnegative nonincreasing. This applies also to $g_p$ since $p<s$. Expanding the atoms, any term containing $l\ge1$ densities scales on the unit simplex to $t^{ls-1}$ times an integral of $\prod u_i^{s-1}h_i(tu_i)$. Both factors are nonincreasing since $l\le D-1$. The other term is an atom at zero.

Restrict $H$ to $[0,1]$ and extend that restriction by zero. W1-A1's positive Sonine kernel for an atom plus a decreasing density applies to this measure: there exists a positive locally finite $K$ on the half-line with $K*H=dt$ through time 1. In detail, for $H=c\delta_0+h(t)dt$ write $h(t)=\int {\bf1}_{t<u}\Pi(du)$ a.e. Then $s\widehat H(s)=cs+\int(1-e^{-su})\Pi(du)$ in Laplace notation. Truncating $\Pi$ away from zero gives the positive geometric-series inverse in W1-A1, and a weighted weak limit gives $\widehat K=1/(s\widehat H)$. All factor identities up to time 1 survive truncation. Convolving the factorization by $K$ shows that $(\mu([0,t])-\mu_0([0,t]))dt$ is positive up to time 1. Continuity on $(0,1]$ gives the claim, and the Abel witness belongs to the class.

**Paper proof, obstruction for general decreasing densities.** For every $D\ge3$ even the *existence* of a positive local $K$ with $K*H=dt$ can fail for an admissible atom-free decreasing density. Take $\mu=\mu_0+c\,dt$ on $[0,1]$, and define $H_c$ by the factorization above. Write $H_c(t)=H_c([0,t])$ in the following test. If $K*H_c=dt$ on $[0,1]$, positivity gives, for $0<h<1$,
$$
 h\le K([0,h])H_c(h),\qquad
 1\ge K([0,h])H_c(1-h),\qquad
 \frac{H_c(h)}{H_c(1-h)}\ge h.
$$
For fixed $0<t\le1$, $H_c(t)$ is a polynomial in $c$ of degree $D-1$, with leading coefficient $t^{D-1}/(D-1)!$. The ratio at $h=1/4$ therefore tends to $(1/3)^{D-1}<1/4$. Large $c$ violates the necessary test. The obstruction persists arbitrarily close to the Abel mass from above: compress this example to $[0,\epsilon]$ by $t\mapsto\epsilon t$ with measure multiplier $\epsilon^p$, and continue the Abel density alone thereafter. This adds the decreasing step $c\epsilon^{p-1}{\bf1}_{(0,\epsilon)}$ to $g_p$, of mass $c\epsilon^p$. The ratio test at times $\epsilon/4$ and $3\epsilon/4$ is unchanged after normalization.

**Open.** Exact optimality among all nonincreasing densities for $D\ge3$ remains open here, as does the unrestricted optimum. The obstruction concerns the positive inverse used in the quadratic proof. Its witnesses themselves have mass strictly above the Abel mass.

## 3. From interval domination to quadratic departures and binary digits

**Paper proof.** Use W1-A2's ordered support positions $E$, $S(N)=|E\cap[1,N]|$, and interval lower bound $V_D(v)-V_D(u)\ge\kappa(v-u)-o(N)$ with one error uniform through scale $N$. Along a sequence realizing a finite liminf take a weak limit of $N^{-1/D}\sum_{i\in E,\,i\le N}\delta_{i/N}$. For $0<a<b<1$, all tuples whose normalized sums lie in $(a,b]$ are counted by its finite convolution; the closed-interval weak-limit inequality gives mass at least $\kappa(b-a)$ on $[a,b]$. Approximation from inside on open sets yields domination of $\kappa\sigma$. Divide the limit measure by $\kappa^{1/D}$. Its total mass gives
$$
 \liminf S(N)/N^{1/D}\ \ge\ (\kappa\beta_D)^{1/D}.
$$
An infinite liminf satisfies the inequality directly. W1-A2 gives $\kappa=3$ for real cubic algebraic integers and $\kappa=12$ for real quartic algebraic integers in binary, in either digit orientation. This proves the stated lower bounds for BC-05 ($\sqrt[3]2$), BC-06 (the plastic constant), and BC-07 ($\sqrt2+\sqrt3$, as well as $\sqrt[4]2$); no benchmark status change follows. The W1-A2 limsup bound $\kappa^{1/D}/\Gamma(1+1/D)$ still applies.

For a quadratic algebraic integer in integer base $b\ge2$, let $S_e=N-C_e$ count departures from digit $e$. Then $\liminf S_e/\sqrt N>\sqrt{\kappa_e B}$, with the following choices.

* For $e=0,b-1$ use $\kappa_e=\gcd(2,b)/(b-1)$. For the endpoints in base four, binary grouping improves this to 1: each nonzero aligned pair of bits contains at most two ones, and each pair different from 11 contains at most two zeros. The binary length is $2N$.
* For $0<e<b-1$ reduce $e/(b-1)=p_0/q_0$ and put $M_e=\max(e,b-1-e)$. On the residues prime to $q_0$ modulo $2q_0^2$, multiply by $b$ and give $r$ the weight $\min(r,2q_0^2-r)$. If $m_0$ is the least periodic-cycle mean, take $\kappa_e=(b-1)m_0/(q_0^2M_e^2)$. Thus $\kappa_1=1$ in base three and $\kappa_1=\kappa_2=7/18$ in base four. In particular the ternary middle and quaternary endpoint constants exceed $\sqrt{1103/1000}$. Ternary endpoint departures have constant $>\sqrt{B/2}$.
* For nonmonic equations meeting either W1-A2 cycle hypothesis the same transfer uses its original $\kappa$. For binary digits of a quadratic with primitive leading coefficient $2^r q$ ($q$ odd), W1-A1's own weak-limit transfer directly gives $\liminf S/\sqrt N\ge\sqrt{\kappa(q)\beta_2}>\sqrt{B\kappa(q)}$ with W1-A1's $\kappa(q)$.
* For $x=1/\sqrt5$, the signed encodings $a_{i+1}-a_i$ and $a_i+a_{i+1}-1$ separately have unit carries modulo 5 (constants $-1$ and $-9\equiv1\bmod 5$), least centered cycle mean 3 on the binary cycle $(2,4,8,6)$ modulo 10 (verified by hand and in `W1-A2`/`R2-Exchange-Opus`), and $\kappa=3/5$ in binary. Thus both the transition count $T$ and equal-pair sum $C_{00}+C_{11}$ in the length-$N$ prefix have liminf divided by $\sqrt N$ strictly greater than $\sqrt{3B/5}>1/\sqrt2$. Each oriented transition has half the transition lower bound because $|C_{01}-C_{10}|\le1$. The two equal words are controlled together.

In particular $\sqrt B>1.05056$ and $\sqrt{3B/5}>0.81376$, by squaring the indicated rationals.

**Conditional.** On any subsequence with $C_1(N)=o(\sqrt N)$ for a ternary quadratic algebraic integer, each of $C_0,C_2$ has lower limit on the $\sqrt N$ scale at least $\sqrt{\beta_2}>\sqrt B$. W1-A2 removes the $o(N)$ products involving digit 1 on a bounded square-root subsequence and obtains the interval constant 1 modulo 8. This argument also applies to the complementary expansion. It does not establish the hypothesis for any named constant.

## 4. Exact transfers through the affine partition and multiplier graphs

**Paper proof.** Write $C_d(N;y)$ in the base under discussion. For irrational $x$, W1-F2.1 gives the following exact equality for every digit $d$:
$$
 \sum_{j=0}^{b-2} C_d(N;x+j/(b-1))
 =N-C_{b-1-d}(N;(b-1)x).
$$
At a position with phase $u=\{b^n x\}$, write $(b-1)u=m+w$ and $bw=e+\theta$, $0<\theta<1$. Setting $R=(m+j)\bmod(b-1)$, the translated digits are $R+\lfloor(R+e+\theta)/(b-1)\rfloor$ as $R$ (and hence $j$) ranges from 0 to $b-2$. The jump occurs at $R=b-1-e$, so the omitted digit is $b-1-e$. If $x$ is a quadratic algebraic integer, so is $(b-1)x$. Therefore the translation sum has liminf on the square-root scale strictly greater than $\sqrt{B\kappa_{b-1-d}}$ for **every** $d$, including all interior digits. This latter conclusion improves the polylogarithmic interior-digit transfer in W1-F.

In base three let $x=\varphi$ and $d=1$. The triple of middle-digit counts for $\varphi,\varphi+1/2,\sqrt5$ sums to $N$. Omitting either $\sqrt5$ or $\varphi$ gives a pair sum whose liminf divided by $\sqrt N$ exceeds $\sqrt B$, since each omitted member is a quadratic algebraic integer. The same argument applies to $\sqrt2,\sqrt2+1/2,2\sqrt2$. In base four for $x=\sqrt2$ or $\varphi$, the sum over the three translates has liminf constant $>\sqrt B$ for $d=0,3$ and $>\sqrt{7B/18}$ for $d=1,2$. For $\varphi$, because $3\varphi = 5 - \varphi^{-4}$ gives $\{3\varphi\} = 1 - \varphi^{-4}$, each base-4 digit of $3\varphi$ is the complement $3-d$ of the corresponding digit of $\varphi^{-4}$, so the four-term identity takes the uncomplemented same-digit form $\sum_{j=0}^2 C_d(N;\varphi+j/3) + C_d(N;\varphi^{-4}) = N$. Individual occurrences in a specified stream do not follow from a bound on their sum.

**Paper proof, reciprocal pair.** In base $b$, for $x=1/\sqrt5=\sum a_i b^{-i}$ and lag $l\ge1$, the signed coefficients $w_i=a_{i+l}-a_i$ represent $y=(b^l-1)x-J$, where $J=\lfloor b^l x\rfloor$. The equation is $5(y+J)^2-(b^l-1)^2=0$. For $b=3$ and $l=1,2$ ($J=1,4$, constants $1,16\not\equiv 0\bmod 5$), all nonconstant coefficients are divisible by 5 and the constant is a unit modulo 5. Multiplication by 3 modulo 10 on residues prime to 5 has least centered cycle mean 2, and $|w_i|\le2$. W1-A2 gives $\kappa=1/5$. Discarding the last $l$ positions costs at most $l$ mismatches.

For $l=1$, W1-F2.2 gives $T_3(N;x)\le2C_1(N;x)+C_1(N;2x)$: a change touching a 1 is charged to that digit, and a change $02$ or $20$ produces a 1 in the doubled stream. Thus the weighted pair sum has liminf constant $>\sqrt{B/5}$.

For $l=2$ consider the reciprocal identity $5x=\sqrt5$ from W1-F2.4. A ternary digit $a$ with carries $c,h\in\{0,\dots,4\}$ before and after it has output $5a+h-3c$. When both digits avoid 1, the possible edges (with their input digit) are $0\xrightarrow{0}0,2$, $1\xrightarrow{0}3$, $3\xrightarrow{2}1$, $4\xrightarrow{2}2,4$, with no exit from 2. Every three-edge avoiding path has equal first and last input digits. Consequently a lag-two mismatch charges one of the three positions to a 1 in $x$ or $5x$. A hit meets at most three triples. This proves the reciprocal-pair inequality in the introduction. The single-variable ternary 1 questions remain **Open** here.

**Paper proof, confirmation and sharpness for W1-F2.2(4).** In base four fix $d=0$ or 3 and put $K_d=C_d(N;x)+C_d(N;-x)+C_d(N;2x)$. Then
$$
 T_4(N;x)\le 3K_d+1.
$$
On an avoiding block the input digits are 1 and 2. For $d=0$ a downward $21$ produces 0 in the doubled stream, so only an upward change can occur, at most once. Reflection gives the $d=3$ case. Removing at most $K_d$ hit positions leaves at most $K_d+1$ such blocks, with at most $2K_d$ changes incident to removed positions.

Coefficient 3 is sharp up to an additive constant (complementing the revised W1-F note, which now states $T_4\le 3K_d+1$ and records an independent length-5 refutation of $2K_0+1$). Prescribe the fractional prefix $(231)^s$ followed by any irrational tail in base four. At digit $a$ the doubled digit is $(2a+{\bf1}_{\text{next digit}\,\ge2})\bmod4$. Inside this prefix $2$ is followed by 3, and at 3 and 1 the output is nonzero for either carry. Thus $K_0=s$ and $T_4=3s-1$, independently of the next digit. Taking $s=3$ already refutes $T_4\le2K_0+1$. Reflection refutes its $d=3$ counterpart. The qualitative base-four endpoint triple conclusion survives with the corrected coefficient. For $x=1/\sqrt5$, $l=1$ in base four ($J=1$, constant $-4\not\equiv 0\bmod 5$) gives $|w_i|\le3$, unit constant modulo 5 and minimum centered cycle mean 2, so $\kappa=2/15$. In particular $\liminf K_d/\sqrt N>\sqrt{2B/15}/3$ for $d=0,3$.

## 5. What the Ostrowski forcing test still needs

**Paper proof.** For $\lambda=\varphi-1$ let $q_k=F_{k+1}$, $p_k=F_k$ and $c_k(n)$ be the Zeckendorf digits of $3^n$ in the W1-B convention ($c_0=0$). The full error sum
$$
 \Phi_n=\sum_k c_k(n)(q_k\lambda-p_k)
       =\sum_k c_k(n)(-1)^k\lambda^{k+1}
       \equiv 3^n\lambda\pmod1
$$
has next ternary digit $\lfloor3\{\Phi_n\}\rfloor$. Thus A2's ternary middle departure counts are exactly the number of W1-B readouts with outputs 0 or 2. They grow linearly on an all-avoiding tail. W1-B's low-end prefix 101 forces a 1, but that prefix is only sufficient.

**Paper proof, limitation of the interval input.** Concatenate blocks 02 and 20 in any order that is not eventually periodic. Digit 1 is absent. For either endpoint support $E$ and any $0\le u<v$, at least $\max(0,(v-u)/4-2)$ members of $E$ lie in $(u/2,v/2]$, by counting complete two-digit blocks. Every ordered pair of these positions sums into $(u,v]$. Squaring this lower bound gives $V_2(v)-V_2(u)\ge\kappa(v-u)-O_\kappa(1)$ for *any* fixed positive $\kappa$. The departure supports in all three ternary digit orientations contain one of these endpoint supports. Thus even simultaneous interval constraints of the A2 form permit irrational avoiding words. Realization by the power orbit of the specified quadratic is the additional condition.

**Conditional, a quantitative missing orbit estimate.** Define $L_j(N)=\sum_{n=0}^{N-1}\cos(2\pi j\Phi_n)$. For $0\le t<1$ and $u=-\cos(2\pi t)$ the polynomial $(u-1/2)(1+u)^2/2$ is at most the indicator of $1/3<t<2/3$ (the maximum on $1/2\le u\le1$ is 1). Expanding the three harmonics and using $3\Phi_n\equiv\Phi_{n+1}$ gives
$$
 8C_1(N;\varphi)\ \ge\
 N-4L_1(N)+3L_2(N)+\cos(2\pi\Phi_0)-\cos(2\pi\Phi_N).
$$
Unbounded positive values of $N-4L_1(N)+3L_2(N)$ along the true powers suffice for infinite occurrence. A positive liminf after division by $N$ gives positive lower frequency. This is an orbit estimate on the full weighted digits. A second sufficient arithmetic target is infinitely many exponents $n$ with low-end prefix 101 in the unique expansion of $3^n$. The cylinder itself is regular; return to it along the specified powers is the missing arithmetic assertion. The same harmonic test applies to Pell–Ostrowski digits with $\lambda=\sqrt2-1$.

**Scope remark on W1-B Theorem D (`Open`).** The avoiding cycles reported by W1-B use a graph of pairs seen in a finite scan and survive in the full window relaxation. A scan from below need not contain every actual orbit edge. A walk formed by concatenating witnessed edges can use different integer witnesses at successive edges. The cycles establish survival for the tested window and residue products. They give neither a true avoiding orbit nor an impossibility theorem for all regular refinements. Proving a quantitative return or the harmonic estimate on *one consistent power orbit* would go beyond this obstruction. Both statements remain **Open** for the specified ternary target in this investigation.

## Replay and evidence

**Finite certificate.** Run the [exact verifier](../../scripts/phase51_w2_exchange_astra.py) from the repository root. It imports the [W1 rational trigonometric routines](../../scripts/phase51_a1_quadratics_extremal_sol.py). All computed mathematical quantities are integers or fractions. The affine checks use every open phase cell with endpoints on the $1/(b(b-1))$ grid in bases 2 through 12, the two signed residue computations modulo 10, all avoiding ternary triples for multiplication by 5, and all next digits after the base-four counterexample. The power-certificate coverage comes from the chord and interpolation proofs in §1. Finite checks do not measure any limiting digit frequency.

    python -B scripts/phase51_w2_exchange_astra.py
    python -B -O scripts/phase51_w2_exchange_astra.py

Windows CPython 3.13.13, repository base `e1c35de9375dceb15171bb92bacfbbf40539c2d4`. Both commands exited zero with empty stderr. Their stdout streams were byte-identical, 600 bytes, SHA-256 `025b63462f7f6bf107ae028279e305bddb598b14feb9492ee88cab96dfc57a4b`. The verifier SHA-256 was `8b610d0081af0a3e7ea35c7387315b0a15a85ecf4e8e64dea362f88ab597209d` and the imported W1 verifier SHA-256 was `68416d175bde9d1e7d8625cdfbc1e4a191ed68ee5f05d75ae49035089edfe5ff`.
