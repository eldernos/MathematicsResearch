# The first failing base under universal square-root-log decay

**Phase 97 E1 and E2 · Paper proof.** Let $\mu$ be a Borel probability on the circle, with
$\widehat\mu(h)=\int e^{-2\pi i h x}\,d\mu(x)$ for integer $h$ and $T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|$.
Suppose that for **every** $A>0$ there exists $u_A$ such that

~~~math
T(e^u)\le e^{-A\sqrt u}\qquad(u\ge u_A).
\tag{U}
~~~

Then for each of the six fixed-tolerance tests below, the sum of the failure probabilities over all lengths $n\ge N$ and bases $2\le b\le e^{\lambda n}$ is $O_B(N^{-B})$ for **every** $0<\lambda<L$ and **every** $B>0$. Moreover the exact independent-trial normalization $a_N$ gives

~~~math
\lim_{N\to\infty}\Pr_\mu(a_N F>z)=\int e^{-zW(t)}\,d\mu(t)\qquad(z>0).
~~~

The first claim uses shorter blocks even at base two. For the second, the two bandwidths of [E0 §3](../../../reviews/phase97/E0-blind.md) suffice under a stronger hypothesis. **Section 5 gives a further argument under (U)**. It resolves only coordinates whose membership in some possible witnessing arc can still change. A positive partition of unity charges Fourier cost to the resolutions actually used. The proof bounds the probability of stopping this refinement early relative to the rare-event probability.

## 1. Tests, conclusions and dependencies

Identify the circle with $[0,1)$ and take $y_i=\{b^i x\}$ for $0\le i<n$ with terminating expansions. For a half-open arc $A$, excess means its sample fraction minus its length. Fix $0<\epsilon<1$. Test positive excess on a fixed rational interval $J=[u,v)$ of length $0<p<1-\epsilon$, or absolute excess over all initial intervals (star), or over all intervals (extreme). Complementation makes the scans positive tests on initial and terminal arcs, or on all circular arcs, respectively. Failure means **strictly greater** than $\epsilon$, instantaneously at $n=N$ or persistently at some $n\ge N$ in the same base. Write $G_{b,n}$ for instantaneous failure. Let $R$ be first failing rank in a predetermined injective list of integers at least two, with infinity if absent. In natural order $F=R+1$ is the first failing base.

Use natural logs except for bit lengths. Write $D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p))$, $\Phi(p)=D(p+\epsilon\Vert p)$, and $I=\Phi(p_*)$ for its minimum on $(0,1-\epsilon)$. For $v=|A|$ define

~~~math
f_A(t)=\frac{v+\epsilon}{v}\mathbf1_A(t)+\frac{1-v-\epsilon}{1-v}\mathbf1_{A^c}(t).
~~~

| Test | Rate $L$ | Power $\alpha$ | Predictor $W$ |
|---|---|---|---|
| Fixed positive | $\Phi(p)$ | $-1/2$ | $f_J$ |
| Star | $I$ | $0$ | $(f_{[0,p_*)}+f_{[1-p_*,1)})/2$ |
| Extreme | $I$ | $1$ | $1$ |

Put $h_N=e^{NL}N^{-\alpha}$. On one sequence of independent uniform points, $a_N$ is the exact probability of the chosen test including its time convention, and $r_N(t)$ is that probability with point zero fixed at $t$. The orbit uses **one shared** point zero $x$.

**E2.** Under (U), for every $z>0$, integer $\ell\ge0$ and bounded Borel $g$ continuous $\mu$-almost everywhere, let $Z_N(z)$ count natural hits through base $\lfloor z/a_N\rfloor$. Then

~~~math
\lim_N \mathbb E_\mu[g(x)\mathbf1_{\{Z_N(z)=\ell\}}]
=\int g(t)e^{-zW(t)}\frac{(zW(t))^\ell}{\ell!}\,d\mu(t).
\tag{1}
~~~

Zero hits give the weighted void law. The rank versions hold for increasing primes, any fixed infinite increasing arithmetic progression of bases, and increasing fixed positive integral powers. Sections 6–7 prove arbitrary-order rank windows, the description windows and marked laws. All constants may depend on the fixed test, law and displayed fixed parameters. No uniform onset in the law or moving tolerance is claimed.

Write (U1) for (U) with $\sqrt u$ replaced by $\sqrt u\log u$. In fixed envelopes $C,c>0$ are fixed and the inequalities need only hold eventually. A multiplicative $C$ can be removed by decreasing $c$, with no assertion that the same $c$ works. Use $E_N$ for the small-base error at a fixed subcritical cutoff.

| Sufficient hypothesis on $T(e^u)$ | $E_N$ | Sharp comparison sufficient for all conclusions |
|---|---|---|
| (U), or $\mathcal U_{\sqrt{\log}}$ | $O_B(N^{-B})$ for every $B$ | Adaptive refinement, §5 |
| (U1), or $\mathcal U_{\sqrt{\log}\cdot\log\log}$ | Same | Two bandwidths, §4 |
| $C e^{-c\sqrt u(\log u)^\kappa}$, $\kappa>1$ | Same | Two bandwidths, also one if $\kappa\ge2$ |
| $C e^{-c u^\beta}$, $1/2<\beta<1$ | $O(e^{-c_*N^\beta})$ | Either direct comparison |
| $C e^{-\sigma u}$, $\sigma>0$ | $O(e^{-c_*N})$ | [GF-700](../../phase96/Fluctuations/README.md) or either comparison |

The table replaces three uses of exponential small-base errors when extending GF-700, in the early rank bound, early naming bound and nonreduced prime classes. On polynomial rank ranges the error can already be absorbed into the reciprocal tail. There is no converse for the decay threshold here. A single fixed constant in place of **every** $A$ in (U) does not justify our choices for arbitrary moment orders.

| Paper dependency | What is used |
|---|---|
| [GF-674 lower §§1,3,6](../../phase94/Fourier/Lower/README.md) | Rate continuity, grid tilts and block splitting |
| [GF-678 §4](../../phase94/FirstFailure/README.md) | Uniform independent scan estimates including bounded changes of counts |
| [GF-690 §§2–7](../../phase95/Fluctuations/README.md) | Lattice constants, determinant inequality, shared predictor and marked method |
| [GF-700 §§2–9](../../phase96/Fluctuations/README.md) | Pointwise predictor, shifted densities, deletion, pair gain and centered moments |
| [E0 §§1–4](../../../reviews/phase97/E0-blind.md) | Singular example, progression blocks, two scales and separation of cutoffs |
| [GF-694 §§4–5](../../phase96/Description/README.md) | Counting programs and literal coding |

This is an informed derivation and self-review against revision 87d33095c1904ea84eb27f3fddd7d357d1d0782e. Cross-model review is not independent human peer review. Only the prime equivalents invoke the named **External inputs** below. The [finite checks](verify.py) do not prove asymptotics. No new Lean verification or benchmark change is claimed.

## 2. E1. Blocks down to base two

Fix $0<\lambda<L$. Choose a slightly reduced excess $d$, a rate $\lambda<\rho<L(d)$ and $0<\delta<\epsilon-d$ with $(1-\delta)\rho>\lambda$. Here $L(d)$ uses displacement $d$. Round witnesses outward on a fixed grid of mesh $1/g$ with $2/g<\epsilon-d-\delta$, leaving $J$ unchanged. Failure gives more than $n(v+d+\delta)$ hits in some arc $A$ of length $v$. Thus after dropping $s=\lfloor\delta n\rfloor$ samples the retained count exceeds $(n-s)(v+d)$. Discard infeasible arcs. For each remaining arc a fixed positive trigonometric polynomial satisfies

~~~math
Q_A\ge e^{t_A(\mathbf1_A-v-d)},\qquad
\widehat Q_A(0)<e^{-\rho},\qquad
\sum_h|\widehat Q_A(h)|\le C_0.
~~~

