# The separated exception bound and the cost of averaging its determinant rows

This calculation isolates the earlier one-exchange budget. The [full comparison](Spread.md) supersedes that spacing for the final results. The [cost review](../../../reviews/phase88/B-cost.md) distinguishes the two tests.

**Paper proof.** Fix distinct positive integers $a,c$, an integer base $B\ge2$, and $x=\log(a/c)$. For sufficiently large integers $d$, there are explicit $m=O(d^2\log d)$ and $R_d,U_d>1$ with $\log R_d,\log U_d=O_{a,c}(m\log m)$ such that, for every integer $D\ge1$, no $m$ integers in

~~~math
 \mathcal E_d(D;B)=\{n\in\mathbb Z_{\ge1}:\|DB^n x\|\le B^{-n/d}\}
~~~

satisfy $n_1\ge U_d(1+\log D)$ and $n_{i+1}\ge R_d n_i$. The constants below work uniformly in the integer base. The exceptions above the cutoff are covered by at most $m-1$ intervals $[n,R_dn)$, by repeatedly taking the least uncovered exception. The cover gives a total logarithmic budget $(m-1)\log(4R_d)=O_{a,c}(d^4(\log d)^3)$ when each interval is extended to $[n,4R_dn)$. Its starting points can be arbitrarily large in this argument.

Using the exact row mean and optimizing the distinct-label cost on both sides still requires $m=\Omega(d^2\log d)$ along successful sequences with $m,d\to\infty$ in the test in §4. The obstruction applies to those estimates, including their denominator allowance. It leaves other interpolation constructions and sharper denominator estimates open.

Base `bfd69d2580c3eaf79b5a867c2144812a8d22ba29`, tree `dfe9dbaa7e64991723ad27b1bccd0e655e4424d2`. Scope is B1 and the dimension part of B2 in the [dispatch](../../../docs/phase88-dispatch.md). The proof uses classical algebraic geometry and complex analysis. The Phase 87 reviews concern the earlier proof. Cross-model review is not independent human peer review.

## 1. The interpolation interface

Take rational weights $W=(w_0,w_1,\ldots,w_m)$ and $V=(v_0,w_1/\theta,\ldots,w_m/\theta)$, all positive, with $0<\theta<1$. At $K$ points $(y_j,c_{j1},\ldots,c_{jm})$ with distinct nonzero $y_j$, use $Y=y_j(1+t)$ and $X_i=c_{ji}+\log(1+t)+u_i$. For positive rational $\sigma$ require

~~~math
 (1+3\sigma)^{m+1}Kw_0\theta^m/v_0<1,\qquad (1+\sigma)\theta<1.
~~~

Set $C_*=\max_{1\le k\le m}2k!((m+2)/\sigma)^k$ and $L_*=2C_*\theta^{-m}$. Require $w_1>L_*\max(w_0,v_0)$ and $w_{i+1}>L_*w_i$. For all sufficiently large multiples $H$ of a suitable weight denominator, the polynomials of $W$-degree at most $H$ realize all jets of $V$-weight strictly below $H$ at the centres independently. The onset may depend on the centres.

**Local length and exchange.** The commuting fields are $D_0=Y\partial_Y+\sum_i\partial_{X_i}$ and $D_i=\partial_{X_i}$. Suppose an irreducible component of equations of $W$-degree at most $T$ persists under differentiating them through cost $<\delta=\sigma T/(m+2)$. At a general smooth point of codimension $k$, take any normal basis $I$ from the coordinate vectors and any normal basis $J$ from the fields. Slice by the coordinate $I$-plane, which isolates the zero locally because the plane is transverse and the point avoids the other components. Inverse flow coordinates identify a neighbourhood with a patch of the component times the $k$ flow parameters of $J$. The latter are coordinates on the slice. Each forbidden Taylor coefficient is zero at every nearby flow origin on the component, so substituting the moving origin on the slice preserves that vanishing. The quotient length is at least $\delta^k/(k!\prod_J V_i)$ by flooring the open simplex. For the other bound take $k$ generic combinations which still isolate the zero, choosing each to avoid the finitely many remaining positive-dimensional germs. Translation keeps the degrees. After multiplying weights and degree by a common denominator $b$, substitute $s_i=z_i^{bW_i}$ in the slice variables. This multiplies length by $\prod_I bW_i$ by freeness on the monomial remainder basis. Isolated-zero Bézout upstairs gives length at most $(bT)^k$. Hence $\prod_I W_i/\prod_J V_i\le k!((m+2)/\sigma)^k$. The isolated-length proof can also be read via the regular-sequence filtration in the [Phase 87 interpolation review](../../../reviews/phase87/A2-interpolation.md).

