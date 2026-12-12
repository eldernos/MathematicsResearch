# Quantitative multibase discrepancy from separated digit changes

Phase 63, Wave I, Lane F. Self-review at revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3`, 2026-12-12. Cross-model review is not independent human peer review.

## 1. Statement and evidence

For an integer $d\ge2$, put $u_j=\{d^jx\}$ and let $D_N(x;d)$ be the supremum over $0\le a<c\le1$ of the absolute difference between the fraction of $0\le j<N$ with $u_j\in[a,c)$ and $c-a$. Write
$$
G_d=N(1-D_N(x;d)),\qquad R_d(x,N)=G_d/(\log N)^2,\qquad
M_B=\max_{d\in B}R_d,\qquad W_B=\sum_{d\in B}(\log d)R_d.
$$
Here $B$ is a fixed nonempty finite set of bases, with repetitions removed. Logs are natural except where indicated. With greedy digits $a_k$ of $\{x\}$, a change at $k$ means $a_k\ne a_{k+1}$. Its position is $k\log d$. Thus $\mathrm{DC}_d(N)$ may read digit $N+1$. Two bases are independent if no positive powers agree.

**Paper proof, with External input.** For every irrational $x$, including Liouville numbers, the following bounds hold.
$$
\begin{aligned}
\liminf_{N\to\infty}\frac{M_{\{2,3\}}(x,N)}{\log\log N}
 &\ge \frac{1}{320(\log 2)(\log 6)^2},\\
\limsup_{N\to\infty}\frac{M_{\{6,12\}}(x,N)}{\log\log N}
 &\ge \frac{1}{320(\log 2)(\log 6)(\log 72)} .
\end{aligned} \tag{1}
$$
More generally, positivity of the liminf of $M_B/\log\log N$ for **every** irrational is equivalent to $\gcd(B)=1$. Positivity of the limsup for **every** irrational is equivalent to the presence of an independent pair. The constants in §7 depend only on the bases. No common onset over all irrationals is asserted. At any prescribed large $N$, a sufficiently small positive irrational puts all $N$ points in all bases arbitrarily close to zero, giving $G_d \le \varepsilon$ (for any prescribed $\varepsilon > 0$) there.

The quantitative step counts windows which can fail. It never computes the largest failing window. On a geometric sequence of scales, at most $O_B(2^{HJ})$ eligible windows fail to supply $J$ separated marks. The saving that permits $J$ of order $\log\log N$ is to round **ordered group positions**, with one coordinate per group, and use the special coordinate-and-sum form of the interval theorem.

* **Kernel-verified** refers only to the existing Phase 62 elementary results in [Phase62MultiBaseDiscrepancy](../../NormalityChecker/Phase62MultiBaseDiscrepancy.lean#L671) and [Phase62MultiBaseLimsup](../../NormalityChecker/Phase62MultiBaseLimsup.lean#L1070). See the [collective iff](../../NormalityChecker/Phase62MultiBaseDiscrepancy.lean#L899), [indexed version](../../NormalityChecker/Phase62MultiBaseDiscrepancy.lean#L940), [family peak iff](../../NormalityChecker/Phase62MultiBaseLimsup.lean#L1553), and [6,12 bound](../../NormalityChecker/Phase62MultiBaseLimsup.lean#L1639). Their normalization agrees with this one. The Lean peak proof uses jumps of rounded $(d-1)d^jx$ and [a valuation margin at marked lengths](../../NormalityChecker/Phase62MultiBaseLimsup.lean#L448). The proof below uses ordinary changes and proves its own packing estimate.
* **Paper proof** covers the new deductions. The only deep **External input** for (1) is Evertse–Ferretti §1, detailed in §4. No new **Lean-supported paper proof** or Lean result is claimed. The Yaroshevskaya preprints supply comparison and substantial methodological precedent. Neither is needed as a lemma.
* **Finite certificate** applies only to §9. **Conditional** applies to the optional all-horizon extension under the approximation assumption in §7. **Open** here are optimal rates, an effective threshold for *every single* late window by this method, and global priority.
* The baseline is [GF-535 and GF-536](../../docs/registry/GF.toml#L8169), [BA-286](../../docs/atlas/barriers.toml#L4599), [W1-C1 §§3–7](../phase62/w1-c1-multibase-limsup-astra.md), its [review §§1–3](../phase62/r1-c1-multibase-limsup-review-neon.md) and the [exchange §§2–4](../phase62/w2-ex-multibase-c-sol.md). The last obtained a point-independent divergent gauge with ineffective thresholds. The elementary iff results alone supply no divergent rate.

## 2. Primary sources and overlap

### Bugeaud's printed argument

**External input for attribution.** Y. Bugeaud, [*On the expansions of a real number to several integer bases*](https://doi.org/10.4171/RMI/697), Rev. Mat. Iberoam. 28 (2012), 931–946. I checked [Theorem 2.3, p. 935](https://ems.press/content/serial-article-files/38399?nt=1#page=5), [§5, pp. 941–944](https://ems.press/content/serial-article-files/38399?nt=1#page=11) and the [author version, Theorem 3 and §5](https://irma.math.unistra.fr/~bugeaud/travaux/BasesdiffDEF1.pdf#page=13). The theorem states joint logarithmic lower bounds for both changes and nonzeros at one common index, eventually for coprime bases and cofinally for other independent pairs.

**What the displays actually do.** First take $b$ quiet from digits $N+1$ through $2N+C+1$, with $n\le N$ the minimal depth of that run. Write $f=b'$, $\lambda=\log b/\log f$, $C=2+\lceil2/\lambda\rceil$. The first numerator is $r=(b-1)R+a$ by (5.5)–(5.7), with $R$ the length-$n$ prefix and $a$ the repeated digit. The second depth $h$ is set by (5.1), without a minimality requirement. In the noncoprime branch the same notation is retained. The displayed conditions are
$$
h+1\le\lambda(2N-n+C-1)<h+2,\qquad
r f^h(f-1)=r'b^n(b-1). \tag{2}
$$
The second equality is (5.3). For $p\mid b$, its exact consequence is
$$
v_p(r)-v_p(r')=n v_p(b)-h v_p(f)-v_p(f-1).
$$
If $p\nmid f$, (5.4) follows with offset $v_p(r')-v_p(f-1)>-\log_p f$. That step passes. In the final equal-support paragraph, p. 944, the text distinguishes two exponent ratios and specifically concludes a positive linear lower bound for a valuation of **$r$**. The displayed reasoning does not select between $r$ and $r'$ or shorten $h$. Different ratios force a large absolute difference somewhere, with no prescribed sign.

**Verdict on this one inference, refuted as written. Paper proof.** Put $b=6,f=12$, $n_i=32\cdot10^{i-1}$ and $x=\sum_i6^{-n_i}$. Infinitely many ones and unbounded zero runs give irrationality. At $n=n_i$, $N=2n$, let $P=6^n\sum_{j\le i}6^{-n_j}\equiv1\bmod6$. Then $C=5$, $h=\lfloor\log_{12}(6^{3n+4})\rfloor-1>n$. The positive tail below $2\cdot6^{-10n}$ preserves the terminating prefixes through **$4n+6$** and $h+1$ respectively. Both grids contain the partial sum there. Equation (2) holds with
$$
r=5P,\qquad r'=11P\,12^h/6^n .
$$
The two valuation differences at $2,3$ are $n-2h,n-h$, both negative, and both valuations of $r$ vanish. The true second depth is $n$ with numerator $11\cdot2^n P$, indivisible by $3$ and of $2$-valuation $n$. At the padded depth $12\mid r'$, which destroys the last-change residue. Conversely $12^{-n}$ has true depths $2n,n$ in $6,12$ and numerators $5\cdot3^n,11$. This time $6$ must be first. These checks confirm the need for the orientation step in GF-536. **Theorem 2.3 survives** by the independent argument below, including its nonzero conclusion from $\mathrm{DC}_d(N)\le2\mathrm{NZ}_d(N)+1$. There is no claim of an error in (5.3) itself.

### The December preprints

**External input for attribution, checked 2026-12-12.** Searches by exact DOI, title, author, coprime bases, digit changes and critical ratio led to the following records. Direct HTTP requests following both DOI redirects to ResearchGate, and direct requests for the two PDF URLs, gave 403 HTML. The web reader successfully opened the ResearchGate DOI landing pages, their author-uploaded full texts and **both PDF links**. I inspected the relevant statements and proof passages in those versions. No local PDF was retained, and no byte hash is claimed for the ResearchGate PDFs.

* **Y1.** Irina Yaroshevskaya, [*Digit Changes in Several Coprime Bases: Above and at the Critical Ratio*](https://doi.org/10.13140/rg.2.2.14607.21924), [83-page PDF](https://www.researchgate.net/profile/I-Yaroshevskaya/publication/418772737_Digit_Changes_in_Several_Coprime_Bases_Above_and_at_the_Critical_Ratio/links/6b11cdd61167267b1ec79d58/Digit-Changes-in-Several-Coprime-Bases-Above-and-at-the-Critical-Ratio.pdf#page=5), dated 3 December 2026, 09:55 America/Phoenix. [DataCite](https://api.datacite.org/dois/10.13140/rg.2.2.14607.21924) registered it December 3. [OpenAlex W7242512896](https://openalex.org/W7242512896).
* **Y2.** Irina Yaroshevskaya, [*Digit Changes at the Critical Ratio*](https://doi.org/10.13140/rg.2.2.35110.15686), [109-page PDF](https://www.researchgate.net/profile/I-Yaroshevskaya/publication/418870805_Digit_Changes_at_the_Critical_Ratio/links/6b149e5e9627ad305fd9be5a/Digit-Changes-at-the-Critical-Ratio.pdf#page=51), dated **5 December 2026**, 16:25 America/Phoenix. [DataCite](https://api.datacite.org/dois/10.13140/rg.2.2.35110.15686) registered it December 11 UTC. [OpenAlex W7250369335](https://openalex.org/W7250369335) now resolves. The registration date and the date on the text differ. Both OpenAlex records returned HTTP 200, no PDF URL and empty referenced-work lists. The metadata alone would miss the mathematical overlap.

The notation $\alpha_d(\lfloor Y/\log d\rfloor)$ in those texts is $P_d(Y)$ below. Both count the change at $k$ by reading $k+1$. Their letters $p_i$ denote integer bases and need not be primes. “Common” in the table distinguishes a common *position window* from the common *digit horizon* $N$ and from evaluating all discrepancies at that $N$.

| Source | Bare changes | Separated packing | Common scale or horizon | Independent bases sharing primes | Collective gcd | Explicit rate and scope |
|---|---|---|---|---|---|---|
| Bugeaud 2.3, §5 | Summed DC and NZ | Geometric intervals, no logarithmic buffer in statement | Same $n$ for counts | Cofinal logarithmic bound, orientation as above | Coprime pair gives eventual bound | $c\log n$, unspecified $c>0$ |
| Y1 3.1–3.2, pp. 5–9 | More than each fixed $K$ in every sufficiently late $(Y,RY]$, $R>s/(s-1)$, $s$ pairwise coprime bases | Groups bounded offsets in a contradiction with at most $K$ individual marks | Positions $k\log d$, common-index count follows | Outside 3.1 | Pairwise hypothesis | Ineffective onset. With at most $K$, distance to $(\prod_i(p_i-1))^{-1}\mathbb Z$ at most $P e^{-\beta Y}$ for $1<\beta<(s-1)R/s$, $P=\max p_i$ |
| Y2 3.1, 4.1, 6.1, 6.11, 6.13–14 | Pairwise constants improved beyond the root of $z^s=z+1$. Any fixed $K$ above the collective critical ratio | Counts individual marks | Matched positions and common $n$ | Common prime permits residual small-count subsequences | **Exactly** no common prime for universal eventual logarithmic counts and for DC divided by $\log n$ tending to infinity | 6.1 gives $\log n/\log\kappa_s-O_x(1)$, $\kappa_s^s=\kappa_s^{s-1}+1$. 6.14 is qualitative |
| Y2 6.19–6.27, pp. 43–55 | DC and NZ, interval exceptions counted | Quota on individual marks, dimension up to $K+s$ | Same $n$, eventual | 6.19 assumes finite irrationality exponent. 6.22 permits a weaker approximation hypothesis for logarithmic counts. 6.27 uses a supplied irrationality measure | 6.26 covers **all** irrationals at gcd one | 6.26–27 give $\gg\log n\log\log n/\log\log\log n$ under the respective assumptions |
| GF-535, GF-536 and BA-286 | Also bare-count implications | Buffered disjoint predecessor blocks, including reversed marks | One $N$ for $M_B$ | Universal positive limsup iff an independent pair exists | Universal positive liminf iff gcd one | Explicit elementary constants, then an ineffective divergent gauge |
| This note | $\gg_B\log N\log\log N$ summed DC and hence NZ on the stated horizons | $2\log N$ separation in position within base, allowing arbitrarily many changes inside a group | Same $N$ for selection and all $R_d$ | Cofinal for every irrational, including Liouville | Eventual for every irrational | (1) and §7, $\gg_B\log\log N$ for $M_B$ |

For precision, in the notation of §3 let $\lambda(F)=\sum_p\min_{d\in F} w_d(p)$ and $\lambda_c=\lambda(B)$. Over partitions $\mathcal P$ of $B$ into $r\ge2$ nonempty parts, Y2 §§6.4 and 6.7 use
$$
T_c=\max_{\mathcal P}\frac{\sum_{F\in\mathcal P}\lambda(F)-\lambda_c}{r-1}.
$$
When $\gcd(B)=1$ this is $T_*$ of Theorem 6.11, equal to $s/(s-1)$ in the pairwise coprime case and $1+\log5/\log15$ for $(6,10,15)$. Y2 6.14 is for every fixed $R>T_*$. For $R>T_c$ and $1<\beta<R$, Y2 6.25 forces equal cuts near the number outside its exceptional scales if the window contains at most $K$ individual marks. Our choice of ratio 5 addresses the growth of the packing count and does not approach that critical ratio.

For comparison the elementary GF-535 weighted lower bounds are $1/\log\varphi$ for collective gcd one and $1/\log\lambda_s$ for pairwise coprime bases, where $\varphi=(1+\sqrt5)/2$ and $\lambda_s^s=\lambda_s+1$. Y2 4.1 gives its bare-count coefficient with a computable $\mu<\lambda_s$. GF-536 gives the elementary $\limsup M_{\{6,12\}}\ge1/(\log72\,\log2)$. The normalization in (1) has an additional growing factor.

**Overlap verdict.** The collective-gcd bare-count result is known after translation of notation in Y2. This corrects the narrower provisional comparison in the Phase 62 notes. Y2 6.19 and 6.22 already use minimal depths, prime valuations and a reversal, explicitly choosing the larger true logarithmic depth in the proof of 6.22 on p. 47. Credit this orientation precedent separately from the audit of Bugeaud's display. Y2 6.25 already counts intervals of exceptional heights, rounds local sizes, centers by their means and bounds coefficients through a descent. Its count is $\exp(O((K+2)\log(K+2)))$. See also the discussion on p. 55 of the loss from rounding. We use one coordinate-and-sum system per ordered profile, with $\exp(O_B(J))$ profiles and no descent. These are substantial overlaps in method.

The inspected preprints are partial or adjacent results for the discrepancy claim. Neither PDF text search for “discrepancy” returned a match, and the relevant theorems do not state the separated cost bound. Y2 [Question 8.5, p. 95](https://www.researchgate.net/profile/I-Yaroshevskaya/publication/418870805_Digit_Changes_at_the_Critical_Ratio/links/6b149e5e9627ad305fd9be5a/Digit-Changes-at-the-Critical-Ratio.pdf#page=95) asks about unbounded summed DC divided by $\log n$ for every irrational in an independent pair with a common factor. The Phase 62 reverse lemma already gives an affirmative paper answer. Section 7 quantifies it and addresses the common-grid condition of Y2 Proposition 6.23. This is a comparison of specific versions of unrefereed preprints, with no independent validation of all their proofs or supplements. **Priority is withheld** for the rate, orientation repair and discrepancy results. No exhaustive forward search or global novelty claim is made.

## 3. Cuts and the choice of a numerator

**Paper proof.** Work with $x\in(0,1)$ by taking the fractional part. At scale $U$, put $m=\lfloor U/\log d\rfloor$ and let $P_d(U)$ repeat digit $a_{m+1}$ after place $m$. Summing the geometric tail gives
$$
(d-1)P_d(U)=a_1+\sum_{1\le k\le m}(a_{k+1}-a_k)d^{-k},
\qquad |x-P_d(U)|\le d^{-m-1}<e^{-U}. \tag{3}
$$
The error uses the closed cylinder, so repetition of $d-1$ is allowed. If $n$ is the true last change through $m$, then
$$
P_d(U)=\frac{r_d}{(d-1)d^n},\qquad
r_d=(d-1)\lfloor d^n x\rfloor+a_{n+1}\equiv a_{n+1}-a_n\ne0\pmod d. \tag{4}
$$
Before any change the depth is zero. For irrationals the depths tend to infinity.

For an ordered independent pair $(d,f)$ define $w_d(p)=v_p(d)\log p/\log d$. The weights sum to one, and the vectors differ since proportional integer factorization vectors would give equal positive powers. Choose $p=p_d$ with $w_d(p)>w_f(p)$ in each orientation. Fix $0<\gamma\le1$ at most all these positive differences for the finitely many ordered pairs used. Write $e=v_p(d)$.

At an equality of two cuts with $n \ge 1$ and $r_f > 0$ (which holds for every $x \in (0, 1)$ once $n \ge 1$), take the orientation with **larger true marked length** $n\log d\ge m'\log f$, where $m'$ is the true depth in $f$. Taking valuations after cross multiplication in (4) gives
$$
v_p(r_d)\ge en-m'v_p(f)-v_p(f-1)
\ge en\left(1-\frac{w_f(p)}{w_d(p)}\right)-v_p(f-1)\ge e\sigma n, \qquad \sigma=\gamma/2, \tag{5}
$$
once $e\gamma n\ge2v_p(f-1)$. If $d=p^e$ this contradicts (4) at large depths. In all other cases we can work backwards from $n$. In $(6,12)$ use $p_6=3$, $p_{12}=2$. Since $3^5>6^3$ and $4^9>12^5$, both weights exceed $1/2$ and each advantage exceeds $3/5+5/9-1>1/8$. Thus $\gamma=1/8$ works here and also for $(2,3)$.

## 4. The interval theorem and the precise height issue

**External input.** J.-H. Evertse and R. G. Ferretti, [*A further improvement of the Quantitative Subspace Theorem*](https://doi.org/10.4007/annals.2013.177.2.4), Ann. of Math. 177 (2013), 513–590. Checked the published [§1, (1.3), (1.5)–(1.7), Theorem 1.2, pp. 514–516](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=4) and [Lemma 15.3, (15.7)–(15.8), p. 567](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=55). Here is the specialization used, with $m$ denoting their dimension $n$.

Take the ground field $\mathbb Q$, the ordinary absolute value at infinity and $|p|_p=p^{-1}$. For a finite set $S$ of places including infinity take, at each place, $m\ge2$ independent forms chosen from the coordinates and their sum. Let $\sum_i c_{iv}=0$ at each place, $\sum_{v\in S}\max_i c_{iv}\le1$, $0<\delta\le1$. Put
$$
H_Q(z)=\prod_{v\in S}\max_i\big(|L_{iv}(z)|_v Q^{-c_{iv}}\big)
             \prod_{v\notin S}\max_i |z_i|_v .
$$
There is a proper subspace $E$ and there are at most
$$
10^5\,4^m m^{10}\delta^{-2}\log(6m/\delta) \tag{6}
$$
intervals $[Q_i,Q_i^\omega)$, $\omega=\delta^{-1}\log(6m)$, such that if $Q>m^{1/\delta}$ and $H_Q(z)\le Q^{-\delta}$ for some $z\notin E$, then $Q$ belongs to their union. The intervals depend on the system, weights and $\delta$, and their starting points are ineffective. By (1.7) and Lemma 15.3 the equations of $E$ are sums over nonempty disjoint coordinate sets equal to zero. Thus there is at least one nonempty sum and **every coefficient has absolute value at most one**. The individual equation heights in the integer sup norm are one. The minors of this disjoint-support equation matrix are $0,\pm1$.

**Why a count alone would leave a gap.** A single hyperplane can have unbounded coefficient height, for example $X_1-hX_2=0$. With the ordinary finite-cover statement one would need a nonzero annihilating integer vector $c$ for each bad tuple with $\log\max_i |c_i|$ strictly smaller than its relevant dominance margin (in reverse also allowing for the number of terms). Counting hyperplanes does not give this. The interval version handles just **one** subspace outside unknown ranges. We exclude it with its actual equations and charge every remaining possible failure to a range. No height estimate for any of the other subspaces is used. This proves a statement about many windows even though the last exceptional scale is unknown.

## 5. A bad window gives a vector outside the exceptional subspace

**Paper proof.** Let $J\ge2$ be an integer. Choose integers $A\ge4/\gamma$, $D\ge5$. In the reverse argument require $Dw_d(p)\ge2$, possible uniformly in the two orientations. In forward windows the right endpoint will always be $5T$. In reverse it will be $DT$. In particular $A=32$, $D=5$ work for the two pairs in (1). Put $L=\operatorname{lcm}_{d\in B}(d-1)$, $P=\max B$. Use position spacing $s$ and scale $T$ satisfying
$$
s\ge\max(1,\log(2LP)),\qquad T\ge64JA(A+1)^J s. \tag{7}
$$
A window is bad if fewer than $J$ marks can be selected with spacing at least $s$ **within each base**, summed over the allowed bases. All coordinates below are rational. Denote the initial coordinate by index 0.

### Forward

Require that at every $U\in[T,3T/2]$ some independent pair has distinct cuts. Suppose $(T,5T]$ is bad. Divide $(T,3T/2]$ into $2J$ equal left-open, right-closed boxes of width $T/(4J)$. If all odd boxes are occupied we can select $J$ marks. So one is empty. Take its left endpoint $U$ and an independent pair $b,c \in B$ with distinct cuts there (for $|B| \ge 3$, restricting to $\{b, c\}$ keeps the remaining bases out of the bad-window count, so the pair is still bad with fewer than $J$ separated marks). Every mark above $U$ in this window is more than $T/(4J)$ beyond $U$.

For each of the two bases greedily take the least remaining mark and group all remaining positions less than $s$ beyond it. Repeat in increasing order. Their first positions constitute a valid selection, so altogether there are at most $J-1$ groups. For a group $g$ let $y_g$ be its last position and $l_g$ its width. Merge adjacent groups $h,g$ in the same base, $h$ first, whenever
$$
y_g-y_h\le A(l_g+s).
$$
At a merge the new width plus $s$ is $(y_g-y_h)+l_h+s$, at most $(A+1)$ times the previous maximum of width plus $s$. At termination all same-base predecessor gaps exceed $A(l_g+s)$ and
$$
l_g+s\le2(A+1)^J s\le T/(32AJ). \tag{8}
$$
In particular a group may contain many changes.

Set $z_0=L(P_b(U)-P_c(U))\ne0$. For group $g$ of base $d$ with last index $k_g$, use sign $+$ for $b$ and $-$ for $c$, and put
$$
z_g=B_g d^{-k_g},\qquad B_g=\pm\frac{L}{d-1}
        \sum_{k\in g}(a_{k+1}-a_k)d^{k_g-k}.
$$
The inner sum is nonzero modulo $d$ at its last change. A geometric sum gives $1\le |B_g|\le\exp(l_g+s)$. By (3),
$$
\left|z_0+\sum_g z_g\right|<2Le^{-5T}.
$$
The denominator of $z_0$ divides the **lcm** of the two powers through $U$, so $|z_0|\ge e^{-2U}\ge e^{-3T}$. There must be at least one group. Hence $2\le m=1+\#\{g\}\le J$. The places are infinity and the primes dividing $bc$. Replace coordinate 0 by the sum at infinity only. At each place the determinant is one, the distinct forms have integer coefficients $0,1$, and all nonzero maximal minors of the combined list have absolute value one. The product of the two base powers through $5T$ clears denominators and is at most $e^{10T}$. Since $|z_i|\le L$, the projective height is at most $Le^{10T}$. All outside factors of the twisted height are at most one even before clearing.

**Exclusion of every nonempty zero subsum.** A subsum with only $z_0$ cannot vanish. Otherwise choose a participating group $g$ of largest $y_g$ and the advantaged prime for its base $d$ over the other base $f$. Then
$$
\log|z_g|_p\ge w_d(p)y_g-(l_g+s).
$$
An earlier same-base term has log norm at most $w_d(p)(y_g-A(l_g+s))$, strictly smaller since $Aw_d(p)\ge4$. An other-base term has log norm at most $w_f(p)y_g$, also strictly smaller by (8) and $y_g>T$. This covers ties in position. For the prefix, the lcm gives $\log|z_0|_p\le U\max(w_b(p),w_c(p))=Uw_d(p)$, strictly smaller by the empty box and (8). The largest $p$-adic absolute value is unique, forbidding cancellation. This includes a putative equality of the final two cuts in a bad window.

### Reverse

At a true length $n$ satisfying (4)–(5), take $n\ge 2/\sigma$ and $DT\le \sigma n\log d/2$. With $d_j=a_{n-j}$, $a=a_{n+1}$, we have
$$
r_d=(a-d_0)+\sum_{j=1}^{n-1}(d_{j-1}-d_j)d^j+d_{n-1}d^n . \tag{9}
$$
A nonzero difference at exponent $j$ is the original change at $k=n-j$. When indexing instead by the adjacent pair $d_j,d_{j+1}$ it is $k=n-j-1$. Mark the exponent by $j\log d$.

Suppose $(T,DT]$ is bad. Take $z_0$ to be the sum through exponent $\lfloor T/\log d\rfloor$, including the constant term. It is nonzero modulo $d$ and $|z_0|\le d e^T$. Form greedy groups as above in this one base, without merging. Put $z_g=B_g d^{j_g}$ using the **first** exponent of each group. Its first difference gives $d\nmid B_g$ and $1\le|B_g|\le e^{l_g+s}$, where $l_g<s$. For $h=\lfloor DT/\log d\rfloor$ we have $h<n$ and $h+1\le\sigma n$. Equation (9) makes the sum of all coordinates divisible by $p^{e(h+1)}>\exp(Dw_d(p)T)\ge e^{2T}$. This excludes dimension one by the bound on $z_0$. Again $2\le m\le J$.

Use infinity and **all** primes of $d$, replacing coordinate 0 by the sum only at $p$. The matrices and coefficients have the same unit bounds. The vector is integral with norm and projective height at most $d e^{DT}$ by the geometric sum through $h$. Every subsum containing $z_0$ is nonzero modulo $d$. For a subsum of groups divide by the smallest participating $d^{j_g}$ and reduce modulo $d$. Only its first difference survives. Hence this vector also avoids $E$, with no need to bound any varying linear relation.

## 6. Counting exceptional scales without knowing their locations

**Paper proof.** Set $\eta=1/(16J)$ and $C=4(D+1)$. For each group take $t_g=y_g/T$ forward or $t_g=j_g\log d/T$ reverse, and $r_g=\eta\lfloor t_g/\eta\rfloor$. Thus $1\le r_g\le t_g<r_g+\eta$ and $\log|B_g|\le\eta T$. In this section $r_g$ is a rounded position. Use the following upper bounds $b_{iv}$ for $T^{-1}\log|L_{iv}(z)|_v$. The row for coordinate 0 refers to the **sum** at the special place. The symbol $q$ denotes a finite prime in $S$.

| System and index | Infinity | Prime $q$ |
|---|---|---|
| Forward 0 | $-19/4$ | $(3/2)\max(w_b(q),w_c(q))$ |
| Forward group in $d$ | $-r_g+\eta$ | $(r_g+\eta)w_d(q)$ |
| Reverse 0 | $5/4$ | $-Dw_d(p)$ for $q=p$, otherwise $0$ |
| Reverse group in $d$ | $r_g+2\eta$ | $-r_g w_d(q)$ |

Indeed the forward sum has size at most $2Le^{-5T}$, the reverse initial coordinate at most $de^T$, and $s\le T/4$. The prime bounds use the lcm for the first forward coordinate, integrality of the $B_g$, and the prime-power divisor in (9). The forward first row sums to at most $-19/4+3=-7/4$. The reverse first row sums to at most $5/4-2=-3/4$. Each group row sums to $2\eta$, so $\sum_{v,i}b_{iv}\le-5/8$ in both systems.

Let $\mu_v=m^{-1}\sum_i b_{iv}$ and put
$$
c_{iv}=(b_{iv}-\mu_v)/C,\qquad Q=e^{CT},\qquad \delta=1/(2Cm).
$$
The weights sum to zero at each place. The infinity range of the entries is at most $D+2$. The sum over finite places of the ranges is at most $2(D+1)$ forward by summing the two weight vectors, and at most $D$ reverse. Thus $\sum_v\max_i c_{iv}\le1$. The exponent of each twisted factor is at most $\mu_v T$, whence
$$
H_Q(z)\le\exp\left(T\sum_v\mu_v\right)
\le\exp(-5T/(8m))\le Q^{-\delta}.
$$
We have $0<\delta\le1$ and $T>2m\log m$ by (7), so $Q>m^{1/\delta}$. No lower bound on the ordinary projective height is required. Theorem 1.2 applies with exactly the systems of §5.

**Counting systems.** Fix the pair and branch, including its orientation and prime in reverse. Order the group coordinates by nondecreasing $r_g$, breaking ties by base, with any fixed order within identical tags. There are at most $16DJ+1$ possible rounded positions. The number of multisets of at most $J-1$ of them, allowing one extra padding symbol to give length $J-1$, is at most $\binom{(16D+1)J}{J-1}\le\binom{(16D+1)J+1}{J}$ by stars and bars. At most $2^J$ choices of base tags suffice. Thus at most $2^{(16D+3)J}$ profiles suffice, including the dimension. The cut, widths, coefficients $B_g$, exact positions and $x$ never enter the list of forms or weights. In particular, no extra permutation factor $J!$ occurs.

Use $T_i=T_0(D+1)^i$, $i\ge0$. Each interval in (6) meets at most $1+\log\omega/\log(D+1)\le\omega$ of the $Q=e^{CT_i}$, since the **logarithms** form a geometric progression. As $m\le J$, $\delta^{-1}=2Cm$, we may bound $\log(6m/\delta)$ by $12CJ^2$ and $\omega$ by $12CJ^2$. Hence per profile at most
$$
10^5\,576 C^4\,4^J J^{16}
$$
scales can be bad. Choose an integer
$$
H\ge16D+21+\left\lceil\log_2(10^5\,576 C^4)\right\rceil+
\lceil\log_2(A+1)\rceil .
$$
Using $J\le2^J$, altogether there are at most $2^{HJ}$ bad scales per fixed pair and branch, regardless of their locations. If a different independent pair can be chosen at each cut multiply by at most $|B|^2$. The bound holds even when the eligible input varies with the window. In (1), $D=5,C=24,A=32$ permit **$H=160$**.

## 7. A common horizon and explicit rates

**Paper proof.** Put $\ell=\log N$, $s=2\ell$, $T_0=\ell^2$ and
$$
J=\left\lfloor\frac{\log_2\ell}{2H}\right\rfloor .
$$
Eventually $J\ge2$ and (7) holds. In fact $\ell\ge2^{2HJ}\ge128JA(A+1)^J$ by the choice of $H$. The number of bad windows is at most $|B|^2\sqrt{\ell}$. Keep the geometric sequence of §6 through $DT_i\le c N$ for a fixed $c>0$ chosen below. Its size is
$$
\frac{\ell-2\log\ell}{\log(D+1)}+O_{B,c}(1).
$$
The gap between consecutive windows is at least $T_i\ge\ell^2$. Hence in the eligible cases we get
$$
\left(\frac{1}{2H\log 2\,\log(D+1)}-o(1)\right)\ell\log\ell \tag{10}
$$
changes with the prescribed separation by retaining exactly $J$ per good window.

* **Gcd one.** If all cuts coincide, their common reduced denominator divides $L$, since each prime misses some base. This is impossible for $U\ge\ell^2$ once $e^{-\ell^2}<\operatorname{dist}(x,L^{-1}\mathbb Z)$. There are at least two classes of proportional prime-exponent vectors, since a single class would share a prime. The graph joining different classes is connected. Hence two distinct cuts occur on an independent edge. The forward premise holds at every required $U$, including for $(6,10,15)$. Take $c=\min(1,\min_{d\in B}\log d)$, so all original indices are at most $N$ and the first positions are above $\ell^2$.
* **One independent pair.** Restrict to the pair. If cuts differ at all sufficiently large scales, use the preceding forward argument with that onset. Otherwise choose arbitrarily large equality scales. Orient by (5) and take **$N=n$**, the true depth in the selected base (by §3, a prime-power winning base $d = p^e$ contradicts (4) at large depths, so the winning orientation is automatically non-prime-power). These horizons are unbounded. One may fix the orientation on a subsequence. Use reverse windows with $c=\sigma\log d/2$. Reflection preserves position distances and puts all original changes in $[N/2,N]$. Both discrepancies are evaluated at $N$, even if the other depth is larger. There is no requirement that $n$ be comparable to the initial coincidence scale.

For either prescribed pair, the numerical eligibility conditions above admit a particularly simple tower bound for a fixed quota $j\ge2$. One can use $c=1/64$ in both branches. For $\ell\ge2^{320j}$ the bounds (7) and $2^{160j}\le\sqrt\ell$ hold with $J=j$. There are at least $\ell/(2\log6)$ good windows, since
$$
2\log\ell+\log(320)+(\log6)\sqrt{\ell}\le\ell/2
$$
in this range (each logarithm is bounded by $\sqrt\ell$, and $\log6<2$). Thus $N_j=2^{2^{320j+1}}$ suffices for the numerical conditions. If $E_0=1$, $E_{i+1}=2^{E_i}$ then $320j+1\le65536\cdot2^{j-1}\le E_{j+3}$, so $N_j\le E_{j+5}$. The point-dependent distinctness or true-depth condition is still required. This threshold guarantees a supply of good windows. The last bad window remains unlocated.

To convert (10) to discrepancy, take
$$
K_d=\left\lfloor\frac{\ell-3\log\ell}{\log d}\right\rfloor-2.
$$
For large $N$ all retained changes in base $d$ have $K_d\le k\le N$ and are $K_d$-separated. If their number is $J_d$, §8 gives $G_d\ge\min(Nd^{-K_d-2},\lfloor N/2\rfloor,K_dJ_d)$. The first cap is at least $\ell^3$ and $K_dJ_d=O_B(\ell^2\log\ell)$, so neither cap binds eventually. Since $K_d\log d=(1-o(1))\ell$, we obtain on these same horizons
$$
\frac{W_B}{\log\log N}\ge\frac{1}{2H\log 2\,\log(D+1)}-o(1),\qquad
M_B\ge\frac{W_B}{\sum_{d\in B}\log d}.
$$
For a finite version in the two displayed pairs, keep the fixed quota $j\ge2$ at $N\ge N_j$ with the stated branch premise. There are at most $\ell$ windows since $1+\ell/\log6\le\ell$ here. We have $K_d\log d\ge\ell-3\log\ell-3\log12\ge\ell/2$, $K_d\le2\ell$, $j\le\ell/2$ and $\lfloor N/2\rfloor\ge\ell^3$. Thus $K_dJ_d\le\ell^3$ and the preceding lower count of good windows gives $M_B\ge j/(4\log6\sum_{d\in B}\log d)$. For $(2,3)$ the only additional point-dependent test needed is $e^{-\ell^2}<\operatorname{dist}(x,\tfrac12\mathbb Z)$.

This proves (1) and the positive assertions. In the peak case one can use only the two selected bases in the denominator. In particular $\log^* N=o(\log\log N)$, for example by iterating base-two logs twice and bounding the remaining count by $O(1+\log_2\log_2\log_2 N)$. The requested log-star inequalities follow with room to spare.

**The grid question.** In Y2 Proposition 6.23 consider a common-grid rational of reduced denominator $q$ and fix two independent bases of the family. If either expansion changes infinitely often, the total change count is infinite. Otherwise both are eventually constant. For each take the minimal $n$ with $(d-1)d^n$ times that rational integral, reducing modulo one first. In the greedy expansion this is the final change depth, since the remaining fractional part is a fixed point and (4) precludes shortening. For $q$ large, $\log q-\log(d-1)\le n\log d$ and $n\le\lceil\log_2 q\rceil$ by prime factorization. Equations (4)–(5) and the reverse proof apply to this finite prefix without irrationality (with §3 ruling out a prime-power winning orientation at large depth). Thus the total change count is $\gg_B(\log\log q)\log\log\log q$ for all sufficiently large such $q$. In particular the sufficient growth in Proposition 6.23 holds. The affirmative answer to Question 8.5 follows already from (10), for every irrational.

**Conditional extension.** Assume an independent pair and, as in Y2 6.22, the bound $|x-u/q|\ge\exp(-M(\log q)^\nu)$ for $M>0$, $\nu\ge1$, every integer $u$ and all sufficiently large $q$. Then $M_B\gg_{B,\nu}\log\log N$ **eventually**. For each $N$ consider scales $[\sqrt N,c_0 N]$ with $c_0=\min(1,\log b,\log c)$ for the two bases $b,c$. If there is no equality, run the forward windows starting at $\sqrt N$ through $DT_i\le c_0N$, retaining $(1/2-o(1))\ell/\log(D+1)$ windows after exceptions. Otherwise the common denominator tends to infinity by irrationality and (3), and $\log q\ge(\sqrt N/M)^{1/\nu}$. Thus the larger true scale satisfies $n\log d\ge\log q-\log(d-1)$ and $n\le N$ (and §3 rules out a prime-power winning orientation at large depth). Use reverse windows starting at $\ell^2$ up to $DT_i\le\sigma n\log d/2$ with the original $s=2\ell$. There are at least $(1/(2\nu)-o(1))\ell/\log(D+1)$ good windows, and $n/(2\ell)\to\infty$. They give the required bound at the original $N$. This additional assumption plays no part in (1).

## 8. Track W handoff and trough tests

**Paper proof.** In one base let $1\le k_1<\cdots<k_r\le N$ be any changes, $k_0=0$, and let $K\ge1$ be an integer. Put
$$
V_K=\sum_{i=1}^r\min(K,k_i-k_{i-1}).
$$
This is exactly the size of the union of the clipped predecessor blocks $[k_i-K,k_i-1]\cap[0,N-1]$, by adding the blocks in order. If $P_K$ is the largest $K$-separated subset size using only $k_i\ge K$, then
$$
KP_K\le V_K\le(2K-1)P_K+K-1,\qquad
G_d\ge\min\{Nd^{-K-2},\lfloor N/2\rfloor,V_K\}. \tag{11}
$$
For the upper bound greedily select the first remaining eligible index and cover all subsequent indices less than $K$ beyond it. Greedy is optimal by exchanging the first selected index with the earliest one and iterating. Each group covers at most $2K-1$ starts, and the early indices cover at most $K-1$. The lower bound counts disjoint blocks. A pair at $K,2K-1$ for $K>1$ already gives $V_K=2K-1$ with $P_K=1$.

For the mass bound, a change at $k$ gives $\|(d-1)u_{k-1}\|\ge d^{-2}$ where $\|\cdot\|$ is distance to the nearest integer. Indeed for first digit $a$, the interval with two digits $aa$ contains $a/(d-1)$, whose distances to its edges are $a/((d-1)d^2)$ and $(d-1-a)/((d-1)d^2)$. At $a=0,d-1$ a different second digit can cross only the edge of positive distance. Other fixed points are at least $1/(d(d-1))$ from the first-digit interval, counting both representatives of zero.

For any test interval choose it or its circular complement to express absolute discrepancy as a positive excess. The cost is the number outside the resulting arc plus $N$ times its length $l$. If $l<d^{-K-2}$ and no consecutive points are inside, at least $\lfloor N/2\rfloor$ are outside. Otherwise a consecutive inside pair gives $\|(d-1)u_j\|\le dl$ at every inside start by the circle triangle inequality. If $j$ were in a predecessor block, multiplication by $d^{k-1-j}$ would give $\|(d-1)u_{k-1}\|\le d^K l<d^{-2}$. Thus the entire union is outside. This proves (11), including $k=N$, without assuming attainment.

**Wave II handoff.** For candidate marks from a word test, require displacement clearance $\|(d-1)u_{k-1}\|\ge\tau$ and pass the sorted list with $V_K$ at the common horizon. The same proof replaces the first cap by $N\tau d^{-K}$. A burst of $r$ consecutive marks starting at $K$ gives $V_K=K+r-1$, so counting $Kr$ would overstate the covered starts. In the simultaneous burst of [BA-286, proof §2.2](../phase62/w2-ex-multibase-c-sol.md#22-simultaneous-bursts-with-many-bare-changes), $r\gg_B(\log N)^{3/2}$ in each base but every block is confined to $O_B((\log N)^{3/2})$ starts and $M_B\to0$ on the same horizons. The reusable statistic is the sum of clipped gaps.

**Common-prime check.** If $p$ divides all bases and $d\le p^C$ for all $d$, put $h_1=4$, $h_{j+1}=2^{h_j}$, $x=\sum_j p^{-h_j}$ and $N=\lfloor h_{j+1}/(2C)\rfloor$. The same sparse-digit argument gives irrationality. For $h_j\le k<N$, the partial sum through $j$ becomes integral after multiplication by $d^k$, and the remaining tail lies in $(0,2p^{-h_{j+1}/2})$. Therefore
$$
G_d\le h_j+2Np^{-h_{j+1}/2},\qquad M_B=O_B(1/\log N)
$$
on these horizons. This refutes an eventual version of the second line of (1). For $(6,12)$ take $p=2,C=4$. The partial sum is $u/2^{h_j}$ with $u$ odd, of true depths $h_j$ in 6 and $\lceil h_j/2\rceil$ in 12 for the even $h_j$ here. The larger scale is in base 6 and its true numerator is $5u3^{h_j}$, of $3$-valuation $h_j$. The tail preserves these true depths at a common cut, for instance $U=h_j\log 6$, for large $j$. The reverse peak is at $N=h_j$, far earlier than the trough at $2^{h_j}/8$.

With gcd one a prime common to every base is impossible. More concretely for the same dyadic series and $d=3$ or $15$, the partial-sum residue at every start is odd modulo $2^{h_j}$ and has distance at least $2^{-h_j}$ from an integer. The remaining tail at the trough is $<2^{1-h_{j+1}/2}$, too small even to wrap. Thus the proposed zero arc misses these bases, in $(2,3)$ and $(6,10,15)$ respectively. Failure of this arc alone does not give a discrepancy lower bound. The proof in §§5–7 excludes every trough of the indicated size under collective gcd one.

Finally with no independent pair, the prime-exponent vectors are proportional. Dividing one by the gcd of its entries gives a primitive vector. Each integer vector on that ray is an integer multiple, by reducing the scalar to lowest terms. All bases are powers $a^r$ of one integer $a\ge2$. The irrational $\sum_{j\ge1}a^{-2^{2^j}}$ then has only $O_r(\log\log N)$ nonzero grouped digits through $N+\lceil\log_d N\rceil$. Each spoils at most $\lceil\log_d N\rceil$ starts for the zero-prefix arc of length $d^{-\lceil\log_d N\rceil}$. Hence $M_B\to0$ on all horizons, also [kernel-verified](../../NormalityChecker/Phase62MultiBaseLimsup.lean#L1521). This and the common-prime construction prove both necessity statements.

## 9. Finite certificate and receipt

[Verifier](../../scripts/phase63_w1_f_multibase_rate_astra.py). It uses only standard-library integer and Fraction arithmetic, with explicit failures. The AST guard reads the file itself and rejects floating or complex literals and constructors, true division including augmented assignment, assertions and dynamic evaluation. It tests 12 negative source fragments without executing them. It is a syntactic guard for this source. No network, external data or Lean execution is involved.

* With $n=32,320,3200$ the padded $h$ values are $71,694,6924$. The checker compares the valuation identity including its offset, both true-depth orientations, tail-enclosed floors through the full quiet run, both reflection conventions and 34 reverse windows with nonempty subset tests.
* All nonempty subsets of an eleven-position grid at four spacings give 8,188 grouping tests. There are 36 forward rational vectors (with the forward `subset_test` exercised on the 6 `(2, 3)` cases with $t \ge 9$) and 624 exact rational tests of the rounded upper bounds, centering and twist for $2\le m\le J\le13$. These include endpoint majorants for both branches. They do not numerically evaluate a transcendental logarithm or test the Subspace Theorem itself.
* Quotas $1$ through $128$ test tower, buffer, multiset and exception inequalities on the logarithmic scale. The trough test checks every start from $h$ through $N-1$ for $h=16$ in four bases, and divisibility, parity and tail inequalities at $h=65536$ symbolically. All $9^3$ triples of exponents $0$ through $8$ test the collective denominator bound for $(6,10,15)$.
* All 1,024 subsets of $[1,10]$ for $1\le K\le5$ check clipped unions and packing bounds. A separate check uses sorted orbit points, with $ND_N=1+\max_i(i-Nu_{(i)})-\min_i(i-Nu_{(i)})$ for zero-based ranks, including ties. It tests (11) on 288 combinations of four bases, three rational inputs, four horizons and six lengths.

Executed on Windows with CPython 3.13.13 from the project root. Both commands exited 0 with empty stderr and byte-identical stdout ending in `PASS 96476 checks`. Appending `--fail` to each command exited 1 with empty stdout and the specified negative-control exception, including under optimization.

~~~powershell
python -I -B scripts/phase63_w1_f_multibase_rate_astra.py
python -I -B -O scripts/phase63_w1_f_multibase_rate_astra.py
~~~

| Bytes checked | Length | SHA-256 |
|---|---:|---|
| Verifier | 16033 | `3c241f499fdeaa9000339e0664b14d5b593c34a616fedbc00ec6b81eb761c0e5` |
| Stdout, each normal run | 250 | `70b1d8dec62d68ed66e4a4688d81c4e98ed7d620356af9fc3ed478644ad74f0e` |
| Stderr, each normal run | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

For reproducibility, the in-memory PDF SHA-256 values were `25a78d7c80b0c48107fa254b8ee31177ccc3a181a3803bc81c0341fc46a3cc25` (Bugeaud, EMS), `c41466b77811293cb0cb8b929ea3de3d4b4db878bdbd45d7b78119814ed65642` (author) and `d6caa03fa7a17e162a5843c1152b2dd7b65bf3f5510b8c5fa56cec6c57812937` (Evertse–Ferretti, Annals). No source cache was created.