Indeed use the Bernoulli optimizing tilt $t_A>0$, whose exponential mean is $e^{-D(v+d\Vert v)}$. The exponential is affine in the indicator. Enlarge the arc slightly, convolve its indicator with a Fejér kernel and add its mass outside the enlargement radius. This majorizes even at the endpoints with arbitrarily small mean loss. Take common fixed degree bound $K_0\ge1$ and $C_0\ge1$.

Set $D_0(b)=1$ for $b>K_0$, otherwise $D_0(b)=1+\lfloor\log_2 K_0\rfloor$. On any length-$m$ progression block of this step in $[s,n)$, excess above $d$ forces the product of the majorants above one. Its zero row costs at most $e^{-\rho m}$. Divide any other frequency by $b^{i_0}$ for its least occupied index $i_0$. The quotient is congruent to its first signed coefficient modulo $b^{D_0(b)}$, hence nonzero as the coefficient has modulus at most $K_0<b^{D_0(b)}$. Integration therefore bounds block probability by

~~~math
e^{-\rho m}+C_0^m T(b^s).
\tag{2}
~~~

Split $[s,n)$ by residues modulo $D_0(b)$. For each nonempty progression of length $M>m_0$, write $M=l m_0+r$, $0\le r<m_0$. Take $l-1$ blocks of length $m_0$ and a final block of length $m_0+r$. Keep $M\le m_0$ intact, including equality. The weighted mean forces a violating block and there are at most $n$ blocks altogether.

**Universal estimate.** Take $P=B+3$, $A_0=P/\rho$, $u=\log b+\log n$ and $m_0=\lceil A_0 u\rceil$. For $b\le K_0$ even the shortest progression has length at least $(1-\delta)n/D_0(b)-1>m_0$ eventually. Thus an intact short progression can only be the entire remainder with $D_0(b)=1$. Uniformly for $2\le b\le e^{\lambda n}$ at large $n$,

~~~math
\frac u{\sqrt{s\log b}}\le
\sqrt{2/\delta}\left(\sqrt\lambda+1/\sqrt{\log 2}\right)=Q,
\qquad m\le2(A_0+1)u .
~~~

Use (U) with $A=Q(2(A_0+1)\log C_0+P)$, eventually applicable even at $2^s$. Every Fourier error is at most $(bn)^{-P}$. The constant term obeys the same bound on split blocks. For the intact remainder charge $e^{-\rho(1-\delta)n}$ once per base. With $a_0=(1-\delta)\rho-\lambda>0$, summing over arcs, bases and lengths gives

~~~math
\sum_{n\ge N}\sum_{2\le b\le e^{\lambda n}}\mu(G_{b,n})
\ll\sum_{n\ge N}\left(e^{-a_0 n}+2n^{1-P}\sum_{b\ge2}b^{-P}\right)
=O_B(N^{-B}).
\tag{3}
~~~

This includes the persistent union below $e^{\gamma N}$ for **any** fixed $0<\gamma<L$, independent of $B$.

**Stretched estimate.** For $1/2<\beta<1$ take $m_0=\lceil a(s\log b)^\beta\rceil$ with $a>0$ so small that $2a\log C_0<c/2$. At bounded bases $m_0=o(n)$. Including the ceiling cost $C_0^2$, the Fourier error and split constant term are $O(\exp(-c_1 n^\beta(\log b)^\beta))$ with $c_1=(\delta/2)^\beta\min(c/2,\rho a)$. Keep the previous intact charge. The concave function

~~~math
c_1 n^\beta u^\beta-2u,\qquad \log 2\le u\le\lambda n
~~~

is at least $c_2 n^\beta$ for some $c_2>0$ at both endpoints, since $2\beta>1$. Thus the block charges sum against $b^{-2}$, and $\sum_{n\ge N} n e^{-c_2 n^\beta}\ll e^{-c_*N^\beta}$ by reserving half the exponent for summability. For polynomial decay the same proof at $\beta=1$ works by choosing $a$ still smaller so that $a\delta\log K_0<(1-\delta)/(2(1+\lfloor\log_2 K_0\rfloor))$. The endpoint function is then linear. This also gives the exponential bound on the entire subcritical cone.

**Very late times.** Fix any $\gamma>0$, $b\ge e^{\gamma N}$ and $n>3N$. Use fresh tilts with $(1-\delta)\rho>L/2$, step one and

~~~math
m_0=\left\lceil(2LN+5\log n)/\rho\right\rceil .
~~~

Here $(N+\log n)/\sqrt{s\log b}=O_{\gamma,\delta}(1)$ since $s\ge\delta n/2$, $N\le n$ and $\log n\le\sqrt n$. As $m\le2m_0$, one fixed $A$ in (U) makes every Fourier charge at most $e^{-2LN}n^{-5}$ even for arbitrarily large $n$. The split constant terms obey the same bound. Hence

~~~math
\sum_{n>3N}\mu(G_{b,n})
\ll\sum_{n>3N}(e^{-(1-\delta)\rho n}+2e^{-2LN}n^{-4})
=O(e^{-3LN/2}).
\tag{4}
~~~

The same argument after omitting time zero uses length $n-1$ and indices starting at one, with only a constant change in the intact charge. The intermediate window will follow from the instantaneous comparison, without using persistence to prove it.

## 3. Independent estimates and boundary bands

Use either the instantaneous event or its persistent union through $M_N=N+\lceil C'\log N\rceil$ with fixed $C'>0$. Write $X_b$ for this orbit indicator, $r(t)$ for the matching independent conditional probability. By GF-678 §4 and GF-690 §1,

~~~math
a_N\asymp h_N^{-1},\qquad c' a_N\le r(t)\le C''a_N,\qquad
0\le r_N(t)-r(t)\ll a_N e^{-L(M_N-N)/2}
~~~

where the last difference is zero instantaneously. These estimates hold for large $N$. In particular, possibility of failure at length $n$ under moves of radius $O(1/n)$ costs $O(n^\alpha e^{-nL})$ for independent uniforms with any bounded number of prescribed points. For this upper estimate, enlarge a witness on a mesh $1/n$ and allow a bounded count change for the prescribed points and shifts. Even an enlarged initial arc wrapping around zero has only one placement per length per orientation. The fixed arc needs just one enlargement. Stirling and the binomial tail ratios give the factor $n^{-1/2}$ in a compact neighborhood of the optimizer. For scans sum the Gaussian factor $e^{-cn(v-p_*)^2}$ over mesh lengths at cost $O(\sqrt n)$, with another $n$ starts for extreme. Outside the neighborhood the entropy gap absorbs polynomial factors, including at the feasible endpoint. This is the bounded-slack form of GF-678.

Put $\omega(w)=\sup_t\mu(B(t,w))$ for closed circular balls. The Fejér kernel of degree $m-1$ is at least $4m/\pi^2$ on $|x|\le1/(4m)$ by the sine formula. Integrate its translate and bound Fourier coefficients in modulus, splitting at $\lceil\sqrt m\rceil$. Thus

~~~math
\omega(1/(4m))\ll m^{-1/2}+T(\sqrt m).
\tag{5}
~~~

In particular $\mu$ is atomless. By GF-700 §2, $r_N/a_N\to W$ pointwise off $\{0,p_*,1-p_*\}$ and hence in every finite $L^q(\mu)$, $q\ge1$. The pointwise step matters for singular laws. For fixed $J$ there are only two values, and for extreme rotation gives a constant. For star the two oriented probabilities are monotone in opposite directions and their interval averages converge by exchangeability and GF-690 §5. Left and right averages squeeze each at continuity points. The overlap is uniformly negligible even with point zero prescribed, since the two tilted empirical laws differ on a fixed interval and a prescribed point changes counts by at most one (GF-700 §2). The same limit holds for $r/a_N$.