If $Y$ varies, the positive coordinate vectors span the normal quotient because $dY$ is nonzero on the tangent space at a general point. When $D_0$ has a nonzero normal image, exchange one positive basis element $i$ with $D_0$. The ratio in the length inequality is $\theta^{k-1}w_i/v_0>C_*$. If $D_0$ is tangent, its flow $(Ye^s,X+s\mathbf 1)$ lies in the component locally. Every defining polynomial vanishes on that flow. Independence of exponential polynomials with distinct integer exponents implies vanishing on $(Y,X+s\mathbf 1)$ with $Y$ fixed. To see independence, continue in $s$ and let real $s$ tend to infinity after dividing by the largest exponential. Its polynomial coefficient must vanish, and induction removes the rest. The fixed-$Y$ arc lies locally on the unique reduced component, so the positive normal images sum to zero. A nonbasis positive vector must then replace a basis vector, or the sum of a basis would be zero. Put the larger differing index in $I$. The ratio $\theta^k w_{\rm larger}/w_{\rm smaller}>C_*$ is impossible. Thus $Y$ is constant. Darling's §3 Lemma 2 uses the same freedom to compare actual normal bases after a single replacement and applies it to the logarithmic frame. The tangent-flow proof here uses that frame and the nonzero $Y$ chart. The later analytic estimate also needs the exact choice of logarithm centres. [Darling, 2612.03143v1, §§3–4](https://hexagonmath.org/pdf/2612.03143v1)

**Curves to jets.** On the complete normalization of an affine curve, let $d_W$ sum the maximum weighted pole order of the coordinate functions at every branch, and let $h_P$ be the minimum weighted vanishing order of the jet coordinates at each branch over a centre. A constant-$Y$ curve meets at most one centre. A nonconstant $X_i$ on it gives $d_W\ge\theta^{-1}\sum h_P$ by comparing the total poles and zeros of $X_i-c_{ji}$. For a variable-$Y$ curve violating $d_W\ge(1+\sigma)\sum h_P$, the strict volume inequality gives a nonzero degree-$T$ auxiliary polynomial of local order at least $(1+3\sigma)T$ at every centre. The fields preserve $W$-degree and spend at most their cost in jet order. Through cost $\sigma T$ the zero orders exceed the pole bound $Td_W$, so all these derivatives vanish on the curve. Select nested components containing the curve backwards from the last of the levels $r\delta$, $0\le r\le m+2$. Their dimensions lie in $[1,m]$. Equal dimensions at adjacent levels give a persistent component, contradicting variable $Y$ by the local argument.

