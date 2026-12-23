# Codimension-dependent spacing in logarithmic interpolation

This calculation isolates the earlier one-exchange budget. The [full comparison](Spread.md) supersedes that spacing for the final results. The [cost review](../../../reviews/phase88/B-cost.md) distinguishes the two tests.

**Paper proof.** At base commit `e0efcd96f4e8be9f894417cde778efa8a09c8466`, the Phase 87 proof gives a sufficient spacing with $\log R=3m\log m+O(m)$ for a tuple of $m$ exponents. Allocating the derivative budget by codimension gives $\log R=3m\log m-m\log\log m+O(m)$ with the original determinant parameters. Changing the zeroth jet weight as well gives

~~~math
 \log R=\log U+O(m+\log(1/t))
       =3m\log m-2m\log\log m+O(m),
 \qquad m=\lceil 100t^{-2}\log(1/t)\rceil,\quad t=1/(100d).
~~~

Here $U$ is the cutoff coefficient in the exception theorem below. The two savings are subleading. With this choice of $m$ the cover budget is still of order $d^4(\log d)^3$, so the exponents in the established visit, shrinking-target, gap-tail and discrepancy bounds stay the same. The optimality claim below concerns the transverse length comparison and cumulative derivative thresholds. Cross-model review is not independent human peer review.

## Transverse length and the exchanged directions

Write $W=(w_0,w_1,\ldots,w_m)$ and $V=(v_0,w_1/\theta,\ldots,w_m/\theta)$ for the positive rational polynomial and jet weights, where $0<\theta<1$. Work over $\mathbb C$ on $Y\ne0$. The frame consists of $D_0=Y\partial_Y+\sum_{i>0}\partial_{X_i}$ and $D_i=\partial_{X_i}$ for $i>0$. Let $Z$ be a reduced irreducible component of the common zero set of equations of $W$-degree at most $T$. Suppose each frame derivative of each equation of cost $<sT$ vanishes on $Z$. At a general smooth point let $A$ and $B$ be coordinate and frame bases of the normal quotient of dimension $k$. Then

~~~math
 \frac{\prod_{i\in A}w_i}{\prod_{i\in B}v_i}\le k!\,s^{-k}. \tag{1}
~~~

Choose the point off other components and slice by the affine coordinate $A$-plane through it. Transversality makes the zero isolated on the slice. Flowing from a smooth patch in $Z$ in the $B$ directions gives an analytic chart by the inverse function theorem. The $B$-times restrict to parameters on the slice. By commutation, the coefficients below cost $sT$ vanish as functions of the starting point on $Z$. Substituting the starting point in terms of the slice parameters preserves the monomial cutoff ideal. The local length is at least the number of lattice monomials below that cutoff, at least $(sT)^k/(k!\prod_B v_i)$ by placing unit cubes at the coordinatewise floors of points in the open simplex.