**Anisotropic boundary lemma.** Fix $w_0\le w_1=o(1/N)$. About a common point $t$ and independent positive-time uniforms $V$, allow motions of radius $2w_0$ at zero and $q_1=O(w_1)$ at positive times. Let $U,L_-$ indicate that some, respectively every, such configuration fails the finite test. These events are measurable by finite order and count inequalities, or projection of finite unions of linear inequalities after splitting wraps. Uniformly in $t$, $\mathbb E_V U\ll a_N$. Moreover

~~~math
\int\mathbb E_V(U-L_-)\,d\mu(t)
\ll (N\omega(2w_0)+N^2w_1)a_N .
\tag{6}
~~~

An ambiguous union has an ambiguous length. At that length always retain the condition of possible failure.

* For $J$, some label is near an endpoint. At zero this costs $O(\omega(2w_0))$, at a free label $O(q_1)$, times the preceding prescribed-point upper bound.
* For star, first charge $t$ within $2w_0$ of the cut. Charge each $V_i$ within $q_1$ of the cut or $2w_0+q_1$ of $t$. The latter bands have length $O(w_1)$ for **each fixed** $t$, and fixing $V_i$ still leaves the prescribed-point bound. Else no label wraps and no positive label can cross or tie the moving common point. Its rank $r_0=1+\#\{i:V_i<t\}$ is invariant on the whole box, in particular on $\mathcal N_{2w_0,w_1}$ when $q_1=w_1$. Sorting the two groups on either side separately moves each of their order statistics by at most $q_1$, by coordinatewise monotonicity. At sorted rank $r$ the two scores are $r/n-z_r$ and $z_r-(r-1)/n$. Crossing the threshold forces a center score within $2w_0$ for $r_0$ or $q_1$ otherwise. There are $2n$ deterministic bands for $t$, and at most $2n(n-1)$ bands for a free label. Each costs its mass times $O(e^{-nI})$ by possible failure with those points fixed. Equality is included in all bands.
* For extreme, enlarging a witnessing circular arc at both ends shows that the supremum changes by at most twice the maximum motion, in either direction. If enlargement covers the circle the original excess was at most that same error. This avoids assuming a directed span stays continuous when two labels cross. At the center, ties have probability zero. The supremum is the largest count fraction minus the directed span from the first to last of consecutive circular points, by shrinking and taking endpoint limits. A singleton cannot approach $\epsilon$ for large $n$. Thus two distinct labels and a count $u$ give a span $v$ with $|u/n-v-\epsilon|\ll w_1$. Conditional on $t$ and the other endpoint, at least one free endpoint gives a uniform span. Given the endpoints and $t$, at least $u-3$ of the remaining uniforms must lie in the arc (allowing for at most three prescribed points). Chernoff costs $O(e^{-nI})$ since the required displacement is at least $\epsilon-O(1/n)$ and the rate is locally Lipschitz by convexity. The $O(n^3)$ choices therefore cost $O(n^3w_1 e^{-nI})$.

Summing in $n$ gives (6), using geometric decay and the extra factor $N$ already in the extreme scale. For an arc indicator $g$, the analogous upper and lower gap at zero integrates to $O(\omega(2w_0))$.

## 4. Two direct Fourier comparisons

Fix integers $k\ge1,j\ge0$, $B>0$, $\gamma>0$, $0<\xi<\gamma/2$ and $b_l\ge e^{\gamma N}$. There is no upper bound on these bases. For a radius $w$ put

~~~math
M(w)=\lceil N^2/w\rceil,\quad K(w)=N(M(w)-1),\quad
\psi_w(u)\ \propto\
\left|M(w)^{-1}\sum_{m=0}^{M(w)-1}e^{2\pi i m u}\right|^{2N}.
~~~

Normalize to a probability. Its true degree is $K(w)$ and every coefficient has modulus at most one. The integral before normalization is at least $2^{-2N}/(3M)$ by $|u|\le1/(6M)$. Outside $w$ the integrand is at most $(2Mw)^{-2N}$, so leakage is at most $3M N^{-4N}$. Use $K_z=K(w_0)$ once at zero and $K_p=K(w_1)$ at positive times. A tuple is **good** if every integer row with $|h_0|\le K_z$, $|h_{l,i}|\le K_p$ and highest occupied positive time $1\le d\le M_N-1<2N$ satisfies

~~~math
\left|h_0+\sum_{l=1}^k\sum_{i=1}^d h_{l,i} b_l^i\right|\ge e^{\xi Nd}.
\tag{7}
~~~

Otherwise it is exceptional. In all choices below $\log\max(K_z,K_p)=O_B((\log N)^2)$. A single row is always good eventually by largest-term dominance, since the lower powers and constant cost at most $\max(K_z,K_p)b^d/(b-1)$.

**Sharp comparison.** Uniformly on good tuples and half-open arc indicators $g$ including the whole circle,

~~~math
\mathbb E_\mu\left[g(x)r(x)^j\prod_l X_{b_l}\right]
=\int g(t)r(t)^{k+j}\,d\mu(t)+O(N^{-B}a_N^{k+j}).
\tag{8}
~~~

Add $j$ independent uniform positive-time rows with the same actual $x$ at zero to represent $r(x)^j$. Shift zero **once** by $\psi_{w_0}$ and all actual positive coordinates independently by $\psi_{w_1}$. Leave auxiliary uniforms unchanged. Any excessive shift costs $e^{-\Omega(N\log N)}=o(N^{-B}a_N^{k+j})$. Outside that event bracket $g$ and all indicators by possibility and necessity about the shifted array at radii $(w_0,w_1)$. Conditional translation and the finite Fourier expansion give joint density $(\mu*\psi_{w_0})(t_0)+\mathcal R$ against product length, including the auxiliary rows. The first term sums all rows supported at zero. Each remaining coefficient is $\widehat\mu$ at the signed frequency in (7) times the kernel coefficients. Thus

~~~math
\|\mathcal R\|_\infty\le
\sum_{d=1}^{2N}(2K_z+1)(2K_p+1)^{kd}T(e^{\xi Nd}).
\tag{9}
~~~

* **Isotropic baseline.** Assume $T(e^u)\le C e^{-c\sqrt u(\log u)^2}$. Take $v_N=(\log N)^2/\log\log N$, $w_0=w_1=e^{-v_N}$, $K_z=K_p=K$. In (5) use $m=\lfloor1/(8w_0)\rfloor$. Then $\log\sqrt m=v_N/2+O(1)$, giving an exponent of order $\log N(\log\log N)^{3/2}$, enough for every power. Uniformly for $1\le d\le2N$,

~~~math
\frac{(kd+1)\log(2K+1)}{\sqrt{\xi Nd}(\log(\xi Nd))^2}
\ll_{k,\xi}\frac{\sqrt{d/N}}{\log\log N}=o(1).
~~~

* **Anisotropic comparison.** Assume (U1). Take $w_0=\exp(-(\log N)^2)$ and $w_1=N^{-B-4}$. Even (U) gives $\omega(2w_0)=O_D(N^{-D})$ for each fixed $D$ by (5). Now $K_p\le N^{B+7}$ and the log row count in (9) is at most $O_B((\log N)^2)+k(B+8)d\log N$. Dividing by $\sqrt{\xi Nd}\log(\xi Nd)$ gives a bounded ratio uniformly, using $d\le2N$. Choose the constant in (U1) strictly larger than this bound plus one.

In either case (9) is smaller than every inverse power. Integrate the error **only on the bracket support**. Its product Lebesgue volume is $O(a_N^{k+j})$ by §3 conditioned on each $t_0$. A global error estimate alone loses this factor. For the main term couple $t_0=t+S_0$ with $t\sim\mu$ and one independent shift. Except for leakage the new brackets lie within those at $(2w_0,w_1)$ around $(t,V)$ with independent uniform positive rows. Conditional telescoping costs at most a constant times

~~~math
a_N^{k+j}\omega(2w_0)+
a_N^{k+j-1}\int\mathbb E_V(U-L_-)\,d\mu .
~~~

