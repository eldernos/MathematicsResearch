# Quadratic binary digit counts from positive self-convolution

**Paper proof (using `External input` Ridout 1957 and the `Finite certificate` below; revised after [`R1-A12-Opus`](r1-a12-quadratics-review-opus.md)).** Let $\alpha$ be a real quadratic irrational with primitive integral minimal polynomial of positive leading coefficient $A=2^r q$, where $q$ is odd. For $e\in\{0,1\}$, let $C_e(N;\alpha)$ count digit $e$ in the first $N$ fractional binary places of $\alpha$. On $\{1,\ldots,q\}$ use doubling modulo $q$ with $q$ representing zero. Define $\kappa(q)$ as $2/q$ times the smallest mean of a cycle in this permutation. Then

$$
\liminf_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}
>\sqrt{\frac{1103}{1000}\,\kappa(q)},\qquad
\limsup_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}
\ge \sqrt{\frac{4\kappa(q)}{\pi}} .
$$

The strict lower limit is greater than $\sqrt{1103/500}\simeq1.48526$ for both digits of every real quadratic algebraic integer, including $\sqrt2$ and $\varphi$, and whenever $A$ is a power of two (further sharpened to $\beta_2 > 110369/100000$ in [`W2-Exchange`](w2-exchange-quadratics-degree-d-astra.md)). The previous liminf bound was $\sqrt{2H}\simeq1.42774$, where $H=1+1/(4\pi(\pi+1))\simeq1.01921422$. These are square-root count bounds. They leave positive lower digit frequencies, and normality, open; **no benchmark status change follows** for `BC-01`–`BC-04` or any `BF` entry.

**Paper proof.** Let $\beta$ be the minimum squared mass of a positive finite measure on $[0,1]$ whose convolution square dominates Lebesgue measure on $[0,1]$. The finite rational certificate below yields

$$
\frac{1103}{1000}<\beta\le\frac4\pi .
$$

The minimum exists. A convergent sequence of finite algebraic optimization problems below characterizes it with an explicit error. An exact value, in particular equality with $4/\pi$, remains **Open** in this investigation. The Abel density attains the upper bound and is optimal among nonincreasing densities even when an atom at zero is allowed. An atom at zero strictly increases the mass within the family having convolution density exactly $1$ on $(0,1)$ and no other convolution measure inside that interval.

## S0.2. Reconstructing the interval estimate and the old constants

Write $x=\{\alpha\}$ and set $y=x$ for ones and $y=1-x$ for zeros. The bits complement because $x$ is irrational and $\sum_{j\ge1}2^{-j}=1$. Translation by an integer and reflection $X\mapsto 1-X$ preserve the leading coefficient and primitivity over $\mathbb Z$. Write the new equation as $Ay^2+By+C=0$. Set $y=\sum_{j\ge1}a_j2^{-j}$, $E=\{j:a_j=1\}$, $S(N)=|E\cap[1,N]|$ and

$$
r_j=\sum_{i=1}^{j-1}a_i a_{j-i},\qquad
V(v)=\sum_{j\le v}r_j,\qquad
T_k=\sum_{j>k}(Ar_j+Ba_j)2^{k-j}.
$$

Pairs are ordered and include the diagonal. Absolute convergence follows from $r_j\le j-1$, and $T_0=-C$, $T_k=2T_{k-1}-Ar_k-Ba_k$. These identities give integral $T_k$. For $k\notin E\cup 2E$, parity of the off-diagonal pairs gives $T_k\equiv 2T_{k-1}\pmod {2A}$. There are at most $2S(N)$ columns of $E\cup2E$ through $N$.

**External input.** For every $\delta>0$ Ridout's restricted-denominator theorem gives $|y-p/2^m|\ge 2^{-(1+\delta)m}$ for all sufficiently large $m$ and all odd $p$. Truncating after the $i$-th one at $s_i$ leaves an error less than $2^{1-s_{i+1}}$, and the numerator is odd. A fixed relative jump in $s_{i+1}/s_i$ infinitely often would violate the theorem, so $s_{i+1}/s_i\to1$. [Ridout (1957)](https://doi.org/10.1112/S0025579300001182) · [Bugeaud (2012), Theorem E.8](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf)

**Paper proof.** Fix an integer $m\ge0$ with $A2^m>2\max(-B,0)$. In a gap $[a,b)$ beginning at $a\in E$, choose $i\in E$ with $i\le b-a-m$. For $a\le k<a+i$ the pair $(a,i)$ contributes $A2^{k-a-i}$ or more, and the whole negative linear contribution has magnitude at most $2\max(-B,0)2^{k-b}$. Thus $T_k>0$ there. The endpoint $b=N+1$ is allowed for the last gap. Because $s_{i+1}/s_i\to1$, the largest eligible witness for a gap of length $d$ is $(1-o(1))d$ as $d\to\infty$. For each $\epsilon>0$ there is $D$ so the number of cuts not proved positive through $N$ is at most

$$
s_1 + D S(N) + \epsilon(N+1).
$$

The initial stretch costs $s_1$, each short gap costs at most $D$, and the long gaps have total length at most $N+1$. Along any sequence with $S(N)=o(N)$, the proportion of nonpositive cuts tends to zero, by taking the limit with $\epsilon$ fixed and then sending it to zero.

Call a cut good when $k\ge1$, $k\notin E\cup2E$ and $T_k>0$. In a run of good cuts, the congruence modulo $2A$ implies $2^{r+1}\mid T_k$ after $r+1$ steps. The divided residues then follow the doubling permutation modulo $q$. Positivity bounds the divided carry below by the corresponding representative in $\{1,\ldots,q\}$. A whole cycle therefore supplies at least $A\kappa(q)$ per cut on average. In any interval one may discard at most $r+q+1$ cuts per run to isolate whole cycles, with at most one more run than the number of bad cuts. The total loss is $o(N)$ uniformly in the endpoints on the sparse sequence.

With $B_+=\max(B,0)$, take $h=\lceil\log_2(A(N+2)+B_+)\rceil$. If $u<v-h$, sum $\max(T_k,0)$ over $u\le k<v-h$. For $u<j\le v$, column $j$ gets weight at most $1$. Columns $j\le u$ are absent, and the total beyond $v$ is bounded by $2^{-h}(A(v+2)+B_+)\le1$. Thus the sum is at most $A(V(v)-V(u))+B_+S(N)+1$. Together with the good-cut lower bound, and positivity of $V(v)-V(u)$ for short intervals, this gives