Choose $k$ linear combinations of the restricted equations, successively avoiding each positive-dimensional local component. The original isolated-zero condition ensures that every forbidden choice is in a proper linear subspace. The new ideal still isolates the point and can only increase the length. Translate on the slice, clear weight denominators by a positive integer $a$, and substitute $z_i^{aw_i}$ for the translated coordinate $i$. The complete local extension is free of rank $\prod_A aw_i$ with the monomial remainder basis. The usual isolated intersection bound gives length at most $(aT)^k$ upstairs, yielding $T^k/\prod_Aw_i$ downstairs. [Verschelde, slide 5](https://homepages.math.uic.edu/~jan/Talks/uwo.pdf#page=5).

If $Y$ varies on $Z$, $dY$ is generically nonzero there and the positive coordinate images span the normal quotient. If $D_0$ has nonzero image, exchange a positive basis member $i$ having nonzero coefficient for $D_0$. The ratio on the left of (1) is $\theta^{k-1}w_i/v_0$. If $D_0$ is tangent on a smooth open set, the local flow $(Ye^s,X+s\mathbf 1)$ stays in $Z$. For every equation $\sum_h Y^h f_h(X)$ the substituted exponential polynomial vanishes identically by analytic continuation. Letting real $s$ tend to $+\infty$ after division by the largest exponential shows that its leading polynomial must be zero, and induction gives $f_h(X+s\mathbf 1)=0$ for every $h$. Thus the arc with $Y$ fixed belongs locally to the same reduced component. Its tangent makes the positive normal images sum to zero. A positive vector outside any positive basis must have a nonzero coefficient at a basis position, and when $k=m$ the sum relation alone is impossible. Exchange those two positive indices. Use the basis with the larger differing index as $A$ and the other as $B$. The ratio is $\theta^k w_{\rm larger}/w_{\rm smaller}$. Both obstructions therefore follow if the relevant successive gap and $w_1/v_0$ exceed $k!(\theta s)^{-k}$.

## Persistence and the optimal scalar thresholds

Suppose

~~~math
 (1+3\sigma)^{m+1}K(w_0/v_0)\theta^m<1,\qquad
 (1+\sigma)\theta<1. \tag{2}
~~~

For $1\le k\le m$ select positive thresholds $s_k$ with $\sum_k s_k\le\sigma$. It suffices to use any $L>1$ such that

~~~math
 w_1>L\max(w_0,v_0),\qquad w_{i+1}>Lw_i,\qquad
 L>\max_{1\le k\le m} k!(\theta s_k)^{-k}. \tag{3}
~~~

To see the allocation, take the derivative zero sets at budgets $T\sum_{i=1}^j s_i$ for $j=0,\ldots,m$. Assume an irreducible curve with varying $Y$ lies in the last set, and choose nested irreducible components containing the curve, working backwards from that set. Their codimensions $c_0,\ldots,c_m$ are nondecreasing, with $1\le c_j\le m$ since the initial polynomial is nonzero. Take the first $k\ge1$ with $c_k\le k$. Then $c_{k-1}\ge k$ and monotonicity implies $c_{k-1}=c_k=k$. These components coincide. Commutation puts every derivative of an earlier equation of additional cost $<Ts_k$ among the equations of the next level. The preceding transverse comparison now contradicts (3). This uses no bound on the number of components at any level.

Within (3) the infimal possible $L$ is the unique positive solution $L_0$ of

~~~math
 \sum_{k=1}^m \theta^{-1}(k!)^{1/k} L_0^{-1/k}=\sigma.
~~~

Indeed bounding each term of the maximum by $L$ gives exactly the summand as a lower bound on $s_k$. The sum is continuous and strictly decreasing from infinity to zero. Strict slack in (3) permits rational thresholds if needed.

In the two regimes used here, $\theta\in[1/2,1)$ and $\log(1/\sigma)=\Theta(\log m)$. The $k=m$ term and the uniform choice $\sigma/m$ give $b=\log L_0/m=\Theta(\log m)$. Divide the sum by $\theta^{-1}(m!)^{1/m}e^{-b}$. Each term is at most $\exp[-b(m-k)/m]$ because $(k!)^{1/k}$ is increasing. Their sum is $O(m/b)$. For $k\ge m-\lfloor m/b\rfloor$ the exponential ratio is at least $e^{-2}$ for large $m$, and $(k!)^{1/k}/(m!)^{1/m}\ge 1/(2e)$ by the integral estimate for $\log k!$. Those terms give the reverse bound $\gg m/b$. Consequently

~~~math
 \log L_0=m\big(2\log m+\log(1/\sigma)-\log\log m+O(1)\big). \tag{4}
~~~

An explicit rational choice attaining this order uses $h=\lceil\log_2 m\rceil$ for $m\ge2$, $r=1-h/(2m)$ and $s_k=\sigma(1-r)r^{m-k}$. The sum is $\sigma(1-r^m)$. Put $Q=(m!)^{1/m}/(\theta s_m)$. For sufficiently large $m$, $\log Q\ge m\log(1/r)$ since $r^m\ge e^{-h}$ and $(m!)^{1/m}\ge m/e$. For all $k\le m$, $k\log Q+k(m-k)\log(1/r)\le m\log Q$. Monotonicity of $(k!)^{1/k}$ therefore shows that the maximum in (3) is $Q^m$. Take $L=2m!(\theta s_m)^{-m}$. This is also a direct construction apart from the minimization.

## From curves to the full row minor

At the $K$ centres $(y_j,c_{j1},\ldots,c_{jm})$, require the $y_j$ to be distinct and nonzero. Use parameters $Y=y_j(1+z)$ and $X_i=c_{ji}+\log(1+z)+u_i$. On a complete normalized curve let $d_W$ be the sum of the pointwise maximum of zero and the pole orders of the ambient coordinates divided by their weights. At a branch $P$ through a centre let $h_P$ be the minimum of the vanishing orders of the parameters divided by their $V$-weights. We need $d_W\ge(1+\sigma)\sum_P h_P$. For constant $Y$ only one centre is possible. Any nonconstant $X_i$ proves the inequality by comparing all zeros of $X_i-c_{ji}$ with its poles and using $v_i/w_i=1/\theta$. A curve missing the centres has zero contact.

For a violating curve with varying $Y$, fix a large $T$. The simplex counts of monomials and imposed coefficients have limiting ratio given by the first left side in (2). Hence a nonzero auxiliary polynomial of $W$-degree at most $T$ vanishes to $V$-order at least $(1+3\sigma)T$ at all centres. The fields preserve global weighted degree and in these parameters are $(1+z)\partial_z$ and $\partial_{u_i}$. Each derivative of cost at most $\sigma T$ retains order at least $(1+2\sigma)T$, hence has branch zeros totalling at least $(1+2\sigma)T\sum_P h_P$ unless it vanishes identically on the curve. This exceeds its pole budget $Td_W$. The curve lies in the last derivative zero set, contradicting persistence.

Choose a common positive integer $J$ with $J/w_i$ and $J/v_i$ all integral. Embed by the monomials of $W$-degree at most $J$ and let $X$ be the projective closure and $M$ its hyperplane bundle. The constant monomial chart is the original affine space. The pole maximum of the embedding sections is attained by a pure power or by $1$, so $M$ has degree $Jd_W$ on each curve closure. Blow up the ideal supported at the centres given in the local chart by $z^{J/v_0}$ and $u_i^{J/v_i}$, with the logarithm truncated modulo $z^{J/v_0}$. The completed ideal is unchanged by this truncation. Its order on a branch is $Jh_P$. If $E$ is the resulting exceptional divisor and $A'$ the pullback of $M$, the curve inequality gives nefness of $A'-(1+\sigma)E$. Contracted curves have positive degree under $-E$ by relative ampleness, and curves at infinity miss the ideal. The class $bA'-E$ is ample for integral $b$ large by the relative projective embedding and a sufficiently positive twist from the base. Express $A'-E$ as the positive combination with coefficients $(b-1)/(b(1+\sigma)-1)$ and $\sigma/(b(1+\sigma)-1)$ of these two classes. It is ample. [Stacks, blow-ups](https://stacks.math.columbia.edu/tag/01OF) · [Lazarsfeld, Corollary 1.4.10](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=49).

For $n$ large the pushforward of $\mathcal O(-nE)$ is the ordinary $n$-th power of the ideal by the Rees-algebra Proj theorem. Projection formula, the low-degree Leray injection and Serre vanishing for $n(A'-E)$ give surjection onto the quotient by that power. A second application of Serre vanishing lifts the projective sections to homogeneous polynomials. On the affine chart they have $W$-degree at most $H=nJ$. The ideal power is contained in the local weight-$\ge H$ ideal. Thus all coefficients of weight $<H$ are independently prescribed at all the centres for sufficiently large $H$ through these multiples. The onset may depend on the centres. [Stacks, coherent sheaves on Proj](https://stacks.math.columbia.edu/tag/01YR) · [Stacks, Serre vanishing](https://stacks.math.columbia.edu/tag/01XO).

## Explicit exception theorem and determinant budget

Fix distinct positive integers $a,c$ and $x=\log(a/c)$. For sufficiently large $d$ depending only on $x$ in reduced form, for every integer radix $B\ge2$ and every integer $D\ge1$, there are no $m$ exponents from $\{n\ge1:\|DB^nx\|\le B^{-n/d}\}$ with

~~~math
 n_1\ge U(1+\log D),\qquad n_{i+1}\ge R n_i.
~~~

Use $t,m$ as above, $A=1-t$, $B_*=A+t^2$, $C=(A+2t^2)^{-1}$, $\theta=C^{-2}+t^2$, $\eta=t^2$, $F=t^{-3}$, $K=\lfloor C^m\rfloor$ and $w_0=B_*^{-m}$. The improved choice is

~~~math
 f=(B_*/A)^{\lfloor m/2\rfloor},\qquad
 v_0=2K\theta^m w_0 f,\qquad \sigma=t^2/40.
~~~

Since $\log(B_*/A)\ge t^2$ and $\lfloor m/2\rfloor\ge(m+1)/3$ for $m\ge5$, the first expression in (2) is at most $\tfrac12\exp[(m+1)t^2(3/40-1/3)]$. The second follows from $\theta=1-2t+O(t^2)$. Take $R=10L$ and $U=10L(1+w_0+v_0+K)t^{-10}$ with the rational choice of $L$ above. With $w_i=\lceil n_i\log B\rceil$ these choices imply (3) and $(1+\log D+\log K)/w_*=O(t^{10})$ for $w_*=\min_{i>0}w_i$. Indeed $n_i\log B\le w_i\le n_i(\log B+1)$ and $\log B\ge\log2$. Also $\log(1+w_0+v_0+K)=O(m)$, and $\log(1/\sigma)=\log m-\log\log m+O(1)$. This gives the stated new spacing. With $f=1$ and $\sigma=1/(20(m+1))$, the threshold allocation alone gives the single $m\log\log m$ saving.

For the determinant put $q_i=DB^{n_i}$ and choose $p_i$ with $|x-p_i/q_i|\le D^{-1}B^{-(1+1/d)n_i}$. Use the centres $y_j=(a/c)^j$, $c_{ji}=jp_i/q_i$ for $0\le j<K$. The rank statement applies. Truncate each logarithm below $T_i=\lceil Fw_i/v_0\rceil$ and call the resulting polynomial $G_i$. The substitution on $u_i$ with difference of order $T_i$ is filtered in both directions since $v_0T_i>w_i/\theta$. Hence it preserves rank. If $M_H$ is the full row count and $N_A$ counts $\alpha\ge0$ with $w\cdot\alpha\le AH$, the two counting tests of [Frequency §4](../../phase87/Visits/Frequency.md#4-a-quantitative-exception-theorem-for-ln-2) now have limits

~~~math
 \frac{K(1+\lfloor H/w_0\rfloor)N_A}{M_H}\longrightarrow 2(m+1)K A^m f,\qquad
 \frac{\eta^2 M_H}{H N_A}\longrightarrow
 \frac{\eta^2(B_*/A)^{m-\lfloor m/2\rfloor}}{2(m+1)} .
~~~

The first is at most $2(m+1)(CB_*)^m=o(\eta)$ by $CB_*\le1-t^2/2$. The second tends to infinity as $d\to\infty$, since the numerator is at least $t^4 e^{mt^2/2}$. Floors and strict inequalities are handled by taking $H$ large at the fixed tuple. Further, $K/w_0$ and $1/v_0$ are $O(t^{50})$. For the latter use $K\ge C^m/2$, $f\ge1$ and $B_*/(C\theta)\le1-t^2/2$. The identities $CB_*=B_*/(A+2t^2)$ and $C\theta=A+2t^2+t^2/(A+2t^2)$ give both ratio inequalities for small $t$.

The lower determinant estimate is (11) of Frequency with the additional cost $K\log c/w_0$ from clearing $(a/c)^{jh}$ at centre $j$. More explicitly, multiply each column $(h,\alpha)$ by $q^\alpha$ and row $(j,s,\beta)$ by $D_H c^{j\lfloor H/w_0\rfloor}/q^\beta$, where $D_H=\prod_i\operatorname{lcm}(1,\ldots,T_i-1)^{\lfloor H/w_i\rfloor}$. Its log is at most $4HFm/v_0$, by the elementary binomial bound for the lcm. The binomial expansion gives integer vectors with labels $(j,\gamma,l)$, with $0\le l\le H/w_0$ and $\beta\le\gamma\le\alpha$. The first counting test applies because repeated labels annihilate a term. Therefore at least $(1-\eta)M_H$ labels have $w\cdot\gamma>AH$. The row scalars contain $B^{\sum_i n_i(\gamma_i-\beta_i)}$. Factoring the common power of $B$ uses integer divisibility for composite $B$ as well. Undoing row and column factors cancels the negative row exponents and gives the lower bound

~~~math
 \frac{\log|\Delta|}{HM_H}\ge
 -1+A(1-\eta)-(1+\log D)/w_*-4Fm/v_0-K\log c/w_0 .
~~~

For the upper bound take $z_j=jx+\log(1+z)$ in the local series variable $z$. The exact identity is $e^{z_j}=y_j(1+z)$, and the signed small terms in $jp_i/q_i+G_i$ are $j(p_i/q_i-x)$ and $G_i-\log(1+z)$. On $|z|=1/2$ the tail has modulus at most $\log 2$ and order $T_i$. If a term has tail exponents $\delta_i$, its nonvanishing requires $w\cdot\delta\le H/F$. The remaining powers of $j(p_i/q_i-x)$ cost at most $\exp[-(1+1/d)w\cdot(\gamma-\beta)+H E_1]$ including the returned tail weight, with $E_1=(1+1/d)/F+(\log 2)/v_0+O((1+\log K)/w_*)$. Expand the analytic vectors in powers of $z_j/[4(1+|x|)K]$. Cauchy bounds give a geometric factor $2^{-l}$ for the $l$-th term, since $|z_j|$ is below half the expansion radius. The fixed analytic cost is $O_x(K/w_0+1/v_0+(1+\log K)/w_*)$ in addition to $E_1$.

In every surviving determinant term the vector indices $(\gamma,l)$ are distinct, regardless of the row centre or coefficient extraction. If at most $\eta M_H$ indices $\gamma$ have weight at most $AH$, the signed approximation cost contributes at most $-(1+1/d)(A(1-\eta)-\theta)$ to the normalized log. Otherwise the sum of corresponding $l$ is at least $(\eta^2 M_H^2/N_A-M_H)/2$ by convexity and distinctness. The second counting test makes half the geometric decay contribute at most $-2$ in the normalized log. The other half gives absolute convergence and a constant factor per row. All finite choices per row and the factorial from determinant expansion cost $o(HM_H)$ in the log at fixed tuple. This recovers the maximum of those two bounds with $o(t^2)+o_H(1)$ errors. The lower bound exceeds both for large $d$ and then large $H$. For the approximation branch the exact difference of the leading terms is $92t^2-694t^3+496t^4-400t^5$. The cost terms above are independent of $D$ and $B$ after the cutoff, and the centre-dependent terms only involve fixed $x$ and $c$. No bound on the last exceptional exponent follows from this proof.

## Limits of the transverse estimate

Using divided powers rescales Taylor coefficients by invertible constants over $\mathbb C$ and leaves the cutoff ideal and its length unchanged. To test a mixed-degree upper bound on the *actual* exchanged pair, take $m\ge3$, $Z$ the positive diagonal with $Y$ free, and $A=\{2,\ldots,m\}$, $B=\{1,3,\ldots,m\}$. Define $z_1=X_2-X_1$ and $z_l=X_l-X_2$ for $l\ge3$. In the $B$-time coordinates these are the independent normal parameters up to sign. The frame direction $D_0$ kills each of them. For increasing $w_i$ their polynomial weights are $w_2,w_3,\ldots,w_m$. On the coordinate $A$-slice the forms are an invertible triangular linear system.

Choose integral weights and $T$ a multiple of all of them. Taking powers $z_1^{T/w_2}$ and $z_l^{T/w_l}$ attains the upper length $T^{m-1}/\prod_A w_i$ exactly. These equations have the required derivative vanishing whenever $s\le\min(v_1/w_2,\theta^{-1})$. In the coordinates $z$ each equation uses a single variable, so keeping separate degrees alone allows equality. Conversely, take the ideal generated by the minimal monomials of $B$-weight at least $sT$ in these same forms. Its local length is the exact weighted simplex count, asymptotic to the lower bound in (1) for fixed rational weights and $s$ as $T\to\infty$. The generators have $W$-degree at most $\max(w_2/v_1,\theta)(sT+\max_B v_i)$, so they fit the hypotheses for large $T$ when $s\max(w_2/v_1,\theta)<1$. This uses actual exchanged bases and the full derivative frame. For $k=m$ there is the related example $Z=\{X_i=0\text{ for all }i\}$, $A=\{1,\ldots,m\}$, $B=\{0,2,\ldots,m\}$ with normal forms $X_1,X_l-X_1$ for $l\ge2$, of weights $w_1,w_l$. They are independent $B$-time coordinates and give the same two constructions under $s\max(w_1/v_0,\theta)<1$. Thus neither side of the length estimate individually admits a uniform improvement merely from basis overlap. These examples do not attain both bounds simultaneously in the exclusion range.

Even allowing exact lattice counts, their leading asymptotics yield the same scalar threshold constraint (4). For the determinant parameters above, allowing $v_0$ to vary while retaining the second counting test bounds its ratio to $2K\theta^m w_0$ by $O((B_*/A)^m)$, so (2) implies $\sigma=O(t^2)$ in this regime. Equations (3)–(4) therefore block a smaller leading term within this scalar-threshold and length-comparison argument. The next test for a stronger result is a *joint* transverse estimate on the two filtrations for a one-direction exchange, using the equations on the reduced component, since the separate length bounds can each be sharp.

## Prior proof and application scope

- Darling's π preprint, §3 Lemma 2, proves an oriented basis-exchange exclusion when the positive vectors agree. It applies the bound to an exchanged basis, with a further completion when index zero occurs. The positive-frame replacement and use of actual bases in this note belong to that prior method. §4 plugs the ratio condition into OpenAI's interpolation and a partly smooth determinant. Its constants retain a uniform derivative increment and give $\log R=O(m\log m)$. Here constancy on a varying-$Y$ component uses the tangent-flow argument above. On a constant-$Y$ fibre, the distinct $y_j$ reduce the contact test to one centre. [Darling, 2612.03143v1, §§2–4](https://hexagonmath.org/pdf/2612.03143v1#page=3).
- OpenAI's Theorem 2.1 treats centres on $Y=1$, with a second volume condition for that fibre. Krisman's Theorem 1 concerns eventual written-denominator exclusion for logarithms of rationals in a fixed base. The log-centre determinant here uses the exact multiplicative identity and common powers of the observed radix. Its conclusion controls the number of separated exceptional scales uniformly after a cutoff proportional to $1+\log D$. Neither preprint's irrationality theorem is a premise. [OpenAI, Theorem 2.1 and §3](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/main.tex) · [Krisman, 2612.00426v1](https://hexagonmath.org/pdf/2612.00426v1).
- Darling's lemniscate preprint uses the same basis exchange in Lemma 12, raises the zeroth derivative cost to control a differentiated elliptic frame, and deals separately with an ordinary fibre. Its bounds give the same digit-change order in base two for a different period. The logarithm calculation here neither uses the elliptic interpolation theorem nor supplies an improvement of those distinct parameter tests. [Darling, 2612.05088v1, §§5–6](https://hexagonmath.org/pdf/2612.05088v1#page=6) · [Chudnovsky, arXiv:2610.26539v1](https://arxiv.org/abs/2610.26539v1).

Greedy selection still covers all exceptions above the cutoff with fewer than $m$ intervals $[b,Rb)$. The run packing in [Frequency §5](../../phase87/Visits/Frequency.md#5-packing-disjoint-waits-and-deriving-1) uses $m\log(4R)$, and clipping the early part uses $\log U$ for fixed $D$. The two improvements above affect only lower-order terms of these budgets. For fixed binary targets the quarter-power parameter choice remains $d\asymp(\log N)^{1/4}/(\log\log N)^{3/4}$. The established variable-depth bounds use the same cutoff shape and the same leading log-log loss. A reduction in the leading power or a logarithmic power requires a change beyond this allocation and choice of zeroth weight.

## Finite replay

Copy [spacing.py](spacing.py) and [spacing_expected.txt](spacing_expected.txt) into a fresh isolated directory on Hail. The tests enumerate all nested codimension chains up to dimension seven, compare exact rational spacing thresholds in eight dimensions, check the displayed parameter inequalities at seven integer precisions, and count monomials for a two-direction slice. The chain count can also be obtained as $\sum_{m=1}^7 {2m\choose m+1}=4081$. The slice uses $T=120$, $(w_1,w_2,w_3)=(1,3,5)$, $\theta=1/2$ and cutoff $sT=10$. The upper quotient has a rectangular basis of size $40\cdot24$, and the lower cutoff admits the five pure powers of the first normal parameter of exponents zero through four. These computations certify the indicated finite cases only.

~~~sh
python3 -I -B spacing.py > ordinary.txt
python3 -I -B -O spacing.py > optimized.txt
cmp spacing_expected.txt ordinary.txt
cmp spacing_expected.txt optimized.txt
~~~

On Hail with Python 3.14.4 both commands exited zero and matched the expected bytes. With `--bad-spacing`, both exited nonzero with `ValueError: spacing fails at a codimension` because the strict inequality at $k=m$ became equality. The SHA-256 of the script is `6db4c5310482926846312c1b15f9aad2d198cb5f9ac48025b7656be056d02335`, and that of both outputs and the expected file is `5ff1c66a3da750d22606231071bbf7e210a8b562aa51ea2b446195fa16b305ad`.