This proves (8) by (6). The direct anisotropic argument passes all six tests. In (9) at $d\asymp N$ the positive-time count still costs $\Theta_{k,B}(N\log N)$ in the exponent. A fixed coefficient at $\kappa=1$ cannot cover all orders by this estimate. This is a limitation of the unweighted density bound. Nor does an upper bound on arc mass alone prove a lower bound on smoothing bias for every symmetric kernel.

## 5. Removing the extra logarithm by local refinement

Here we prove (8) under **(U)** with the same anisotropic widths and goodness condition. We keep the shifted density but integrate its Fourier terms against positive products of piecewise linear functions. We need control of the **sum of resolutions through each time** $d$, even when $d$ is small. We first work with one row. All constants in this section are fixed before $N$ tends to infinity.

### A finite tree of products

At level $l\ge2$ on the circle use the translates of the triangular hat $\max(1-2^l|x|,0)$ centered at multiples of $2^{-l}$, using circular distance. They sum to one. Each has integral $2^{-l}$ and sum of absolute Fourier coefficients one. Indeed the centered hat is a normalized interval self-convolution, with nonnegative summable coefficients adding to its value at zero. Writing $H_{l,a}$ for the hat centered at $a$, linear interpolation gives

~~~math
H_{l,a}=H_{l+1,a}+\tfrac12 H_{l+1,a-2^{-l-1}}+\tfrac12 H_{l+1,a+2^{-l-1}}.
~~~

Child supports are contained in parent supports. Both this inclusion and positivity of the three weights will be used.

Start with the partition in every positive coordinate at a fixed level $l_0$, to be chosen large. Refine individual factors by this identity, retaining their positive scalar weights. A node has a product of hats times a weight, with each closed support enlarged by $w_1$ for the possible original positive coordinate. Call the resulting product of enlarged supports the box. Allow point zero to be **arbitrary** when deciding refinement. A possible witness is an allowed length and arc giving strict failure for some point in the box with some point zero. Call a positive coordinate active if it occurs at a possible witnessing length and its enlarged support meets the boundary of that witnessing arc. Refine all active coordinates at once. In a descendant node witnesses can only disappear and supports shrink, so inactive coordinates stay inactive. At stage $l$ all active coordinates therefore have level $l$. Decisions depend only on the node, not the values within it.

Stop at $l_f=\lceil\log_2(1/w_1)\rceil$, or earlier if no coordinates are active. **Stop with an error flag** before a refinement at stage $l<l_f$ if the number active exceeds

~~~math
D_0'(N 2^{-l}+\log N)
\tag{10}
~~~

for a sufficiently large fixed $D_0'$. Branches and levels are finite. The resulting leaf products still sum to one. At every leaf, flagged or not, the levels $l_i$ of the factors through any positive time $d\le 2N$ satisfy