For an integer $Q$ with $Q/W_i,Q/V_i$ integral, take the projective closure of the degree-$Q$ monomial embedding with hyperplane bundle $L$. The constant chart is affine space since the coordinate functions occur. The constant and pure powers show the degree on the normalized curve is $Qd_W$. Use the centre ideal generated locally by $t^{Q/v_0}$ and $u_i^{Q/V_i}$, with the logarithm truncated modulo $t^{Q/v_0}$. Its order is $Qh_P$. On the ordinary blow-up write $A$ for the pullback of $L$ and $I\mathcal O=\mathcal O(-E)$. The curve inequality gives nefness of $A-(1+\sigma)E$ on noncontracted curves, with zero centre contribution at infinity. On contracted curves use relative ampleness of $-E$. The twisted Rees presentation embeds the blow-up in a product with projective space, giving ampleness of $bA-E$ for large $b$. A positive combination of this class and the nef class gives ampleness of $A-E$. For large $n$, the pushforward of $\mathcal O(-nE)$ is the ordinary $I^n$ by the graded-module theorem on Proj. Leray, the projection formula and Serre vanishing give $H^1(I^n\otimes L^n)=0$. A second use of Serre vanishing lifts sections to degree-$n$ homogeneous polynomials of the embedding. Since $I^n$ has jet weight at least $nQ$, sections realize the jets through weight $<nQ$. This uses the projective closure and blow-up with no normality or smoothness assumption on those spaces. [Phase 87 Frequency §3](../../phase87/Visits/Frequency.md#3-interpolation-at-geometrically-separated-weights) · [Stacks, blow-up](https://stacks.math.columbia.edu/tag/01OF) · [Stacks, Proj](https://stacks.math.columbia.edu/tag/01YR) · [Lazarsfeld, Corollary 1.4.10](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=49)

## 2. The two estimates on the same minor

Fix $d,D$ and the entire hypothetical tuple before letting $H$ increase. Write $q_i=DB^{n_i}$, choose the nearest integer $p_i$, and put $\nu=1+1/d$ and $w_i=\lceil n_i\log B\rceil$. Then $|p_i/q_i-x|\le D^{-1}B^{-\nu n_i}$. Set $w_* =\min_i w_i$. Use $y_j=(a/c)^j$ and $c_{ji}=jp_i/q_i$ for $0\le j<K$. With $F>1/\theta$, let $T_i=\lceil Fw_i/v_0\rceil$ and $G_i$ be the log series through degree $T_i-1$. Translation by its omitted tail and translation by the negative tail preserve the weighted cutoff ideal, because $v_0T_i\ge Fw_i>w_i/\theta$. Thus the row rank is full also for the matrix with rational entries

~~~math
 [t^s u^\beta]y_j^h(1+t)^h\prod_i(jp_i/q_i+G_i(t)+u_i)^{\alpha_i},
 \qquad v_0s+w\cdot\beta/\theta<H,\quad w_0h+w\cdot\alpha\le H.
~~~

Select a nonzero full-row minor $\Delta$ at each admissible $H$. If $M$ is the number of rows and $N_A$ counts positive-coordinate indices of weight $\le AH$ (including the zero index), the simplex volumes give

~~~math
 M\sim\frac{K\theta^m H^{m+1}}{(m+1)!v_0\prod_i w_i},\qquad
 N_A\sim\frac{A^m H^m}{m!\prod_i w_i}.
~~~

Coordinatewise floors cover the open simplex by unit cubes, while cubes based at the lattice points are within the simplex enlarged by the sum of the weights. This gives the same leading terms for strict and weak cutoffs, and shift by $O(1)$ or polynomial weights in Riemann sums below gives the corresponding volume integrals.

**Integer rows.** Write $q^b=\prod q_i^{b_i}$ and $e(b)=\sum n_i b_i$. Scale column $(h,\alpha)$ by $q^\alpha c^{(K-1)h}$ and row $(j,s,\beta)$ by $q^{-\beta}$. The row expansion has vectors labelled $(j,b,l)$, with $\beta\le b\le\alpha$ and $0\le l\le h$, and with entries and scalar factors respectively

~~~math
 a^{jh}c^{(K-1-j)h}\binom hl\binom\alpha b\prod_i(jp_i)^{\alpha_i-b_i},
 \qquad q^{b-\beta}\binom b\beta [t^{s-l}]\prod_i G_i^{b_i-\beta_i}.
~~~

The vector is zero when its label is inapplicable to a column. Clear the remaining denominators column by column with $\prod_i L_i^{\alpha_i}$, where $L_i=\mathrm{lcm}(1,\ldots,T_i-1)$. In each coefficient product the power of $L_i$ needed is at most $b_i-\beta_i\le\alpha_i$. Also $\log L_i\le4(T_i-1)<4Fw_i/v_0$ when $T_i>1$, with the empty lcm costing zero. Indeed the lcm through $n$ divided by the lcm through $\lceil n/2\rceil$ divides $\binom n{\lfloor n/2\rfloor}$ by factorial valuations of the new prime powers. Induction gives $\log\mathrm{lcm}(1,\ldots,n)\le4n$. Column clearing therefore costs at most $4FH/v_0$ per column.

Repeated labels give zero by alternation. All surviving terms are integers divisible by $B^{\sum(e(b)-e(\beta))}$, also when $D$ or $c$ has factors in common with $B$. If $a_H$ is a lower bound for the minimum average of $w\cdot b/H$ over the distinct available labels, $e(b)\log B\ge w\cdot b-H/w_*$ for each. Take the common integer power before summing (using zero exponent if the resulting lower bound is negative). Undoing the scaling cancels the row exponents, returns a nonnegative $D$ contribution and costs at most $1+\log D/w_*$ in normalized column powers $q^\alpha$. Consequently with $z_H=\log|\Delta|/(MH)$ and $\bar h=\sum_{\rm columns}h/(MH)$,

~~~math
 z_H\ge -1+a_H-(1+\log D)/w_* -4F/v_0-K\log c\,\bar h .
~~~

**Analytic rows.** Put $z_j=jx+\log(1+t)$, $\epsilon_{ji}=j(p_i/q_i-x)$ and $\tau_i=G_i-\log(1+t)$. Then $jp_i/q_i+G_i=z_j+\epsilon_{ji}+\tau_i$ and $e^{z_j}=y_j(1+t)$. For $b\le\alpha$ expand $f_b(z)=\binom\alpha b e^{hz}z^{|\alpha|-|b|}$, and set $f_b=0$ otherwise. The scalar of $[t^{s-k}]f_b(z_j)$ in a row is

~~~math
 \binom b\beta\binom{b-\beta}{\gamma}
 \prod_i\epsilon_{ji}^{b_i-\beta_i-\gamma_i}
 [t^k]\prod_i\tau_i^{\gamma_i},\qquad 0\le\gamma\le b-\beta,\quad 0\le k\le s .
~~~

Every contributing tail has $w\cdot\gamma\le v_0s/F$. On $|t|=1/2$ its magnitude is at most $\log 2$ for each $\tau_i$. With $C_x=4(1+|x|)$, expand $f_b$ in $(z/(C_xK))^l$ using Cauchy's bound $e^{C_xKh}(2C_xK)^{H/w_*}$ on its coefficients. Substituting $z_j$ costs at most $2^{-l}$ since $|z_j|<C_xK/2$. The two coefficient extractions together cost at most $2^{2s}$, and $|\epsilon_{ji}|\le K e^{\nu-\nu w_i}$ bounds the initial error. Thus the determinant series has distinct pairs $(b,l)$ across all rows, including different centres, with negative costs $\nu w\cdot(b-\beta)+(\log 2)l$. Keep half the geometric decay for absolute summation. Polynomially many choices per row of $(b,\gamma,k)$, the determinant permutation count, and the geometric series cost $o_H(1)$ after normalization. This justifies the determinant expansion and yields, for any lower bound $b_H$ on the minimum average of $(\nu w\cdot b+\lambda l)/H$ over the distinct available pairs, with $\lambda=(\log 2)/2$,

~~~math
 z_H\le -b_H+\nu\bar\beta+(\nu v_0/F+2\log 2)\bar s
       +C_xK\bar h +(\log(8C_xK^2)+\nu)/w_*+o_H(1).
~~~

Here $\bar\beta=\sum_{\rm rows}w\cdot\beta/(MH)$ and $\bar s=\sum_{\rm rows}s/(MH)$. The proof uses the signs of both errors in the exact translation before taking absolute values. Reversing either sign is a different identity. See [Frequency §4](../../phase87/Visits/Frequency.md#4-a-quantitative-exception-theorem-for-ln-2), [rational-log extension](../../phase87/Visits/RationalLogs.md#changing-the-centres), [determinant challenge](../../../reviews/phase87/A2-determinant.md) and [full referee record](../../../reviews/phase87/A2-full.md). The common-base and moving-centre methods have the precedents cited there. No theorem on exceptional denominators or digit counts from those preprints enters the proof here.

## 3. Explicit parameters that work

Put $t_0=1/(100d)$, $A=1-t_0$, $P=A+t_0^2$, $C=(A+2t_0^2)^{-1}$, $\theta=C^{-2}+t_0^2$, $\eta=t_0^2$ and $F=t_0^{-3}$. Take

~~~math
 m=100t_0^{-2}\lceil\log_2(1/t_0)\rceil,\qquad
 K=\lfloor C^m\rfloor,\qquad w_0=P^{-m},\qquad v_0=2K\theta^m w_0,
 \qquad \sigma=1/(20(m+1)).
~~~

Let $S=4(1+a+c)+c$. Take $R_d=10 L_*$ and $U_d=10 L_*(1+w_0+v_0+K)(1+S)t_0^{-10}$. These choices only require $d\ge1$ and $S t_0^{48}\le1$. The strict volume product is at most $e^{3/20}/2<1$, and $\sigma\le t_0^2/2000$ and $\theta\le1-2t_0+6t_0^2$ give the fibre margin. Rounding $w_i$ changes the ratio across consecutive shifts by at most the factor $1+1/\log B<3$, so $R_d$ gives strict spacing. The cutoff gives $w_*\ge(\log 2)U_d(1+\log D)$, implying the first weight condition and bounding the sum of all $w_*^{-1}$ errors in §2 by $t_0^{10}$. This works for each $D$ even if it varies with the target. The single-factor expansion of $P,C,\theta$ shows $\log K,\log w_0,|\log v_0|=O(1+mt_0)$. The bound $m!\le m^m$ in $C_*$ gives $\log R_d,\log U_d=O_{a,c}(m\log m)$.

All of $CP,P/(C\theta),CA,A/P$ are at most $1-t_0^2/2$ by cross multiplication. Their $m$th powers are at most $t_0^{50}$ using $1-u\le e^{-u}$ and $\log_2(1/t_0)\ge\log(1/t_0)$. Since $C^m/2\le K\le C^m$, this bounds $K/w_0,1/v_0,KA^m,(A/P)^m$ by $t_0^{50}$. The first ratio below tends to at most $202t_0^{47}<\eta$ and the second tends to at least $t_0^{-43}/202>100$, using $m\le100t_0^{-3}$:

~~~math
 \frac{K(1+\lfloor H/w_0\rfloor)N_A}{M}\longrightarrow 2(m+1)KA^m,
 \qquad \frac{\eta^2 M}{HN_A}\longrightarrow\frac{\eta^2(P/A)^m}{2(m+1)}.
~~~

The first ratio gives $a_H\ge A(1-\eta)$. For the analytic sum, if at most $\eta M$ rows are light ($w\cdot b\le AH$), the net score after subtracting $\nu\bar\beta$ is at least $\nu(A(1-\eta)-\theta)$. Otherwise the light rows use at most $N_A$ indices $b$ with multiplicities $r_b$. Their distinct $l$ values sum to at least $\sum_b r_b(r_b-1)/2\ge(\eta^2 M^2/N_A-M)/2$. Here $w\cdot(b-\beta)\ge0$ in every row. Thus the score after subtracting $\nu\bar\beta$ is at least $2$ for large $H$, using only the reserved $\lambda l$ cost and the second ratio. The remaining geometric series stays available in both branches.

With $X=A(1-\eta)$, direct multiplication gives $\nu(X-\theta)-(1-X)\ge85t_0^2$ (use $X-\theta\ge t_0-7t_0^2$ and $1-X\le t_0+t_0^2$). The other branch has margin $2-(1-X)>1$. Using $\bar h\le1/w_0$ and $\bar s\le1/v_0$, the full sum of errors, apart from $o_H(1)$, is bounded by

~~~math
 S t_0^{50} + (4t_0^{-3}+2)t_0^{50} + 2t_0^3 + t_0^{10} < 2t_0^2 .
~~~

This contradicts the two estimates as $H$ tends to infinity along the admissible multiples. No bound on that onset or uniform choice of the minor is needed. For fixed $B=2$ the inputs to the Phase 87 packing are recovered. This derivation makes no change to the packing or the transfer from visits to discrepancy. In that packing, balancing $d^4(\log d)^3$ against a fixed small multiple of $L=\log N$ gives $d\asymp L^{1/4}/(\log L)^{3/4}$, hence the unchanged order $dL$ for fixed-depth visits. The determinant cutoff itself has $\log U_d=O(\sqrt{L\log L})$ at that choice. A cutoff-crossing wait must still be charged as in the packing proof. [Phase 87 Frequency §5](../../phase87/Visits/Frequency.md#5-packing-disjoint-waits-and-deriving-1)

## 4. Optimizing the weighted average

The integer labels actually obey $w_0l+w\cdot b\le H$. Set $\rho=Kw_0\theta^m/v_0<1$. The normalized count of integer labels with $w\cdot b\le uH$, divided by $M$, tends to $(K/\rho)u^m(m+1-mu)$ for $0\le u\le1$. This integrates $1-w\cdot b/H$ over the positive-coordinate simplex. Take the mean $a_*$ of the lowest $M$ scores by integrating to the unique cutoff where this count ratio is 1. This is the optimal lower bound from distinct labels and the simplex alone. In particular

~~~math
 a_*\le\min\{x_0,,m/(m+2)\},\qquad x_0=(\rho/K)^{1/m}.
~~~

The second upper bound is the mean of the entire cone. On the analytic side the full simplex for distinct $(b,l)$ has normalized count ratio $(w_0/(\lambda\nu^m\rho))z^{m+1}$ at score $z$. The mean of the first $M$ scores tends to $b_*=\nu y_0(m+1)/(m+2)$, where $y_0=(\lambda\rho/(\nu w_0))^{1/(m+1)}$. All means follow by Riemann sums with strict or weak cutoffs. This analytic relaxation drops $b\ge\beta$ and $w\cdot b\le H$. Thus its optimality is only for the relaxed score test. It already accommodates all choices of a common small-row threshold and fraction in that test. Precisely, every lower bound based only on distinct pairs in this simplex is bounded by the minimum average given by these first $M$ pairs.

The same volume moments give $\bar\beta\to\theta m/(m+2)$ and $\bar s\to1/((m+2)v_0)$. The sum of $h$ over all eligible columns divided by $MH$ bounds $\bar h$ above by $1/(\rho(m+2)w_0)+o_H(1)$. In this version, use these moments in §2, and decide success by positivity of the resulting limiting determinant margin. We relax it further by dropping all other positive errors and using $a_*\le\min(x_0,m/(m+2))$, $b_*\le\nu y_0$. In particular the test requires

~~~math
 a_*+\nu y_0-1-\nu\theta m/(m+2)
 > 4F/v_0+4K/((m+2)w_0).
 \tag{*}
~~~

The two costs retained here are the denominator allowance from columnwise log-series clearing and the Cauchy allowance after averaging column degrees. The obstruction concerns the prescribed allowances in this test. An actual minor can have smaller expenses, and using row-dependent admissibility in the analytic optimization is a different bound.

**A quantitative obstruction for this test.** Suppose $d,m\to\infty$, $1<\nu=1+1/d\le2$ and $F\ge1$. It suffices to rule out (*) with $w_0\ge K$. In fact if $r=K/w_0>1$, increase $w_0,v_0$ by $r$, keeping $\rho$ unchanged. The loss on the left is at most $2(r-1)/(m+1)$ from $(r^{1/(m+1)}-1)\le(r-1)/(m+1)$, since $y_0$ at $w_0=K$ is at most one. The gain in the second cost alone is $4(r-1)/(m+2)$. This argument can be made in the enlarged test that imposes only (*), $\rho\in(0,1)$ and the definitions.

Now $y_0\le1$, so (*) implies $v_0>2$. Put $Y_0=y_0^{1+1/m}$ and $s_0=(\lambda\rho/(\nu v_0))^{1/m}<1$. Then $x_0Y_0=\theta s_0$, $Y_0\le x_0\le1$, and $y_0-Y_0\le1/(em)$ since $-u\log u\le1/e$ for $0<u\le1$. In particular $x_0\in[\sqrt{\theta s_0},1]$. If $\theta\le1/16$ and $x_0\le9/10$, convexity of $u+\nu\theta s_0/u$ bounds the score by the larger of the two endpoint values at $\sqrt{\theta s_0}$ and $9/10$. These fall below $1+\nu\theta$ by a fixed positive amount. The omitted correction from $y_0-Y_0$ and the row mean is at most $5/m$. If $\theta\le1/16$ and $x_0>9/10$, put $T=m/(m+2)$. For large $m$, $T>9/10$. The bound $\min(x_0,T)+\nu\theta/x_0$ is maximized at $T$ on this range, by differentiation on either side. Its excess over $1+\nu\theta$, including the row-mean correction, is at most $-(1-T)(1-\nu\theta/T-\nu\theta)$. This is negative even after adding $2/(em)$ for $y_0-Y_0$. Thus successful parameters eventually have $\theta>1/16$.

On $[\sqrt{\theta s_0},1]$ the same convexity bounds the score by the larger of $1+\nu\theta s_0$ and $(1+\nu)\sqrt{\theta s_0}$. Relative to $1+\nu\theta$, their excesses are bounded by

~~~math
 -\nu\theta(1-s_0),\qquad
 \frac{(\nu-1)^2}{4\nu}-(1+\nu)\sqrt\theta(1-\sqrt{s_0}).
~~~

The second bound completes the square in $\sqrt\theta$. This first gives $4F/v_0<1/(4d^2)+5/m$ from (*), hence $v_0\gg\min(m,d^2)$. Both endpoints then lose at least $\tfrac1{32}\min(1,(\log v_0)/m)$, by $1-e^{-u}\ge\min(1,u)/2$ and $\theta>1/16$. Positivity in (*) forces this loss below $1/(4d^2)+5/m$. Along a successful sequence with $m,d\to\infty$, the minimum must eventually use its second argument, and $\log v_0\ge\log(\min(m,d^2))-O(1)$. After multiplication by $m$, the inequality first forces $m>d^2$ eventually and then gives $m\gg d^2\log d$. Thus the obstruction persists even after replacing the old two-branch penalty by the exact first moments, averaging the column growth and dropping the other errors. It does not depend on a fixed choice of slack, truncation or split within (*).

## 5. Controls and replay

The finite replay checks rational inequalities and independent elementary counting identities. It includes boundary failures for the margin, column clearing and signs of the translating errors. It does not certify the projective step or the asymptotic obstruction. The [Kempner control](../../phase87/Visits/Frequency.md#1-sharpness-control-for-an-ordinary-measure) has an ordinary irrationality measure and only logarithmically many fixed-level visits. The [shifted-history control](../../phase87/Visits/Frequency.md#7-signed-transfer-past-the-common-prefix) preserves initialized updates over a prescribed finite range while perturbing the errors. Neither provides the exact moving-centre identity used in §2. The smallest next test for the dimension route is an estimate on total series denominators using the same admissible $(b,\beta,s)$ labels as the analytic expansion. Beating the $4F/v_0$ allowance at the same truncation would remove a premise of the obstruction. The current proof gives no positive-density or normality assertion.

In an isolated Hail directory containing the two exact files, run:

~~~sh
python3 -I -B dimension.py > ordinary.txt
python3 -I -B -O dimension.py > optimized.txt
cmp dimension_expected.txt ordinary.txt
cmp dimension_expected.txt optimized.txt
sha256sum dimension.py dimension_expected.txt ordinary.txt optimized.txt
~~~

On Hail with Python 3.14.4, both executions exited zero and both outputs matched `dimension_expected.txt` byte for byte. The source SHA-256 is `91f436193ef3761ddea16e1d1ba9ae089348ef76eb13699e960628311c155a01`. The fixture and both outputs share SHA-256 `aa2185aa5650bfe47e13facce46826129e9318bee3eb4ff3eba53371e8c9ce72`.