$$
V(v)-V(u)\ge\kappa(q)(v-u)-o(N)
\qquad(0\le u<v\le N,\quad S(N)=o(N)).
\tag{1}
$$

One error works for the whole scale, including intervals with floors in their endpoints. Along a sequence on which $V(N)/N$ is bounded, $V(N)\ge S(F)S(N-F)\ge S(F)(S(N)-F)$ for every fixed $F<N$. Letting $F\to\infty$ shows sparsity along that sequence. Hence $\liminf V(N)/N\ge\kappa(q)$ on the full sequence. The same argument need not give (1) at dense scales (the localization argument in [`W1-A2`](w1-a2-quadratics-words-deg-astra.md) removes this sparsity restriction for (1) at all scales).

For any sequence of scales with bounded $S(N)/\sqrt N$, set $\mu_N=N^{-1/2}\sum_{i\in E\cap[1,N]}\delta_{i/N}$. Pass to a weak limit $\mu$ on the compact interval, and put $\nu=\mu*\mu$. Product weak convergence follows by uniform approximation by finite sums $f(x)g(y)$ on $[0,1]^2$. To transfer (1), first use a closed interval $[a,b]\subset[0,1]$. By the closed-set bound for weak limits, $\nu([a,b])\ge\kappa(q)(b-a)$, using the finite mass on $(a,b]$ as a lower bound. Exhausting open intervals by closed subintervals then gives the same inequality on open intervals. Disjoint interval decompositions and regularity give $\nu\ge\kappa(q)\,dt|_{[0,1]}$. The mass of $\mu$ is the limit of $S(N)/\sqrt N$. Taking a sequence realizing a finite liminf proves $ \liminf S(N)/\sqrt N\ge\sqrt{\kappa(q)\beta}$. For an infinite liminf this conclusion holds directly.

For the Phase 50 Fourier argument let $\kappa=\kappa(q)$, $M=\mu([0,1])$, $\rho=\nu-\kappa\,dt|_{[0,1]}$ and $D=M^2-\kappa$. At $t=2\pi$ the centered transform $U(t)=\kappa\int_{-1}^0e^{itu}\,du$ vanishes and $U'(t)=\kappa/(2\pi)$. Put $F(t)=\int e^{it(x-1/2)}d\mu(x)$ and $R(t)=\int e^{it(z-1)}d\rho(z)$. The identity $F^2=U+R$ gives $|F(2\pi)|\le\sqrt D$, and $|F'|\le M/2$, $|R'|\le D$ on their compact supports. Differentiating therefore gives $s\le M\sqrt D+D$ for $s=\kappa/(2\pi)$. If $D<s$, square the rearranged inequality and cancel $D^2$ to get $D\ge s^2/(\kappa+2s)$. This is immediate if $D\ge s$. Thus $M^2\ge \kappa H$.

For the limsup let $\Lambda=\limsup S(N)/\sqrt N<\infty$, since the infinite case is immediate. Fix $\lambda>\Lambda$. Outside finitely many small $s_j$, $s_j\ge j^2/\lambda^2$. In $V(N)=\sum_{s_j\le N}S(N-s_j)$, use the eventual bound $S(N-s_j)\le\lambda\sqrt{N-s_j}$ except for a bounded number of terms where $N-s_j$ is small. The discarded terms total $O(\sqrt N)$. The other terms are bounded by the right-endpoint sum of the decreasing function $\lambda\sqrt{N-u^2/\lambda^2}$ on $[0,\lambda\sqrt N]$. Its integral is $\pi\lambda^2N/4$. Let $\lambda\downarrow\Lambda$ and use $\liminf V(N)/N\ge\kappa(q)$ to get $\Lambda\ge\sqrt{4\kappa(q)/\pi}$. This also reconstructs the $\alpha=1$ case of Dubickas's general ordered-pair inequality whenever $\Lambda$ is finite.

### Source comparison