~~~math
\sum_{i\le d}l_i
\le l_0d+\sum_{l=l_0}^{l_f-1}\min(d,D_0'(N2^{-l}+\log N))
\le C_2\sqrt{Nd}.
\tag{11}
~~~

Indeed the geometric part is bounded using $\min(d,D_0'N2^{-l})\le\sqrt{d D_0'N2^{-l}}$, and $O_B(\log^2 N)$ is $o(\sqrt N)$. The coefficients in (11) may depend on $B,C'$ and the test.

### Probability of a flag under product length

For **any** fixed $P>0$ we can arrange that the union of the unexpanded supports of flagged leaves has positive-coordinate product volume $O(N^{-P}a_N)$. The following proof is uniform in point zero. In particular it does not sum a probability bound separately over the leaves.

Let $V_i$ be independent uniforms in the positive coordinates. Suppose $V$ belongs to such a support at stage $l$, put $r_l=2^{-l}$, $D_l=Nr_l+\log N$. For each possible witness, all membership changes on going to $V$ can occur only in active positions, with enlarged diameter $\le 2r_l+2w_1\le4r_l$. Thus expand the witness by $5r_l$ at each end and round outward to a $1/N$ grid. Obtain an arc $A$ of length $v$ containing all the relevant hits of $V$. Its endpoints differ from the original ones by at most $5r_l+1/N$ in the lifted interval. Since a witness has length $<1-\epsilon$, choose $l_0$ large so $v<1$. There are at most $N^2$ grid arcs. Omitting point zero and at most $O_{C'}(\log N)$ extra samples gives for the first $m=N-1$ positive coordinates

~~~math
\sum_{i=1}^m \mathbf1_A(V_i)\ge m(v+\epsilon)-C_3D_l .
\tag{12}
~~~

The constant $C_3$ is independent of $D_0',l_0$. For the fixed test use only the grid enlargement of $J$. Every active $V_i$, including any later than $m$, is within $O(D_l/N)$ of an endpoint of one of these arcs.

For a scan take $p_*$ as tilt length, and for the fixed test use $p$. Let $\tau>0$ be its optimizing Bernoulli tilt. Set

~~~math
f(v)=\tau(v+\epsilon)-\log(1-v+ve^\tau),\qquad
q_A=\frac{e^{\tau\mathbf1_A}}{1-v+ve^\tau}.
~~~

For scans $f$ is strictly convex in $v$, with value $I$ and derivative zero at $p_*$ by the stationary equation for $\Phi$. Thus $f(v)\ge L$ on $[0,1]$, with a fixed strict gap outside a compact subinterval of $(0,1)$ containing $p_*$ in its interior. For fixed $J$, $f(v)\ge L-O(D_l/N)$ by bounded derivative, and $v$ stays in a compact interior interval. On (12), $\prod_{i\le m} q_A(V_i)\ge\exp(NL-C_4 D_l)$, using $m=N-1$. For scans, outside the compact interval there is an additional positive linear term in the exponent, so the probability there is $O(e^{-NL-c_3 N})$ by making $l_0$ large. This choice precedes the thresholds below.

Two interior arcs $A,A'$ satisfying (12) have joint probability at most

~~~math
e^{-NL+C_4D_l}
\left(\int\sqrt{q_A q_{A'}}\right)^m
\le e^{-NL+C_4D_l-c_4 N|A\triangle A'|}.
\tag{13}
~~~

Indeed on their symmetric difference one square root is uniformly above one and the other uniformly below, and the integral is one minus half the squared distance. Fix an arbitrarily large $Q$. A union over at most $N^4$ pairs shows that, except for probability $O(e^{-NL}N^{-Q})$, all qualifying interior arcs differ by at most $C_5D_l/N$ in symmetric difference. Choose $C_5$ after $C_4,c_4,Q$. This forces their respective starts and ends to be within $C_6 D_l/N$ in circular distance. To see this, the length difference is bounded by the symmetric difference. Equalize lengths at fixed start, at most doubling the difference. For equal length $v$ the difference is $2\min(\mathrm{dist}(\text{starts}),v,1-v)$, and $v,1-v$ are bounded below. For differences above this fixed scale increase the constant using the circle diameter.

Choose any qualifying arc $A$ as anchor. All active coordinates must now lie in the two bands about its endpoints of total length at most $C_7D_l/N$. Under the product tilt $q_A$ on the first $m$ positives, the band count $Y$ among them satisfies $\mathbb E e^Y\le e^{C_8D_l}$ by bounded density and independence. The remaining $O_{C'}(\log N)$ coordinates can all be charged deterministically. Thus (12) and more than (10) active coordinates cost, for this anchor, at most

~~~math
\exp\big(-NL+(C_4+C_8+C_9-D_0')D_l\big).
~~~

Here $C_9D_l$ bounds the number of later coordinates. Take $D_0'$ large after all preceding constants. Union over the $N^2$ possible anchors and $O_B(\log N)$ stages, taking $Q>P+4$. This proves the flag bound, including the fixed test where no pair comparison is needed. The slack $C_4D_l$ in (12)–(13) is paid **at the very stage of stopping**.

### Brackets and integration

For an unflagged leaf and shifted point zero $t_0$, use upper and lower indicators for the enlarged box with zero allowed within $w_0$ of $t_0$. For a flagged leaf use one and zero. Multiply by the leaf product and sum. These brackets work on all shifts within their radii. On an unflagged leaf containing the shifted positive vector $V$, every coordinate still variable for a possible witness has level $l_f$, hence enlarged diameter at most $4w_1$. In evaluating either bracket we may reset all other labels to $V_i$ simultaneously. Indeed any witnessing arc for either vector is possible on the box and has unchanged membership on all reset labels in its length. This proves preservation of passage as well as failure. The brackets therefore lie between the ordinary envelopes at radii $(w_0,4w_1)$ about $(t_0,V)$. Here and below this sandwich on unflagged leaves allows the additive flag contribution. The main term after coupling uses (6) with $(2w_0,4w_1)$, and the flag bound with $P>B+2$. At every $t_0$ the product-length integral over positive coordinates of one row's upper bracket is $O(a_N)$, by §3 and the flag bound. Use ordinary envelopes for the $j$ auxiliary uniform rows.

More explicitly, if $P_\nu$ are the weighted leaf products and $u_\nu(t_0)$ their upper indicators, the row upper bracket is $\sum_\nu u_\nu(t_0)P_\nu(V)$. The flag part is bounded pointwise by the indicator of the union of flagged supports since the products sum to one. The lower bracket uses the same products. Thus no disjointness assumption about overlapping supports enters the volume estimate.

For the error term fix a leaf in each actual row and fix $t_0$. At a positive coordinate with level $l_i$, integration against its hat has zero-frequency factor $2^{-l_i}$ and sum of absolute Fourier factors at most one. At every time above the last occupied time $d$, only its zero factor occurs. Divide by the product of all hat integrals, carrying the positive weights unchanged. By (7) and (11), the absolute integrated remainder relative to this product is bounded by

~~~math
(2K_z+1)\sum_{d=1}^{2N}
\exp\big(k C_2(\log 2)\sqrt{Nd}\big)\,T(e^{\xi Nd}).
\tag{14}
~~~

This uses only frequencies already present in the finite shifted density. The hats need no frequency cutoff of their own. Choose $A$ in (U) with $A\sqrt\xi>k C_2\log 2+2$. Since $\log(2K_z+1)=o(\sqrt N)$, (14) is $O(e^{-\sqrt N})$. At fixed $t_0$ the leaf decisions are scalars. Summing the weighted integrals of contributing leaves recovers at most the product of the upper bracket volumes, $O(a_N^{k+j})$, including the auxiliary rows. Integrate in $t_0$ and use the leakage and coupling of §4. This proves (8) under (U), without an extra logarithmic multiplier or an initial sample cut. The new step is (11) **together with** the relative flag bound. Counting the full density as in (9) would not give (14).

### Single rows and persistence

The argument also works with point zero omitted in the test, dividing by $n-1$ and using $a_{N-1}$ instead of $a_N$. Index positive times as before, omit the zero variable in the brackets and use only free labels in the bands. In (12) changing the count threshold by one is harmless. Thus the single-base estimate for this auxiliary test is $a_{N-1}(1+O(N^{-B}))$ after truncation error is covered.

For $N\le n\le3N$ and $b\ge e^{\gamma N}$ apply the **instantaneous** single-row proof at exponent $\gamma/3$. The probabilities are $O(n^\alpha e^{-nL})$. Summing beyond $N+\lceil C'\log N\rceil$ up to $3N$ costs $O(a_N N^{-LC'/2})$, and (4) covers the rest. For any target $P$ choose $C'>2P/L$. The full single-base cost is therefore $\int r_N\,d\mu+O(N^{-P}a_N)=a_N(\int W\,d\mu+o(1))$, uniformly without an upper base cap. The power saving concerns $r_N$, with no such rate assumed for its convergence to $W$. For joint laws first truncate, then expand moments, and restore the omitted **event once** at cost $O(M a_N N^{-P})$ for $M$ candidates.

## 6. Exceptional tuples and coarse costs

Put $K=\max(K_z,K_p)=e^{o(N)}$. All comparisons below use fixed $k$. In a shell $[B_0,B_0 N^{2A}]$, $B_0=H N^{-A}\ge e^{\gamma N}$, $\log H\asymp N$, let a search set have $M$ members. The exceptional ordered distinct $k$-tuples number at most

~~~math
M^{k-1}e^{\xi N+o(N)}.
\tag{15}
~~~

For $d=1$ freeze all but one base with nonzero coefficient. At each coefficient pattern at most $1+2e^{\xi N}$ integers fit. For $d\ge2$ let $P=b_a^i$ be a largest occupied power, possibly at $i<d$. Record just the leader, each occupied row's top time and signed top coefficient. These choices cost $(O_k(NK))^{O(k)}=e^{o(N)}$. Since $P/B_0\ge B_0^{d-1}>e^{\xi Nd}$, geometric summation of all lower terms and inclusion of $h_0$ confine the leader to

~~~math
|h_{a,i} b_a^i-S|\le(2k+2)K b_a^i/B_0
~~~

for fixed signed $S$ from the other tops. The relative error tends to zero, so the signs must agree and the log interval for $b_a$ has width $O_k(K/(iB_0))$. Intersecting with the shell leaves $O_k(1+K N^{2A})$ choices. No lower strings have been enumerated.

For $M$ arbitrary large bases without an upper cap, the distinct exceptional **pairs** number at most $M e^{\xi N+o(N)}$. Fix the larger $b>c$. Both rows must occur. First powers are as above. At top times $i,j$ with $d=\max(i,j)\ge2$ use $\max(b^i,c^j)/c\ge c^{d-1}>e^{\xi Nd}$. The signs oppose and for magnitudes $u,v\in[1,K]$, $X=ub^i,Y=vc^j$ satisfy $|X-Y|\le3K(X+Y)/(c-1)$. Thus $\max(X,Y)/\min(X,Y)\le1+12K/(c-1)$. Bernoulli's inequality applied to the ratio of the larger to smaller of $(ub^i/v)^{1/j}$ and $c$ gives $j|(ub^i/v)^{1/j}-c|\le24K$. This counts smaller partners at fixed $b,i,j,u,v$ even with arbitrarily unequal scales.

### Cutoff and deletion

Use **fixed-degree** majorants of §2 with fixed slack at each $\rho<L$ close to $L$. Write $s_c=\lceil N/\log N\rceil$ under (U1) and all stronger rows of the table. Set $T_c=\exp(\gamma Ns_c/2)$. Then for any fixed $k,C_0$,

~~~math
C_0^{2kN}T(T_c)=e^{-\omega(N)}
\tag{16}
~~~

as an upper bound, since $\sqrt{\log T_c}\log\log T_c\asymp N\sqrt{\log N}$. At $\beta=3/5$ the exponent $(N s_c)^\beta$ beats $N$, whereas the old $\sqrt N$ time cut gives only $O(N^{9/10})$. Under just (U), let $j_N$ be the largest integer $1\le j\le\log N$ with $u_j\le\gamma N/2$, taking the thresholds from (U). Eventually it exists and tends to infinity. Use $s_c=\lceil N/j_N\rceil$ instead. Then $j_N\sqrt{\log T_c}\gg N\sqrt{j_N}$ proves (16) again. Both cuts are $o(N)$ and are used only for coarse costs.

For distinct bases in the shell, discard times below $s_c$. In any nontrivial signed sum of modulus $<T_c$ with coefficients bounded by fixed $K_0$, take leader $P=b_a^i$ and keep powers from $PH^{-D}$ to $P$, $D=k^2+2$. Then $T_c/P\le e^{-\gamma Ns_c/2}\le H^{-D}$. The discarded sum divided by $P$ has modulus at most $2kNK_0H^{-D}$. Comparing logarithms shows each kept top exponent $i+d_l$ has $|d_l|=O(1+\log N)$, and the kept powers in one row span at most $2D$ steps. Record the leader row, active rows, offsets and signed strings $h_{l,u}$ down from those tops, padded with zeros. Since $d_a=0$ there are $O_{k,K_0,A}((1+\log N)^{k-1})$ patterns. For each,

~~~math
\left|\sum_l c_l z_l^i\right|\le(2kNK_0+1)H^{-D},\qquad
z_l=b_l/b_a,\qquad c_l=b_l^{d_l}\sum_{u=0}^{2D}h_{l,u} b_l^{-u}.
~~~

In particular $|c_a|\ge1-K_0/(b_a-1)\ge1/2$ despite all signed lower cancellations. Partition possible leaders into blocks of **length $\lceil\sqrt N\rceil$**. If a pattern with $m$ active rows occurred at $m$ indices in a block, subtract the smallest $i_1$ from all indices and absorb $z_l^{i_1}$ into the unknowns. The leader unknown stays $c_a$. The resulting generalized Vandermonde matrix has cofactors $e^{o(N)}$ in upper bound since $N^{-2A}\le z_l\le N^{2A}$. By [GF-690 (6)](../../phase95/Fluctuations/README.md) its absolute determinant is at least

~~~math
c_m N^{-2Am\lceil\sqrt N\rceil}(H N^A)^{-m(m-1)/2}
\ge e^{-o(N)}H^{-m(m-1)/2}
~~~

by integer spacing. Cramer's rule gives $|c_a|\le e^{o(N)} H^{-D+m(m-1)/2}=o(1)$ independently of the other unknowns. Thus each pattern and block has at most $m-1$ possible indices. Delete all these leader positions, $O(\sqrt N(1+\log N)^{k-1})=o(N)$ in total. A remaining near-relation extends by zeros and would have had its leader deleted.

The deleted positions and early times fit the rounding slack. Product integration at any chosen witnessing lengths gives at most $e^{-k\rho N+o(N)}+C_0^{2kN}T(T_c)$ by (16). Union over the fixed grids and $O((1+\log N)^k)$ horizon choices. First take the uniform upper limit of $N^{-1}$ times the log probability, then let $\rho\uparrow L$. This proves

~~~math
\mathbb E_\mu\prod_l X_{b_l}\le e^{-kNL+o(N)}.
\tag{17}
~~~

There is no majorant assumed at equality $\rho=L$.

### Strict pair gain without a shell

For any instantaneous distinct pair $b>c\ge e^{\gamma N}$ we claim a bound $O(e^{-(L+\eta)N})$ for some $\eta>0$ independent of $\xi$. Here are the details of the [GF-690 §6](../../phase95/Fluctuations/README.md) matching step with (16). For each scan length $v\in[0,1]$, or the fixed length, choose $t>0$ so

~~~math
F_v(t)=t(v+\epsilon)-\log(1-v+ve^t),\qquad
\tfrac3{10}F_v(t)+\tfrac25 F_v(t/2)>L/2 .
~~~

Concavity gives $F_v(t/2)\ge F_v(t)/2$, strictly at an interior optimizer. Else use a value above $L$ when the supremum exceeds $L$, including the scan endpoint $v=1-\epsilon$ by the strict entropy gap and infeasible lengths by large $t$. Compactness supplies finitely many choices with uniform slack retained after rounding and displacement reduction. Use full and half tilts with means as close as needed and common fixed degree $K_0$.

After the coarse cut match indices when $|i\log b-j\log c|\le D'=\log(4K_0+4)$. Within-row gaps exceed $2D'$, giving a matching. If the number is $\lambda' N\le3N/5$, make two products using half tilts on all unmatched positions of both rows. On matches take only row one's full tilt in the first product and only row two's full tilt in the second, using each row's own arc and tilt. Their geometric mean exceeds one on joint failure with these witnesses. In each product active powers are separated by ratio greater than $4K_0+4$, so a nonzero sum has modulus at least $3c^{s_c}/4>T_c$. Apply (16) and Cauchy–Schwarz. The rate per row up to the chosen slack and $o(1)$ is

~~~math
(\lambda'/2)F_v(t)+(1-\lambda')F_v(t/2),
~~~

minimized at $3/5$, giving a strict gain after addition.

Otherwise consecutive smaller-row indices match consecutive larger-row indices, since $2\log b>\log c+2D'$. Hence $0<\log(b/c)\le2D'$. Use fresh full tilts at $L/2<\rho<L$ and degree $K'$. For any sum below $T_c$ in modulus, $T_c\le c^{s_c}/c$ eventually. As in the partner count both rows occur with opposite top signs, and taking logs gives

~~~math
|(i-j)\log b+j\log(b/c)+\log(u/v)|\le 12K'/(c-1).
~~~

There are $O(1)$ possible differences since $\log b\ge\gamma N$. At fixed difference and magnitudes the spacing $\log(b/c)\ge1/(2c)$ gives $O(1)$ possible $j$. Delete all corresponding $i$ from the larger row. Integration using (16) gives rate at least $2\rho-o(1)$. The finite union over arcs completes the claim.

## 7. From comparisons to laws

Choose $0<\gamma<L$ and $0<\xi<\min(\gamma/2,L,\eta)$. For any subset of distinct shell tuples with $M\le e^{NL} N^{O(1)}$, the sum of absolute errors in (8) divided by $a_N^j$ is at most

~~~math
O(N^{-B}(M a_N)^k)+
M^{k-1} e^{\xi N+o(N)}(e^{-kNL+o(N)}+O(a_N^k)).
\tag{18}
~~~

Indeed $r\ll a_N$ and (15),(17) handle the exceptions. The second term is at most $e^{-(L-\xi)N+o(N)}$. Only here and in the analogous pair estimate do we absorb the subexponential counting loss. The first term can save any fixed power by choosing $B$ large. The truncation constant $C'$ is fixed separately from $B$.

**Counts and lattice effects.** Omit the first $\lfloor h_N/N^4\rfloor$ ranks at cost $O(N^{-4})+E_N$ by (3) and the one-row bound. Up to the required endpoint the remaining $M$ bases satisfy $M a_N\to z$. They occupy a shell with $H=h_N$ for natural order, progressions and primes (Chebyshev gives $p_j\asymp j\log j$), or $H=h_N^d$ for fixed $d$-th powers with shell exponent, for example, $A=4d+2$. Truncate before taking moments. For every fixed $k$ and arc indicator $g$ the retained count $Z$ satisfies

~~~math
\mathbb E_\mu[g(Z)_k]=(M)_k\int g r^k\,d\mu+o(1)
\longrightarrow z^k\int g W^k\,d\mu ,
~~~

where $(Z)_k$ is the falling factorial and $g$ multiplies it. Bonferroni bounds for exactly $\ell$ hits use alternating terms $\mathbb E_\mu[g(Z)_{\ell+k}]/(\ell!k!)$. Take $N$ to infinity at each fixed order, then send the even and odd orders to infinity by boundedness of $W$. Restore the omitted events in probability, with no assertion about their higher moments. Approximate $g$ from above and below by dyadic cell suprema and infima. The integrated gap tends to zero by continuity almost everywhere and bounded convergence. This proves (1).

For instantaneous $J$ put $q=p+\epsilon$, $d_N=1-\{Nq\}$ (one at equality) and $\tau=\log(q(1-p)/(p(1-q)))$. Along $d_N\to d$ use [GF-690 §2](../../phase95/Fluctuations/README.md) to get $h_N a_N\to C(d)=e^{-\tau d}/((1-e^{-\tau})\sqrt{2\pi q(1-q)})$. By monotone squeezing at the moving argument, with $\theta=\mu(J)$,

~~~math
\Pr_\mu(F>zh_N)\to
\theta e^{-z C(d) q/p}+(1-\theta)e^{-z C(d)(1-q)/(1-p)} .
~~~

For rational $q$ and persistence use the positive series [GF-690 (10)](../../phase95/Fluctuations/README.md) on each fixed denominator residue. The mixture collapses exactly at $\theta=0,1$, with a single reflected Gumbel on taking logs. Otherwise distinct rates give strictly positive rate variance.

**Arbitrary orders.** For $M$ large bases of arbitrary sizes center their instantaneous count $Z$ at $Mr(x)$. The diagonal costs $O(M a_N)$ using instantaneous notation. The pair and mixed terms in the square use (8) at $(k,j)=(2,0),(1,1)$, canceling the main quadratic term up to $O(Ma_N^2)$. Exceptions cost at most $M e^{\xi N+o(N)}(O(e^{-(L+\eta)N})+O(a_N^2))=o(Ma_N)$. Hence

~~~math
\mathbb E_\mu (Z-Mr(x))^2\ll M a_N+N^{-5}(M a_N)^2 .
~~~

Among $\lfloor t h_N\rfloor$ entries at most $e^{\gamma N}$ are small. On a void the deviation is at least a constant times $M a_N$. Instantaneous hits suffice for the late tail, and (3) and full single-base bounds handle the early tail. Uniformly over infinite predetermined injective lists, even varying with $N$,

~~~math
\Pr_\mu(R\le h_N/t)\ll t^{-1}+E_N,\qquad
\Pr_\mu(R>t h_N)\ll t^{-1}+N^{-5}.
~~~

The first holds for all $t\ge1$, the second in particular for $1\le t\le N^A$ for any fixed $A$. Thus $\log R=\log h_N+O_{\Pr_\mu}(1)$, with eventual almost sure half-width $(1+\zeta)\log N$ for each fixed $\zeta>0$ and prescribed sequence of lists by summability. General lists receive no Poisson assertion.

**Naming.** For the [GF-696](../../phase96/Resources/README.md) plain machine with auxiliary $N$ let $C_x$ be the minimum length naming any failing base without a clock or output cap. At cutoff $\lfloor\log_2 h_N-u\rfloor$ the predetermined image has size at most $2^{1-u}h_N$ (empty for negative cutoff). Thus uniformly for $u>0$,

~~~math
\Pr_\mu(C_x\le\log_2 h_N-u)\ll 2^{-u}+E_N .
~~~

Copying $F$ costs $\le\log_2 F+O(1)$ bits. The late rank bound yields $C_x=\log_2 h_N+O_{\Pr_\mu}(1)$ and $C_x=\log_2 F+O_{\Pr_\mu}(1)$. For deterministic $u_N\ge0$ with $\sum 2^{-u_N}<\infty$ use $t=\min(2^{u_N},N^2)$ for eventual error $\le u_N+O(1)$ almost surely. Taking $\zeta/2$ first absorbs constants for half-width $(1+\zeta)\log_2 N$. The [GF-694 §5](../../phase96/Description/README.md) conditional prefix version is $m+K(m\mid N)+O_{\Pr_\mu}(1)$, $m=\lfloor\log_2 h_N\rfloor$. Indeed its Kraft counting lemma bounds the image at length $m+K(m\mid N)-u$ by $2^{m-\lfloor u/2\rfloor}$ for large fixed integer $u$ and large $N$. Apply the same image estimate, and encode $m$ followed by $m+O(1)$ raw bits for the upper bound at any fixed tail probability. No effective selection of the program is required.

### Marked fourth moment and winners

Write $h=h_N$. Restrict natural order to $[b_0,N^2 h]$, $b_0=\lceil h/N^4\rceil$. The earlier error is $O(N^{-4})+E_N$, the void beyond the upper endpoint costs $O(N^{-2})$, and the omitted persistence costs $O(N^{-4})$ by taking $P\ge6$. For each candidate $b$ let $m_b=b-b_0$ and let $Z_b$ count hits among **all** earlier retained integers. For marks $\mathcal M$ sum $\mathbb E_\mu[X_b\mathbf1_{\{Z_b=0\}}]$ over marked candidates.

Through $T_0h$ for fixed $T_0\ge2$ use Bonferroni terms $X_b(Z_b)_k/k!$. By (18) their summed expectations at fixed order equal the sum of $\binom{m_b}k\int r^{k+1}\,d\mu$ up to any inverse power. The model sums are bounded by $C a_N\#(\mathcal M\cap[2,T_0h])(CT_0)^k/k!$, with $O_{T_0}(h/N)$ marks for primes and $O_{T_0}(h)$ for residues. Taking $N$ large before the order gives error $o(1/N)$ or $o(1)$ respectively against the model. Replace $(1-r)^{m_b}$ by $e^{-br}$ with relative error $O_{T_0}(N^{-4}+1/h)$.

For $T_0 h<b\le N^2h$ bound the summand by a constant times

~~~math
\frac{\mathbb E_\mu[X_b(Z_b-m_b r(x))^4]}{(m_b a_N)^4}.
~~~

Expand the fourth power and replace $Z_b^{4-j}$ by its Stirling sum of falling factorials $(Z_b)_p$, $p+j\le4$. This retains repeated-index terms with their correct multiplicities. Each tuple has $p+1$ distinct bases and its largest base specified. As $m_b\ge h$ eventually, the weight $m_b^j/(m_b a_N)^4\ll a_N^{-j}$, so (18) bounds all exceptional errors by $e^{-(L-\xi)N+o(N)}$. At fixed $b$ the good errors total $O(N^{-B}a_N(m_b a_N)^{p+j-4})=O(N^{-B}a_N)$. Their sum is $O(N^{2-B})$, at most $O(N^{-4})$ for $B\ge6$.

In the replacement model given $t$, the candidate is independent of the earlier binomial count of mean $u=m_b r(t)$. Its count's fourth central moment is at most $u+3u^2$ by expanding centered Bernoulli variables. Hence the model summand is $O(a_N/(b a_N)^2)$. On $[sh,2sh)$ this costs $O(1/(Ns))$ for primes by Chebyshev and $O(1/s)$ for all integers. The second moment would lose the summable $1/s$ on dyadic blocks. Sum over $s=2^iT_0$ and let $T_0$ grow. The exponential model has the same tail bounds even beyond $N^2h$, and its omitted early sum is $O(N^{-4})$. Consequently

~~~math
\Pr_\mu(F\in\mathcal M)
=\sum_{b\in\mathcal M}\int r(t)e^{-b r(t)}\,d\mu(t)+o(1/N)
~~~

for primes or primes in a fixed class, and with $o(1)$ for any fixed residue class. The geometric sum tends uniformly to $1/m$ for a class modulo $m\ge1$. Chebyshev through $h$ gives the matching prime lower bound, hence $\Pr_\mu(F\ \mathrm{prime})=\Theta(1/N)$. Under the prime number theorem $\pi(X)\sim X/\log X$ (**External input**) the equivalent is $1/(NL)$. Under its fixed progression form $\pi(X;m,d)\sim X/(\varphi(m)\log X)$ (**External input**) it is $1/(\varphi(m)NL)$ for a reduced class. Indeed scaled counts at $b/h$ weighted by $(\log h)/h$ converge on compact intervals of $(0,\infty)$ to length times the indicated density. The kernels $u e^{-su}$ with $u=h r(t)$ are uniformly Lipschitz there and integrate to one on $(0,\infty)$. Chebyshev bounds the scaled part below $\delta h$ by $O(\delta)$ in the limit and the preceding tail bound handles infinity. For a nonreduced class only prime divisors of $m$ can win, costing $O_m(E_N)$.

## 8. Controls and scope of the audit

At $J=[0,1/4)$, $\epsilon=1/2$, the two intensities are $3,1/3$. For the periodic density $1/2+15x^2(1-x)^2$, integration gives total mass one, $\theta=181/1024$ and mean intensity $103/128$. Its matched endpoint derivatives through order two give polynomial Fourier decay by integration by parts. For fair ternary Cantor $Y=\sum_{j\ge1}2B_j3^{-j}$ with independent fair bits, [GF-665](../../phase93/Images/Decay.md) gives exponent $1/36$ for the curved images $X_1=\sqrt{1+Y}-1$ and $X_2=\{1/(1+Y)\}$ at integer frequencies, with constants $32814,87792$. The first has $\theta=1/2$ since $9/16$ is in the middle gap. The second has $\theta=0$ since $Y=0$ has probability zero. Both are singular by Lipschitz images of a null set. Their intensities average to $5/3$ and $1/3$, respectively.

**Concentration at two.** Mix the uniforms on $[0,2^{-m})$, $m\ge1$, with weights $S_{m-1}-S_m$ where $S_m=\exp(-\sqrt m\log(m+2))$. For $2^j\le |h|<2^{j+1}$, splitting at $\lfloor j/2\rfloor$ bounds the modulus by $2^{1-j/2}+S_{\lfloor j/2\rfloor}$, giving (U). For either scan or the fixed test on $[0,p)$ choose $2^{-k_0}<\min(p,1-\epsilon)$, omitting $p$ for scans. Every $x<2^{-(N-1+k_0)}$ stays in $[0,2^{-k_0})$ through the first $N$ dyadic samples. Hence $\Pr(F=2)\ge S_{N-2+k_0}$ exceeds every exponentially small bound eventually. The GF-700 counterexample survives (3).

**Purely singular witness.** Fix $1/2<\beta<1$, $c_0>0$. Now set $S_m=e^{-c_0 m^\beta}$ and mix the laws of $2^{-m}X_1$ with the same weight formula. This $\mu_{\beta,\mathrm{sing}}$ is a probability on a countable union of null sets. GF-665 applies at **real** frequencies for the unwrapped $X_1$. For $2^j\le |h|<2^{j+1}$ split at $m_*=j-\lceil36c_0j^\beta/\log 2\rceil$, eventually positive. The first part costs at most $32814 e^{-c_0 j^\beta}$ and the rest $S_{m_*}$. This yields $T(e^u)\le C e^{-c u^\beta}$ for every $0<c<c_0/(\log 2)^\beta$.

At $h=2^k$ all $m\ge k+2$ give real part at least $1/2$ since $X_1<1/2$. The part $m\le\lceil k/2\rceil$ costs $O(2^{-\lfloor k/2\rfloor/36})=o(S_{k+1})$. For $\lceil k/2\rceil<m\le k+1$ put $r=k-m\ge-1$. By the derivative bound on $[k/2,k+1]$,

~~~math
(S_{m-1}-S_m)/S_{k+1}
\le a_k e^{a_k(r+2)},\qquad a_k=c_0\beta(k/2)^{\beta-1}.
~~~

Eventually $a_k\le(\log 2)/72$. Multiply by $32814\,2^{-r/36}$ (also a trivial upper bound at $r=-1$) and sum geometrically to get $O(a_k)$. Thus the real part is at least $S_{k+1}/3$ eventually. No polynomial decay holds. All components lie in $[0,1/4)$ and the mass on $[0,1/8)$ is $(1+e^{-c_0})/2$ by the first Cantor bit. Also $\Pr(F=2)\ge S_{N-3+k_0}$ since the supports lie below $2^{-(m+1)}$. This matches the stretched power of (3) for these tests. Taking rank one, a constant literal for base two, or the prime class $2\bmod 4$ shows why one cannot generally demand exponential decay of the small-base contribution in §7.

**Audit verdict.** E0's anisotropic implication under (U1) is proved as stated by §§2–4,6–7. Its invariant-rank step requires excluding *both* wraps and crossings. Its blanket necessity claims about smoothing do not follow from symmetry or from a limiting jump alone. A bound on a Fourier remainder is not a lower bound on the actual error. Section 5 bypasses the remaining count in (9). The smallest multiplier justified here is one in the universal formulation (U), with no optimality claim. The first unsupported step for a single fixed coefficient in (U) is domination in (14) for arbitrary $k$ and accuracy, as well as the freedom to choose the coefficient in (3). No uniform-order adaptive search law or infinitely-often prime conclusion follows.

## 9. Finite Lean 4 interface for E1

These are proposed finite statements, not declarations. Use natural indices, integer frequencies and real nonnegative costs. The following decomposition leaves Fourier decay, the existence of majorants and infinite limits on paper.

1. **Partition.** Given $s<n$, positive $D,m_0$, form the residue lists $s+r+jD<n$ for $0\le r<D$ in increasing $j$. For a list of length $M>0$ put $l=\max(1,M\mathbin{\mathrm{div}}m_0)$. Slice at offsets $0,m_0,\ldots,(l-1)m_0,M$. Prove the nonempty slices partition the natural interval from $s$ through $n-1$, are step-$D$ progressions, number at most $n-s$, and have lengths $<2m_0$. If $D>1$ assume $D(m_0+1)\le n-s$. Then each slice either has length at least $m_0$ or is the unique whole remainder with $D=1$. Prove by summing over this partition that $\sum_{i=s}^{n-1}z_i>0$ forces a positive slice sum for any real $z_i$.
2. **Signed frequency.** For $b\ge2$, $K<b^D$ and integer coefficients $|h_j|\le K$ on a slice starting at $a\ge s$, prove that a nonzero vector gives $|\sum_{j<m} h_j b^{a+jD}|\ge b^s$. Split at the least nonzero $j$ and use divisibility of every later term by one additional factor $b^D$.
3. **Finite transfer.** For each base $2\le b\le H$ take the partition above, possibly varying $D,m_0$. Let $f_b\ge0$ be bounded by the sum of the charges over all pairs of one of $G$ arcs and one block (the finite union bound). Assume each charge is $\le q^m+C^m t_b$, $0<q<1$, $C\ge1$, $t_b\ge0$, $C^{2m_0}t_b\le u_b$ and $q^{m_0}\le u_b$. Derive by the partition dichotomy

~~~math
\sum_{b=2}^H f_b\le G\left(Hq^{n-s}+2n\sum_{b=2}^H u_b\right).
~~~

For integral $P\ge3$, $u_b=(bn)^{-P}$, bound the base sum by $n^{-P}$ via $b^{-P}\le1/(b-1)-1/b$. If $Hq^{n-s}\le z^n$, $0<z<1$, summing over $2\le N\le n\le R$ gives at most $G(z^N/(1-z)+2/(N-1)^{P-2})$, since $n^{1-P}\le(n-1)^{2-P}-n^{2-P}$. This finite bound is independent of $R$.

## 10. Finite certificate

The signed test uses all length-four coefficient vectors of modulus at most three at bases two through five. Partitions cover $8\le n\le64$ with a quarter cut and all $1\le m_0\le n+1$ meeting the stated shortest-progression condition. The bandwidth comparison uses $N=2^{256}$ at six time indices including both ends. The refinement check exercises 8,192 prefixes at $N=4096$. On the eight-point circle it also enumerates all $8^3$ triples of radius-one cells for each of the three arc families at tolerance $1/2$ and lengths three and four. For every possible witness it checks that inactive memberships stay constant. The negative control disallows the contribution of point zero during refinement and detects an unsafe reset.

Run **python -I -B verify.py** and **python -I -B -O verify.py** from fresh directories with a copy of [verify.py](verify.py). Compare stdout as bytes with [expected.txt](expected.txt) and require empty stderr. The program uses integers and rational numbers only. Its dyadic inequalities are finite instances in base-two units. Logarithms used for the cutoff are bounded by a rational series with a geometric remainder. The certificate checks signed frequencies, partitions, tail budgets, concentration and singular splitting, rank bands, bandwidths, determinant losses, adaptive hats and a conditional fourth moment. Deliberate invalid inputs must raise ValueError. These checks are separate from the paper proof.