- **External input, published.** Artūras Dubickas, *On the Size of a Restricted Sumset with Application to the Binary Expansion of $\sqrt d$*, *Applicable Analysis and Discrete Mathematics* **13** (2019), 346–360, DOI $\texttt{10.2298/AADM180720014D}$. I retrieved the version of record and checked Theorems 1 and 3 and equations (4), (24)–(30). His $U(A,N)$ and $V(A,N)$ are our counting function and ordered pair count. His exponent $\alpha$ in Theorem 1 is a growth exponent, unrelated to our algebraic number. At exponent 1, equation (4) gives $\omega_1^2\ge (4/\pi)\sigma_1$ for the two upper limits. Theorem 1's rounded power-sequence example makes that upper-limit inequality sharp. Theorem 3 concerns ones of $\sqrt d$ for square-free integer $d>1$. It gives the effective eventual bound $D(\sqrt d,N)>\sqrt{2N}-2$ and the limsup $\sqrt{8/\pi}$. If $2^p$ is the highest occupied place in $\sqrt d=\sum_{i\ge0}d_i2^{p-i}$, his set is $\{i+1:d_i=1\}$. He compares the count of $N$ significant places to $U(A,N)$ and the convolution columns $0,\ldots,N-1$ to $V(A,N+1)$. Removing the fixed integer part changes the digit counts by $O(1)$. [Published PDF](https://doiserbia.nb.rs/img/doi/1452-8630/2019/1452-86301900014D.pdf)
- Dubickas uses the positive integer tail $Q_R=2^{2p}\sum_{m\ge0}r(R+m)2^{-m}$, where here $r(j)=\sum_{i+\ell=j}d_i d_\ell$. It satisfies $Q_0=d$ and $Q_{R+1}=2Q_R-2^{2p+1}r(R)$. After the initial $2p+1$ steps, every tail is divisible by $2^{2p+1}$, and it is divisible by $2^{2p+2}$ unless the preceding coefficient is odd. The coefficient can be odd only at an occupied diagonal. The positive ordinary tails and the geometric truncation in (27)–(30) give $V(A,N+1)>2(N-\sqrt{3N})-1/2$ in the branch with at most $\sqrt{2N}$ ones, which suffices to prove his theorem. In that branch the same tail summation restricted to cuts in an interval provides the local estimate with loss $O(S(N)+\log N+1)$. More generally the proof works on any sparse subsequence. The shift and deletion of finitely many integer bits cost $O(S(N)+1)$ pairs and fixed endpoint offsets. This localized positive-case mechanism is implicit in his proof, and gives the interval lower bound in the square-root case without Ridout. The theorem as stated uses square-free $d$, and the positive square identity and parity proof also work for nonsquare integer $d$. For $\varphi-1=\frac12+\frac12\{\sqrt5\}$, one initial 1 precedes the fractional bits of $\sqrt5$, transferring the published ones constants. The signed gap step for zeros, the odd-denominator orbit constant, the use of interval domination for a strict liminf improvement, and the particular mixed-frequency bound below are outside the theorems and proofs checked in Dubickas. [Dubickas, Theorems 1 and 3](https://doiserbia.nb.rs/img/doi/1452-8630/2019/1452-86301900014D.pdf)
- **External input, published comparators.** Bailey–Borwein–Crandall–Pomerance (2004), Theorem 7.1, use digit-power carries. Bugeaud (2012), §8.3, counts nonzero digits, hence ones in base two. Theorem 8.5 gives the effective constant $1/\sqrt{6A}$ in degree two. The comment following it gives the eventual $(1-\epsilon)/\sqrt A$ bound by Ridout, for both orientations after reflection. Vandehey's 2017 preprint (Theorems 1.1–1.2 in arXiv v1; published as *Integers* **18** (2018), A30, Theorems 1 and 2) gives liminf $\sqrt2$ and limsup $2/\sqrt{2\sqrt2-1}$ as lower bounds for ones of $\sqrt2$. Remark 1 at the end of §7 indicates the $\sqrt{8/\pi}$ integral mechanism, proved by Dubickas for square-free radicands. Kaneko (2010), Theorem 1.1, concerns transitions and uses $r_p=\operatorname{ord}_p 2$ when an odd prime $p$ divides every nonconstant coefficient of the primitive polynomial and misses its constant. The hypothesis fails for monic polynomials. For $9X^2-2$ and $9X^2-3X-1$, $p=3$ and $r_p=2$. The degree-two constant from that theorem is $1/\sqrt6$ for transitions, apart from the arbitrarily small relative loss, and the implied per-digit constant is $1/(2\sqrt6)$ because changes alternate. The transition observable and the per-digit observable supply different information. [BBCP](https://www.numdam.org/item/JTNB_2004__16_3_487_0.pdf) · [Bugeaud, §8.3](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=195) · [Vandehey](https://math.colgate.edu/~integers/s30/s30.pdf) · [Kaneko](https://doi.org/10.1017/S1446788710001503)
- **External input, adjacent extremal results.** Moser (1960), Güntürk–Nathanson (2006) and Yu (2009, 2015) bound the range of a finite 2-basis. Yu's 2009 difference-kernel lemmas and the 2015 method, rederived in §6 of Alzahrani's 2016 thesis, already use $|\widehat{\mu*\mu}|=\widehat{\mu*\tilde\mu}$ and a Fourier defect budget. The proof below uses this published mechanism, admitting half-integer frequencies and an exact pointwise residual envelope. Yu's finite-basis hypothesis is a pointwise covering by sums of elements of a set. It does not follow from (1). Matolcsi–Vinuesa and Cloninger–Steinerberger bound the **supremum** of $f*f$ for compactly supported $f$. Barnard–Steinerberger give a bound on the **minimum of the autocorrelation** $f*\tilde f$, with $\tilde f(t)=f(-t)$. The latter kernel represents differences, and its Fourier transform is $|\widehat f|^2$, whereas the sum kernel has transform $(\widehat f)^2$. The constants of those problems do not directly apply to $\beta$. Schlage-Puchta's 2010 sumset paper concerns avoiding squarefree values for sets of positive density, so the hypotheses and observable differ from this thin-set problem. Konstantoulas's 2013 theorem concerns individual large representation counts when the complement of a sumset has small upper density. [Moser](https://doi.org/10.4064/aa-6-1-11-13) · [Güntürk–Nathanson](https://cims.nyu.edu/~gunturk/gunturk_nathanson.pdf) · [Yu 2009](https://doi.org/10.1090/S0002-9939-08-09430-6) · [Yu 2015](https://doi.org/10.1016/j.jnt.2015.04.007) · [Alzahrani, §6](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=kent1479595346428957&disposition=inline) · [Matolcsi–Vinuesa](https://arxiv.org/abs/0907.1379) · [Cloninger–Steinerberger](https://arxiv.org/abs/1403.7988) · [Barnard–Steinerberger](https://doi.org/10.1016/j.jnt.2019.07.001) · [Schlage-Puchta](https://www.impan.pl/shop/en/publication/transaction/download/product/83135) · [Konstantoulas](https://doi.org/10.4064/aa159-4-1)
- **2019–2026 search scope.** I searched the title, DOI, author and citing papers, the two radical digit bounds with binary ones, zeros, complements and liminf, and minimum autoconvolution, additive 2-bases and generalized difference bases. I checked the primary text for Dubickas's 2023 polynomial sumset paper, which studies gaps between represented integers, and the publicly available 2026 Xiang thesis abstract, which describes a reconstruction of $\sqrt2$ for ones. Bugeaud–Kaneko–Kim concern subword complexity and irrationality exponents. Kravitz's difference-set work and Tomar's 2026 lower bound $C_1 \ge 1.337$ for the first autocorrelation constant concern neighboring constants. Weltge–Zyhalko count finite additive 2-bases. Kruer–Kohlmeyer study exceptions to unique representation, discussed below. Note that the two Hexagon preprints carry `hexagon:` identifiers (`hexagon:2611.00395v1` and `hexagon:2611.00761v1`) that are **not** arXiv identifiers. The search located no matching stronger all-quadratic liminf theorem or exact value of $\beta$. This is a bounded search of web-indexed primary sources and citation trails, with gaps in full-text and forward-index coverage. Priority beyond it is undetermined. [Dubickas 2023](https://imar.ro/journals/Mathematical_Reports/Pdfs/2023/2/10.pdf) · [Xiang](https://www.hse.ru/en/edu/vkr/1162697110) · [Bugeaud–Kaneko–Kim](https://arxiv.org/abs/2510.17177) · [Kravitz](https://arxiv.org/abs/2004.06611) · [Tomar, Hexagon preprint hexagon:2611.00395v1](https://hexagonmath.org/pdf/2611.00395v1) · [Weltge–Zyhalko](https://arxiv.org/abs/2605.19449) · [Kruer–Kohlmeyer, Hexagon preprint hexagon:2611.00761v1](https://hexagonmath.org/pdf/2611.00761v1)

## A1–A2. A rational Fourier certificate

Normalize to $\kappa=1$ by dividing $\mu$ by $\sqrt\kappa$. Put $m=\mu([0,1])$, $\sigma=dt|_{[0,1]}$, $\nu=\mu*\mu$, $\rho=\nu-\sigma$, and $\delta=m^2-1$. Let $D=\mu*\widetilde\mu$ be the difference measure on $[-1,1]$, where $\widetilde\mu$ is reflection. For $f\in\mathbb R$,

$$
\int\cos(\pi f t)\,dD(t)
=\left|\int e^{i\pi f x}\,d\mu(x)\right|^2
=\left|\int e^{i\pi f t}\,d\nu(t)\right|.
\tag{2}
$$

In particular for nonzero even $f$ this is at most $\delta$, since $\sigma$ has zero transform there. At any frequency $f$, the right side bounds $\int\epsilon\cos(\pi[f(t-1/2)+h])\,d\nu(t)$ from above for any phase $h$ and sign $\epsilon$.

Choose nonnegative weights $p_f$ on nonzero even frequencies, nonnegative weights $w_j$ on arbitrary frequencies $f_j$, a constant $a$, and phases and signs $h_j,\epsilon_j$. Define

$$
\begin{aligned}
W(t)&=a+\sum_f p_f\cos(\pi f t)-\sum_j w_j\cos(\pi f_jt),\\
G(t)&=\sum_j w_j\epsilon_j\cos(\pi[f_j(t-1/2)+h_j]),\\
R(t)&=a+\sum_f p_f-G(t).
\end{aligned}
$$

If $W\ge0$ on $[-1,1]$ and $R\le L$ on $[0,2]$, integrating $W$ against $D$ and using (2) gives

$$
0\le \int W\,dD
\le a(1+\delta)+\delta\sum_f p_f-\int G\,d\nu
=a-\int_0^1G(t)\,dt+\int R\,d\rho.
$$

Thus $L\delta\ge \int_0^1G-a$. This dual uses the positivity of a difference measure coupled to the sum measure. In a single test approach $\iint w(x+y)d\mu(x)d\mu(y)\le Lm^2$ for all positive $\mu$, testing $\mu=\delta_{t/2}$ forces $w(t)\le L$ on $[0,1]$. That approach alone gives at most the ratio 1.

Use $a=135600$, $L=1000200$ and the following coefficients. Scaling every entry by the same positive number is immaterial.

| $f$ | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| $p_f$ | 304807 | 146944 | 82277 | 35120 | 12637 | 935 |

| $f_j$ | $h_j$ | $\epsilon_j$ | $w_j$ |
|---:|---:|---:|---:|
| $5/2$ | $-1/8$ | $-1$ | 124769 |
| $1$ | $0$ | $1$ | 271088 |
| $3$ | $0$ | $-1$ | 69336 |
| $9/2$ | $0$ | $1$ | 15154 |
| $5$ | $0$ | $1$ | 104154 |
| $3$ | $1/8$ | $-1$ | 50540 |
| $7$ | $1/8$ | $-1$ | 56954 |
| $9$ | $1/8$ | $1$ | 16808 |
| $19/2$ | $1/8$ | $1$ | 5199 |
| $11$ | $1/8$ | $-1$ | 4229 |

**Finite certificate.** The [verifier](../../scripts/phase51_a1_quadratics_extremal_sol.py) checks $W\ge0$, $L-R\ge0$, and $\int_0^1G-a>L(103/1000)$ by rational arithmetic. Here is the coverage argument for the finite checks.

1. Use Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and the alternating arctangent series. The identity follows by applying the tangent addition formula to $4\arctan(1/5)$, whose tangent is $120/119$. Subtracting $\arctan(1/239)$ gives tangent 1 and an angle in $(0,\pi/2)$. Truncations on either side give $P<\pi<P+10^{-15}$ for $P=3141592653589793/10^{15}$. Reduce each angle modulo $2\pi$ and reflect to approximate $\cos(\pi u)$ for $0\le u\le1/2$, allowing a sign. Approximate by $\sum_{k=0}^{10}(-1)^k(Pu)^{2k}/(2k)!$. The argument error is at most $10^{-15}/2$ and the alternating-series error is at most $2^{22}/22!$. Their sum is less than $10^{-14}$.
2. A cosine sum $Q(t)=b+\sum_i c_i\cos(\pi(f_it+h_i))$ has second derivative bounded in absolute value by $(P+10^{-15})^2\sum_i |c_i|f_i^2$. The gap between a $C^2$ function and the secant line on an interval of width $s$ is at most $s^2\|Q''\|_\infty/8$. Indeed, compare the gap and its negative with the constant-curvature function $\|Q''\|_\infty(x-u)(v-x)/2$, which vanishes at both endpoints. The checker verifies nonnegative node values for the approximations with the sum of both error allowances subtracted, using step $s=1/1024$ on $[0,1]$ for the even function $W$ and on $[0,2]$ for $L-R$.
3. The integral of a centered mode is $2\sin(\pi f_j/2)\cos(\pi h_j)/(\pi f_j)$. Apply the same cosine approximation to the signed sine and the cosine with certified positive lower bounds, and use the upper bound on $\pi$ in the denominator. The verifier checks the required strict rational inequality. The slack is fixed and independent of $\mu$, so the strict bound $1103/1000<\beta$ also follows directly from the certificate.

For a simpler first Lean target, the verifier also checks $m^2>10899/10000$ with integral harmonics only. Take $a_k$ in order from $k=0$ to $11$ to be

$$
(137180,264301,236451,195951,149755,104756,66280,37233,18024,7141,2090,345).
$$

Use the test $W(t)=\sum_{k=0}^{11}(-1)^k a_k\cos(k\pi t)$ and $G(t)=\sum_{k\ {\rm odd}}a_k\sin(k\pi t)$, with $L=\sum_{k\ {\rm even}}a_k+390330$. Positivity of $W$ follows by substitution $x=-\cos(\pi t)$ into $\sum a_k T_k(x)$, where $T_k$ is a Chebyshev polynomial of the first kind. To check the sine cap, put $Q(x)=\sum_{k\ {\rm odd}}a_k U_{k-1}(x)$, with $U_k$ of the second kind. The squared sine sum equals $(1-x^2)Q(x)^2$ at $x=\cos(\pi t)$. In each polynomial check the verifier covers $[-1,1]$ by dyadic intervals on which the Bernstein coefficients of the positivity polynomial are nonnegative. A polynomial with such coefficients is nonnegative there because the Bernstein basis is pointwise nonnegative. Conversion and dyadic subdivision are exact. The integral lower bound uses $2/(\pi k)$ at odd $k$ and $\pi<355/113$. It gives $m^2\ge 5633642896/5168950875>10899/10000$.

## A1. The upper witness, atom family, and convergent bounds

**Paper proof.** The measure $d\mu_0(t)=dt/\sqrt{\pi t}$ on $0<t\le1$ has mass $2/\sqrt\pi$. For $0<t<1$ its self-convolution density is $\pi^{-1}\int_0^t ds/\sqrt{s(t-s)}=1$ by $s=t\sin^2\theta$. This proves the upper bound $4/\pi$. An atom at zero is another way to obtain the required density near zero. The power singularity is therefore not forced by convolution domination. An optimizer exists by weak compactness on $[0,1]$, after restricting attention to masses at most $2/\sqrt\pi$. Convolution and the test against each continuous nonnegative function preserve domination under weak limits. Mass is continuous. An optimizer has no atom at $1$, because removing that atom affects the restriction of the convolution to $[0,1]$ only at the point $1$.

Consider first $a>0$ and impose $\mu_a*\mu_a=a^2\delta_0+dt$ on $[0,1]$. Solve on the half-line and restrict the positive solution. For $s>0$, its transform is $\widehat\mu_a(s)=\sqrt{a^2+1/s}$, where this hat denotes the Laplace transform. Define

$$
K_b(t)=\frac1\pi\int_0^t\frac{e^{-bu}}{\sqrt{u(t-u)}}\,du,\qquad
\widehat K_b(s)=\frac1{\sqrt{s(s+b)}}\qquad (b\ge0,\ t>0).
$$

The transform formula follows by convolving $t^{-1/2}/\sqrt\pi$ with $e^{-bt}t^{-1/2}/\sqrt\pi$. The identity

$$
\sqrt{a^2+1/s}-a=\frac1{2a}\int_0^1\frac{du}{\sqrt{s(s+u/a^2)}}
$$

therefore gives $\mu_a=a\delta_0+g_a(t)dt$, with $g_a(t)=(2a)^{-1}\int_0^1K_{u/a^2}(t)\,du$. The density is positive, bounded by $1/(2a)$, and tends to $1/(2a)$ at zero by the beta substitution. Laplace uniqueness gives the required convolution on the half-line. In fact $g_a$ together with the atom is unique locally for $a>0$. If two positive solutions with that atom agree in their convolution squares on $[0,1]$, set $h=\mu+\mu_a-2a\delta_0$ and $\eta=\mu-\mu_a$. The identity $2a\eta=-h*\eta$ holds on $[0,1]$. In total variation with weight $e^{-st}$ restricted to $[0,1]$, $\|h*\eta\|_s\le\|h\|_s\|\eta\|_s$. For sufficiently large $s$, $\|h\|_s<2a$ since $h$ has no atom at zero, so $\eta=0$.

For $a>0$, integration with respect to the parameter gives

$$
\frac{\sqrt{a^2+1/s}-s^{-1/2}}s
=\int_0^a\frac{dz}{\sqrt{s(s+1/z^2)}} .
$$

On inverting this identity for the cumulative masses, using Tonelli on the positive integrand,

$$
\mu_a([0,t])=\frac{2\sqrt t}{\sqrt\pi}+\int_0^a K_{1/z^2}(t)\,dz
>\frac{2\sqrt t}{\sqrt\pi}\quad(t>0).
$$

The equality holds for every $t>0$ by continuity of the cumulative functions there. This also proves strict monotonicity in $a$ in the equality family. The $a=0$ solution is the Abel density, and uniqueness on $[0,1)$ in that equality case follows from the local support form of the Titchmarsh convolution theorem applied to $(\mu-\mu_0)*(\mu+\mu_0)$. The positive factor has left support endpoint zero. The support theorem is an **External input** used only for this uniqueness statement. A free atom at $1$ in the $a=0$ equality case only increases the mass. General positive excess on $(0,1)$ is still allowed in the optimization defining $\beta$, and this parameter calculation gives no mass comparison for those competitors. [Titchmarsh convolution theorem](https://doi.org/10.1112/plms/s2-25.1.283)

**Paper proof, exact for nonincreasing densities.** Allow arbitrary positive excess on $[0,1]$ but suppose $\mu=a\delta_0+f(t)dt$ with $f$ nonincreasing on $(0,1)$. Then $\mu([0,t])\ge 2\sqrt{t/\pi}$ for all $0<t\le1$. To see this, extend $f$ and the Abel density by zero past $1$ and write $H=\mu+\mu_0=a\delta_0+g(t)dt$. The decreasing $g$ has a Stieltjes representation $g(t)=\int 1_{(0,u)}(t)\,\Pi(du)$ almost everywhere, where $\Pi\ge0$ on $(0,1]$ and $\int u\,\Pi(du)<\infty$. Thus $\psi(s)=s\widehat H(s)=as+\int(1-e^{-su})\,\Pi(du)$. The reciprocal $1/\psi$ is the Laplace transform of a positive measure $K$. For an elementary construction, truncate $\Pi$ to $\Pi_d=\Pi|_{[d,1]}$ of positive mass $\ell_d$. Let $E_d$ have transform $(as+\ell_d)^{-1}$, using the exponential density $a^{-1}e^{-\ell_d t/a}$ for $a>0$ and $\delta_0/\ell_d$ for $a=0$. The positive measure

$$
K_d=E_d*\sum_{j\ge0}(E_d*\Pi_d)^{*j}
$$

with zeroth power $\delta_0$ has transform $1/(as+\ell_d-\widehat\Pi_d(s))$. The series converges after Laplace weighting for every $s>0$, since the geometric ratio is less than 1. These transforms at $s=1$ are uniformly bounded for small $d$. Take a weak subsequential limit of the weighted measures $e^{-t}K_d(dt)$ on the one-point compactification of $[0,\infty)$. Remove any atom at infinity and undo the weight to obtain $K$. For every $s>1$ the test $e^{-(s-1)t}$ vanishes at infinity, yielding $\widehat K(s)=1/\psi(s)$ in that range.

Put $\tau=\mu*\mu-\mu_0*\mu_0$, a finite signed measure that is positive on $[0,1]$. By the product identity, $K*\tau$ has transform $(\widehat\mu-\widehat\mu_0)/s$ for $s>1$. This is the transform of $(\mu([0,t])-\mu_0([0,t]))dt$. Laplace uniqueness applied after exponential weighting makes the measures equal. In this form uniqueness follows by pushing the weighted finite measures forward under $t \mapsto e^{-t}$ and using polynomial approximation on $[0,1]$. As $K$ is positive with support in $[0,\infty)$, its convolution with $\tau$ is positive on $[0,1]$. The cumulative difference is continuous for $0<t\le1$, so it is nonnegative throughout. This proves the exact optimum $4/\pi$ for this class. Any improvement on the Abel upper witness must leave the class, for example by using a nonmonotone density or singular mass away from zero. The positive reciprocal is a generalized Sonine kernel; the construction above is self-contained and needs only a positive measure kernel, without extra regularity of that kernel (for related operator theory of Sonine kernels, see Dermitzakis, *Hardy-Space Multipliers for Integral Operators with Sonine Kernels*, *Integral Equations Operator Theory* **98** (2026), DOI `10.1007/s00020-026-02879-1`).

**Paper proof.** A finite algebraic approximation with a proved error is available. For $n\ge1$, use variables $x_0,\ldots,x_{n-1}\ge0$, minimize $m_n=\sum_i x_i$, and impose

$$
\sum_{a-1\le i+j\le b-1}x_i x_j\ \ge\ (b-a)/n
\quad (0\le a<b\le n,\ a,b\in\mathbb Z).
\tag{3}
$$

The minimum exists and $m_n\le\sqrt\beta$: bin an optimizer in intervals $[i/n,(i+1)/n)$, closing the final interval at $1$. If $x+y\in(a/n,b/n)$, its bin indices obey $a-1\le i+j\le b-1$. Conversely an optimizer of (3) placed on the grid $i/n$ gives an atomic measure $\eta$ with $(\eta*\eta)((u,v))\ge v-u-2/n$ for every $0\le u<v\le1$. Take $a=\lfloor nu\rfloor+2$, $b=\lceil nv\rceil$ when $a<b$, so each qualifying bin sum lies in $(u,v)$. For $a\ge b$ the claimed lower bound is nonpositive.

For $2/n<h<1/2$, convolve $\eta$ with the probability density uniform on $[0,h]$. Its square then has a density on $[2h,1]$ bounded below by $1-2/(nh)$: the kernel of the two uniform thickenings is a tent of area 1 and height $1/h$. Each positive superlevel set is an open interval inside $[0,1]$ on the original sum axis, so layer cake gives the stated error. Multiply the thickened measure by $(1-2/(nh))^{-1/2}$, truncate to $[0,1]$, and add the Abel density on $(0,2h]$. Its square covers the remaining interval, and the cross terms are positive. This gives

$$
m_n\ \le\ \sqrt{\beta}\ \le\
\frac{m_n}{\sqrt{1-2/(nh)}}+2\sqrt{2h/\pi}.
$$

For instance $h=n^{-2/3}$ for $n>8$ gives an $O(n^{-1/3})$ error. Each finite optimum is algebraic by real quantifier elimination. Rational meshes also approximate it from above by rounding every coordinate upward. Thus $\beta=\lim_n m_n^2$ with a convergent two-sided approximation scheme (certifiable in principle via real quantifier elimination; no finite $m_n$ is computed in this lane). A coarse unconstrained local optimization, or a grid using an inequivalent single-column constraint, does not determine $\beta$. The Phase 50 review's values near $1.24$ belong to a finite atomic test. They do not supply a continuous witness below $4/\pi$.

## A2. Discrete sets with the same interval hypothesis

**Paper proof.** There is no difference in optimal constants between the continuous problem and unrestricted finite subsets $E_N\subset[1,N]$ satisfying the uniform interval estimate (1) with $\kappa=1$, allowing an $o(N)$ error. The weak-limit argument gives one direction. For the converse, fix any feasible $\mu$, split $[0,1]$ into $J=\lfloor N^{1/4}\rfloor$ bins as above, and place $\lfloor\sqrt N\,\mu(I)\rfloor$ distinct positions $i/N$ in each bin $I$. Each bin has $N/J+O(1)$ available positions, which suffices as $\mu$ is fixed. The mass error is at most $J/\sqrt N$; the error for a continuous test is bounded by that error times the sup norm and by $\mu([0,1])$ times the modulus of continuity at $1/J$. Hence the resulting measures converge weakly to $\mu$, and their pair measures converge to $\mu*\mu$.

Uniformity in the interval estimate follows by fixing a mesh of width $1/L$. For each of finitely many intervals on the mesh the open-set bound gives mass at least its length minus an error tending to zero. Every interval $(u/N,v/N]$ contains an open interval with mesh endpoints missing at most $2/L$ length, or is itself no longer than $2/L$. Let $L\to\infty$ after $N$, obtaining a single $o(N)$ error. This works for limit measures with atoms. Applying it to an optimizer gives the exact same $\beta$ for the finite-set relaxation. Scaling the target from 1 to $\kappa>0$ multiplies $|E_N|^2/N$ by $\kappa$ in the limiting statement. Pointwise additive-basis coverage, nesting across scales and actual quadratic carry constraints are extra assumptions.

## A3. Cross-scale and carry constraints

**Paper proof.** Put $M=\liminf S(N)/\sqrt N$ and $\Lambda=\limsup S(N)/\sqrt N$. If $\Lambda<\infty$, every weak limit $\mu$ along a sequence realizing $M$ satisfies

$$
 M\sqrt t\ \le\ \mu([0,t])\ \le\ \min(M,\Lambda\sqrt t)
\qquad (0\le t\le1).
\tag{4}
$$

For $0<t<1$ where the limiting cumulative function is continuous, apply the eventual lower and upper bounds on $S(\lfloor tN\rfloor)/\sqrt{\lfloor tN\rfloor}$. Right continuity and continuity of $\sqrt t$ extend the inequalities to all $t$, with total mass $M$ at $1$. In particular no atom at zero survives. If only the final values along a liminf subsequence are bounded, the upper envelope in (4) does not follow. For $c\in(0,1)$ the scale $cN$ measure is, up to the floor in the endpoint, $c^{-1/2}$ times the pushforward of the $[0,c]$ restriction of $\mu_N$ by $t\mapsto t/c$. Weak convergence transfers that identity at continuity points $c$. The envelope relative to the actual mass $M$ holds when the normalized counts converge, or when such an envelope is independently given along the relevant scales.

There is a numerical relation between the two limits beyond the separate bounds. Let $b=M/\Lambda$. For the right side of (4) mark the mass coordinate by $s\in[0,b]$, with Lebesgue measure of density $\Lambda$, and send $s$ to $s^2$. This has cumulative function $\min(M,\Lambda\sqrt t)$. The quantile of $\mu$ is pointwise at least its quantile. It follows that

$$
\kappa(q)\le \nu([0,1])
\le \Lambda^2\,\operatorname{area}\{(s,t)\in[0,b]^2:s^2+t^2\le1\}
\le \pi\Lambda^2/4.
\tag{5}
$$

For $b<1$ the omitted part of the quarter disk has positive area. If $\Lambda=\sqrt{4\kappa(q)/\pi}$, (5) forces $M=\Lambda$. More generally if $S(N)/\sqrt N\to c$, all limits have cumulative function $c\sqrt t$ and density $c/(2\sqrt t)$. Their convolution on $(0,1)$ is $\pi c^2/4$. Hence convergence to a finite value forces $c\ge\sqrt{4\kappa(q)/\pi}$. This bound is sharp under the convolution and scaling conditions alone, even for a single infinite set. For any $c\ge\sqrt{4\kappa/\pi}$, choose $s_j=\lceil (j/c)^2\rceil$ for all sufficiently large $j$ to ensure distinct positions. Then $S(N)=c\sqrt N+O(1)$ and $V(N)=\pi c^2N/4+O(\sqrt N)$. For the last estimate compare lattice unit squares with the quarter disk of radius $c\sqrt N$. The boundary layer, the rounding of positions, and the deletion of finitely many initial indices cost $O(\sqrt N)$ pairs. Subtraction gives a uniform interval error $O(\sqrt N)$. This set supplies nested square-root scale measures and allows $S(N)=O(\sqrt N)$ within these constraints.

**Paper proof.** The two orientations' carries satisfy an exact dependency. For the complement use $a'_j=1-a_j$, $B'=-2A-B$ and $C'=A+B+C$. Since $r'_j=j-1-2S(j-1)+r_j$, summation gives

$$
T'_k-T_k=A(k-1-2S(k))-B
\tag{6}
$$

for every binary sequence, whether or not it represents a quadratic. Indeed $\sum_{j>k}(j-3)2^{k-j}=k-1$ and $\sum_{j>k}S(j-1)2^{k-j}=S(k)+\sum_{j>k}a_j2^{k-j}$, so the nonintegral digit-tail terms cancel. The initial conditions also match $T'_0=-C'$ whenever $T_0=-C$. In the sparse orientation $S(N)=O(\sqrt N)$, the complement has count $N-O(\sqrt N)$ and (6) shifts its carry by $Ak-O(\sqrt k)-B-A$. Joint integrality and the recurrence in the two orientations express the same condition. In particular, having one sparse orientation is consistent with the exact identity $S_0(N)+S_1(N)=N$.

There is a further necessary microscopic consequence of equality in the monic upper-limit bound. Suppose $A=1$ and $\Lambda=\sqrt{8/\pi}$. Equation (5) gives convergence and $V(N)=2N+o(N)$. Choose $h=\lceil\log_2(N+2+|B|)\rceil$. The upper bound on the sum of positive tails through $N-h-1$ is $2N+o(N)$. All but $o(N)$ cuts in that range are good and have $T_k\ge2$. Thus $T_k=2$ for all but $o(N)$ cuts, since each larger good tail increases the sum by at least 1 and the omitted endpoint strip has $O(\log N)$ cuts. At the consecutive good cuts where $T_{k-1}=T_k=2$, the recursion gives $r_k=2$. The diagonal columns are $o(N)$, so almost every integer, in the density-one sense, has exactly one unordered two-summand representation from $E$. Moreover $\sum_{k\le N}|r_k-2|=o(N)$ because the mass of the negative deviations is bounded by twice the number of exceptional columns and the signed sum is $o(N)$. Kruer–Kohlmeyer's Hexagon preprint (`hexagon:2611.00761v1`, Theorem 1.1) bounds the number of exceptions below by $\sqrt N/12000$ for $N\ge2\cdot10^{24}$, which is compatible with $o(N)$. A square-root-count upper envelope gives no contradiction with this theorem. [Kruer–Kohlmeyer, Hexagon preprint hexagon:2611.00761v1](https://hexagonmath.org/pdf/2611.00761v1)

At the same equality threshold the occupied positions are asymptotically uniform in every fixed residue system. For a nontrivial $m$-th root of unity $\zeta$ and $\lambda>0$, put $z=\zeta e^{-\lambda/N}$. The squared generating series $F(z)^2=\sum_{k\ge1} r_kz^k$ differs from $2z/(1-z)$ by $o(N)$, since summation by parts with $\sum_{k\le u}|r_k-2|=o(u)$ gives $\sum_k |r_k-2|e^{-\lambda k/N}=o(N)$. The main term $2z/(1-z)$ stays bounded. Hence $N^{-1/2}F(z)\to0$. Finite Fourier inversion modulo $m$ shows that the Laplace transform at every $\lambda>0$ of the empirical measure restricted to any residue is $1/m$ times the transform of the full measure, up to $o(1)$. Along each subsequence, local weak limits exist and passage to Laplace transforms follows from the uniform $O(\sqrt t+1)$ bound on mass in $[0,t]$. Laplace uniqueness and the already known full Abel limit give $S_r(N)/\sqrt N\to\sqrt{8/\pi}/m$ in every class $r\bmod m$. This rigidity is conditional on the saturation of the limsup bound.

A thin discrete model illustrates the scope of the local carry test. Let $P$ be the set of nonnegative integers supported on even binary positions, and $E=(P\cup2P)\setminus\{0\}$. For any integer $n\ge1$, the digits on even and odd places split $n$ uniquely as $p+2q$ with $p,q\in P$. Unless $n\in E$, both are positive and this supplies exactly two ordered cross pairs. Within $P+P$ the base-4 digits are in $\{0,1,2\}$, so the possible same-side sums up to $N$ number $O(N^{\log_4 3})$, and the same holds for $2P+2P$. Thus $S(N)=O(\sqrt N)$, the monic interval inequality holds with a uniform $O(\sqrt N)$ lower error, and $r_k=2$ except on $o(N)$ columns. The carry value $2$ solves the monic recurrence with these true coefficients throughout every consecutive run outside the exceptional columns and $E\cup2E$, with the incoming value for the run set to $2$. The model does not certify integer series tails or the specified initial condition across exceptional columns. It also need not have $V(N)=2N+o(N)$, since rare same-side sums may have large multiplicities. Thus neither the model nor the near-equality implication settles whether one of the actual quadratic orientations can have $S(N)=O(\sqrt N)$. Exact tail integrality for every cut with the specified initial carry amounts to the quadratic equation. A stronger arithmetic conclusion would require new restrictions on its compatible excursions, beyond the already shared complementary recursion and the interval estimate.

## Evidence and Wave III handoff

- **GF-461 metadata from this audit.** The Dubickas journal is *Applicable Analysis and Discrete Mathematics*. The decimal for the exact Phase 50 formula is $H\simeq1.01921422$. Including the zero residue as representative $q$ makes the doubling-cycle definition uniform at $q=1$ and gives $\kappa(1)=2$. For $q>1$ the zero cycle has strictly larger mean than each nonzero cycle, so omitting it there gives the same minimum.
- **Kernel-verified, existing Phase 50 scope.** The repository lists the tail identity, parity, ordered-pair quarter-circle comparison and the conditional zero-count specializations $\sqrt2,\varphi$ under $\texttt{RidoutDyadic}$. The declarations include $\texttt{quadraticTail_eq_carry}$, $\texttt{quadraticCarry_parity}$, $\texttt{binaryPairs_pi_over_four}$, $\texttt{binaryOnes_sqrt_eight_pi_of_pairs}$, $\texttt{sqrt_two_binary_zeros_of_dyadic}$, and $\texttt{golden_ratio_binary_zeros_of_dyadic}$. I inspected their statements and the registry at base revision $\texttt{e1c35de9375dceb15171bb92bacfbbf40539c2d4}$. [Lean file](../../NormalityChecker/ClassicalDigitBounds.lean) · [GF-461 registry](../../docs/registry/GF.toml) · [Phase 50 Lean proof note](../phase50/w2-lean-classical-bounds-sol.md)
- **Lean-supported paper proof, existing Phase 50 scope.** The earlier specializations use the kernel-verified steps with the **External input** of Ridout. The **Conditional** Lean statements assume the dyadic approximation property explicitly. The general signed interval theorem and Fourier improvement are paper proofs. The supplied Phase 50 reports support that provenance. Cross-model review is not independent human peer review. [Phase 50 first proof](../phase50/w1-b-quadratics-astra.md) · [General quadratic proof](../phase50/w2-b-quadratics-general-astra.md) · [Sonnet review](../phase50/r-b-quadratics-review-sonnet.md) · [Opus review](../phase50/r2-b-quadratics-general-review-opus.md)
- **Paper proof and Finite certificate, this lane.** The transfer, Fourier identities, interpolation error and compactness are proved in the text. The script checks only rational inequalities, the finite complement test and the finite split-bit illustration. For Lean, first prove (2) for a finite nonnegative atomic measure by the product rule for finite sums. The lower bound from (1) then needs only a continuous test of the sum measure: retain equal masses in fine bins as in Phase 50, or approximate the test directly by lower step functions. The degree-11 certificate admits an entirely polynomial arithmetic replay via Bernstein subdivisions. The stronger mixed-frequency version uses the same finite Fourier algebra and the explicit rational Taylor and interpolation margins. The only source dependency for the digit consequence is the dyadic Ridout statement; the exact rational lower inequality itself is independent of arithmetic approximation.
- **Finite certificate receipt.** On Windows, Python 3.13.13 exited zero with empty stderr under both flags, $\texttt{python -B}$ and $\texttt{python -B -O}$. Both stdout streams contain 329 bytes, SHA-256 $\texttt{eab2701430146c51546e21a3abfc461fbbc3e8079b13e6b39b7ed0937e0c81d2}$. The checker SHA-256 is $\texttt{68416d175bde9d1e7d8625cdfbc1e4a191ed68ee5f05d75ae49035089edfe5ff}$. Syntax inspection found zero assertions, float or complex literals, or calls to their constructors. Every division in the verifier has a rational operand. The verifier checks 8 and 14 Bernstein cells in its two polynomial covers, 1025 and 2049 mixed-frequency nodes with an interval interpolation guarantee, 9216 complement identities, and the split-bit model on 4096 integer columns.
- **Open.** Sharp evaluation of $\beta$, a feasible witness strictly below $4/\pi$ or proof of its optimality, and exclusion of $S(N)=O(\sqrt N)$ for actual quadratic digits remain open here. The two-sided approximation (3) gives a way to tighten the bounds for the unrestricted problem. A proof of Abel optimality using the convolution inverse would need to justify positivity beyond the nonincreasing class. For the carry question, a quantitative bound on the contribution of exceptional columns beyond (6) and beyond the square-root exceptional-set estimate would be needed for the near-equality route.
