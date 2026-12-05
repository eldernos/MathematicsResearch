# Binary zeros of the square root of two and the golden ratio

**Paper proof.** For each $\alpha\in\{\sqrt2,\varphi\}$, where $\varphi=(1+\sqrt5)/2$, let $A$ be the positions of zeros after the binary point, starting at 1. Write $S(N)=\#(A\cap[1,N])$ and $V(N)=\#\{(i,j)\in A^2:i+j\le N\}$, counting ordered pairs, including the diagonal. Then

$$
\liminf_{N\to\infty}\frac{V(N)}{N}\ge2,\qquad
\liminf_{N\to\infty}\frac{S(N)}{\sqrt N}\ge\sqrt2,\qquad
\limsup_{N\to\infty}\frac{S(N)}{\sqrt N}\ge\sqrt{8/\pi}.
$$

**External input.** Ridout (1957) supplies the dyadic approximation theorem used below. The convolution estimate has an elementary proof in this note. The separate adjacent-pair application uses Bugeaud–Evertse (2008), Theorem 3.1. The estimate holds on the full sequence for the first two lower limits. The last estimate means that every constant strictly below $\sqrt{8/\pi}$ works infinitely often. These are lower bounds. The exact limits and even positive lower digit frequencies remain open. No effective threshold for the zero estimates is obtained here.

## Published bounds and their observables

* **Ones.** Vandehey, arXiv:1711.01722v1 (2017), Theorems 1.1 and 1.2, published as *Integers* 18 (2018), A30, Theorems 1 and 2, gives the liminf lower bound $\sqrt2$ and the limsup lower bound $2/\sqrt{2\sqrt2-1}$ for ones of $\sqrt2$. He suggests the larger limsup constant. Dubickas, *Appl. Anal. Discrete Math.* **13** (2019), 346–360, Theorem 3, proves it for square-free integers $d>1$. In his indexing the count of ones among the first $N$ significant binary digits of $\sqrt d$ exceeds $\sqrt{2N}-2$ for all sufficiently large $N$ and the normalized limsup is at least $\sqrt{8/\pi}$. The integer bits account for a fixed offset. The fractional bits of $\varphi$ are a single 1 followed by the fractional bits of $\sqrt5$, since $\varphi=1+1/2+\{\sqrt5\}/2$. This transfers both asymptotic constants to its ones. [Vandehey preprint](https://arxiv.org/pdf/1711.01722v1) · [Published Vandehey paper](https://math.colgate.edu/~integers/s30/s30.pdf) · [Dubickas, Theorems 1 and 3 and equations (4), (24), (29)](https://doiserbia.nb.rs/img/doi/1452-8630/2019/1452-86301900014D.pdf)
* **Zeros.** The ones of $y=2-\alpha$ are exactly the zeros of $\alpha$. BBCP, *JTNB* **16** (2004), 487–518, Theorem 7.1 gives the eventual constant $(1-\epsilon)(2A_2)^{-1/2}$ on the $\sqrt N$ scale for any fixed $\epsilon>0$ (one may take $0<\epsilon<1$). Their binary normalization places the positive number in $(1,2)$ by a dyadic shift. Here $2y$ for $\sqrt2$ and $4y$ for $\varphi$ are algebraic integers, so $A_2=1$. Rivoal, *J. Aust. Math. Soc.* **85** (2008), 95–111, Corollary 2(i), gives leading constant 1 in the monic sign class $a_0<0,\ a_j\ge0$ for $j>0$. Neither complement has this sign pattern. Both conjugates of each complement are positive, also ruling out Corollary 2(ii)'s increasing equation $P(t)=a+b/Q(t)$ with positive polynomial coefficients on the positive axis. Rivoal points to the stronger Ridout argument for general polynomials on p. 97. Bugeaud explicitly states it after Theorem 8.5 of *Distribution Modulo One and Diophantine Approximation* (2012), p. 177. It gives liminf **at least 1** for both complements, hence the same lower bound for their limsups. The minimal polynomial of $1+y$ is monic. The numbered Theorem 8.5 itself supplies an effective but smaller constant $1/\sqrt6$. [BBCP](https://www.numdam.org/item/JTNB_2004__16_3_487_0.pdf) · [Rivoal](https://doi.org/10.1017/S1446788708000591) · [Bugeaud, §8.3](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=195)
* **Transitions.** Bugeaud–Evertse, *Acta Arith.* **133** (2008), Theorem 3.1, counts changes from position $k$ to $k+1$, $1\le k\le n$. For degree two the bound is $c_1(\log n)^{3/2}/\sqrt{\log\log n\,\log 12}$ for all sufficiently large $n$, with effective positive absolute $c_1$ and effective threshold depending on the number and base. Each of 01 and 10 occurs at least $(T-1)/2$ times when there are $T$ changes. Kaneko's *J. Aust. Math. Soc.* **89** (2010), Theorem 1.1, gives a power bound when an odd prime divides every nonconstant coefficient of the primitive minimal polynomial and misses the constant. His 2012 *Unif. Distrib. Theory* Theorems 2.1 and 2.2 distinguish changes from the sum of 00 and 11 counts and impose divisor hypotheses. Both require divisibility of the leading coefficient by a nontrivial divisor. Our monic polynomials fail this test. In particular, the worked example for $1/\sqrt5$ concerns a different binary expansion from $\sqrt5$. [Bugeaud–Evertse](https://doi.org/10.4064/aa133-3-3) · [Kaneko 2010](https://doi.org/10.1017/S1446788710001503) · [Kaneko 2012, §§1–2](https://www.math.tsukuba.ac.jp/~kanekoha/b-aryexpansion%28revised%29.pdf)
* **Complexity and ternary digits.** Adamczewski–Bugeaud (2007), Theorem 1, gives $p(n)/n\to\infty$ for the number of distinct factors of length $n$ anywhere in the base-$b$ expansion of any algebraic irrational. Bugeaud–Evertse Theorem 2.1 gives $\limsup p(n)/(n(\log n)^\eta)=\infty$ for every $\eta<1/11$. Stephan's November 2026 preprint v1, Theorem A, states the same with $\eta<1/2$; its proof is not an input here. All these observables permit omission of a named ternary digit. Infinite occurrence of ternary 1 in either prescribed number remains open. Gilson's September 2026 correction v3, §1, withdraws the earlier claimed exit and separation bounds. The corrected Proposition 5.1 is a norm-form reduction for sufficiently deep transitions. [Adamczewski–Bugeaud](https://annals.math.princeton.edu/2007/165-2/p04) · [Bugeaud–Evertse](https://doi.org/10.4064/aa133-3-3) · [Stephan v1](https://arxiv.org/pdf/2611.16536v1) · [Gilson v3](https://arxiv.org/pdf/2601.11799v3)

The comparison is with primary theorem statements checked on 2026-12-05. Searches included binary zeros, complements, restricted sumsets, counts of nonzero digits, and digit changes, plus the references of Dubickas and Kaneko. The 2026 HSE thesis abstract describes a reconstruction for positive coefficients and does not state the complement result. To our knowledge, the improvement over the general bound identified here comes from applying square-coefficient parity in the sign-indefinite complement equation. BBCP and Bugeaud already use the gap-witness argument. We make no priority claim for their combination. The published Vandehey paper and Dubickas's Theorem 3 concern ones, and neither theorem statement settles the complement question. [Xiang, thesis abstract](https://www.hse.ru/en/edu/vkr/1162697110)

## Remark on the finite complement identity

The series proof in the next section is independent of this identity.

Put $x=\alpha-1$, so $x^2+cx=1$ with $c=2$ for $\sqrt2$ and $c=1$ for $\varphi$. For $Q=2^n,\ H=\lfloor Qx\rfloor,\ M=Q-H$, put $K=Q^2-H^2-cQH$. If $t=Qx-H$, then

$$
K=t\big(\sqrt{c^2+4}\,Q-t\big)=(c+2)QM-cQ^2-M^2,\qquad 0<K<\sqrt{c^2+4}\,Q .
$$

The deficit of the complement square is precisely the original $K$. For $0<H<Q$, reduction by the exact power of two in $H$ gives $v_2(K)=2v_2(H)$. The zero count is the binary weight of **$M-1$**. Adding one to this word changes its weight by one minus the number of its trailing ones. For $c=2,\ n\ge1$, integer division gives

$$
\left\lfloor\frac{M^2}{4Q}\right\rfloor=M-1-Q/2.
$$

Since $M-1=\lfloor Q(2-\sqrt2)\rfloor\ge Q/2$, the quotient has weight exactly $S(n)-1$. This high-part identity alone demands just $S(n)-1$ set bits. Bounding the square's weight by $s_2(M)(s_2(M)+1)/2$ supplies no lower estimate proportional to $n$ for the pair count. For $c=1$, multiplication by $3Q$ itself involves addition. The proof below gets a linear demand by summing over cuts.

## Proof of the zero-count theorem

Write $y=1-x=\sum_{i\ge1}a_i2^{-i}$, so $a_i=1$ exactly on $A$. Then $y^2-Ly+c=0$ with $L=c+2\in\{3,4\}$. Put $r_j=\sum_{i=1}^{j-1}a_i a_{j-i}$, and for each $k\ge0$ define

$$
T_k=\sum_{j>k}(r_j-La_j)2^{k-j}.
$$

Absolute convergence follows from $r_j\le j$. The polynomial identity gives $T_0=-c$ and $T_k=2T_{k-1}-r_k+La_k$. In particular $T_k$ is an integer. Pairing the two orders of each off-diagonal representation shows $r_k$ is odd only at $k=2i$ with $i\in A$. Thus all $T_k$ for $1\le k\le N$ are even except at most $2S(N)$ of them. Positivity requires a separate argument because the linear coefficient is negative.

**Lemma 1 (gap positivity).** Suppose $a\in A$, $b>a$, and there is no member of $A$ in $(a,b)$; $b$ need not belong to $A$. If $i\in A$ and $i\le b-a-4$, then $T_k>0$ for every $a\le k<a+i$. Indeed, $r_{a+i}\ge1$, including the case $i=a$. Its weighted contribution is at least $2^{k-a-i}\ge16\cdot 2^{k-b}$. The magnitude of the entire negative contribution past $k$ is at most $L\sum_{j\ge b}2^{k-j}=2L\,2^{k-b}$. This proves strict positivity throughout the indicated interval.

**Lemma 2 (coverage).** For a fixed real algebraic irrational $y$ and $\delta>0$, only finitely many pairs $(p,m)$ with $m\ge1$ and $p$ odd satisfy $|y-p/2^m|<2^{-(1+\delta)m}$. This is Ridout's theorem for reduced denominators supported on $\{2\}$, since $|2^m|_2=2^{-m}$. [Ridout (1957)](https://doi.org/10.1112/S0025579300001182) · [Dyadic specialization, inequality (2.5)](https://www.numdam.org/item/10.5802/acirm.10.pdf#page=4)

Enumerate $A$ as $s_1<s_2<\cdots$. Truncation after $s_h$ has odd numerator and error less than $2^{1-s_{h+1}}$. If $s_{h+1}\ge(1+2\delta)s_h$ infinitely often, those errors eventually violate the displayed approximation bound. Hence $s_{h+1}/s_h\to1$. For $s_m=\max(A\cap[1,d-4])$ one has $s_m\le d-4<s_{m+1}$. Here $m\to\infty$ as $d\to\infty$, so $s_m/d\to1$. For fixed $y$ and $0<\epsilon<1$ there is one $D=D(y,\epsilon)$ such that every integer $d\ge D$ admits a witness $i\ge(1-\epsilon)d$. Partition $[s_1,N+1)$ at the members of $A$, using $N+1$ as an artificial final endpoint. The gap lemma leaves at most $\epsilon(N+1)+D S(N)+s_1$ indices uncovered in $[0,N]$. Hence along **any sequence** where $S(N)=o(N)$, only $o(N)$ indices fail positivity, by first fixing $\epsilon$ and then sending it to zero. Parity makes $T_k\ge2$ at all but $o(N)$ indices along this sequence. [Ridout (1957)](https://doi.org/10.1112/S0025579300001182) · [Bugeaud, Theorem E.8 and §8.1](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf)

**Lemma 3 (upper bound on the sum of positive tails).** Set $h=\lceil\log_2(N+2)\rceil$. Sum the positive parts of $T_k$ over $0\le k<N-h$. Dropping negative coefficients bounds each positive part above by the nonnegative square tail. A coefficient $r_j$ with $j\le N$ receives total geometric weight at most 1. For $j>N$, summing the weights first over $k$ bounds the total tail by $2^{-h}\sum_{j>N}j2^{N-j}=2^{-h}(N+2)\le1$. Thus

$$
\sum_{0\le k<N-h}\max(T_k,0)\le V(N)+1.
$$

**Lemma 4 (removing sparsity).** Lemma 2, the at most $2S(N)$ exceptional parities and Lemma 3 give, for $N$ large,
$$
V(N)\ge 2\bigl(N-h-\epsilon(N+1)-(D+2)S(N)-s_1\bigr)-1.
$$
The cut $0$ already belongs to the uncovered initial segment. On a sequence with $S(N)=o(N)$, divide by $N$, take the lower limit with $\epsilon$ fixed, and then let $\epsilon\downarrow0$. This gives $\liminf V(N)/N\ge2$ there. For the general case, consider any sequence on which $V(N)/N$ is bounded by $B$. For each fixed $F$ with $S(F)>0$, pairs with first coordinate at most $F$ show $V(N)\ge S(F)S(N-F)\ge S(F)(S(N)-F)$ for $N>F$. Hence $\limsup S(N)/N\le B/S(F)$ on the sequence. Irrationality gives $S(F)\to\infty$, proving sparsity there. This proves the asserted global lower limit for $V(N)/N$.

**Lemma 5 (ordered-pair convolution).** Write $\Lambda=\limsup S(N)/\sqrt N$. If $\Lambda$ is infinite the limsup conclusion holds. Otherwise choose $\lambda>\Lambda$. There is $t_0$ such that $S(t)\le\lambda\sqrt t$ for all real $t\ge t_0$ (extend $S$ by the floor). In $V(N)=\sum_{s_m\le N} S(N-s_m)$ the terms with $s_m<t_0$ total $O(\sqrt N)$, and the terms with $0\le N-s_m<t_0$ total $O(1)$, since the positions are distinct integers. For the others, $m=S(s_m)\le\lambda\sqrt{s_m}$, giving
$$
V(N)\le O(\sqrt N)+\sum_{1\le m\le\lambda\sqrt N}\lambda\sqrt{N-m^2/\lambda^2}
\le O(\sqrt N)+\int_0^{\lambda\sqrt N}\lambda\sqrt{N-u^2/\lambda^2}\,du .
$$
The right-endpoint sum lies below the integral because the integrand decreases. Substitution $u=\lambda\sqrt N\,v$ gives $\pi\lambda^2N/4$ by the area of the unit quarter disk. Letting $\lambda\downarrow\Lambda$ proves $\limsup V(N)/N\le\pi\Lambda^2/4$. Lemma 4 now gives $\Lambda\ge\sqrt{8/\pi}$, while $S(N)^2\ge V(N)$ gives the claimed lower limit. All pairs are ordered and the diagonal is included.

## An interval estimate for square products of one bits

**Paper proof.** Now let $a_i$ denote bits of $x$, $r_j$ their ordered square coefficients, and let $T_k=\sum_{j>k}(r_j+ca_j)2^{k-j}$. The identity $x^2+cx=1$ gives $T_0=1$, positive integral tails at every cut, and $T_k\bmod2=(r_k+ca_k)\bmod2$ for $k\ge1$. For integers $1\le u<v$ put $h=\lceil\log_2(v+2+c)\rceil$ and suppose $u<v-h$. Let $E$ count the $u\le k<v-h$ where $r_k+ca_k$ is odd; it can be read directly from bit $a_{k/2}$ at even $k$ and $ca_k$, by taking their sum modulo two. Then

$$
\sum_{u<j\le v}r_j\ \ge\ 2(v-h-u)-E-1-c\sum_{u<j\le v}a_j .
$$

Indeed the sum of the tails for $u\le k<v-h$ is at least $2(v-h-u)-E$. Columns $j\le u$ contribute nothing. Those through $v$ have total weight at most 1 per column, and those beyond $v$ contribute at most $2^{-h}(v+2+c)\le1$, as above. This gives a local constraint on sums of **indices** of one bits. It allows either summand to precede $u$ and counts coincident sums with multiplicity. A further use of interval estimates improves the global liminf for both digits in the [general quadratic proof](w2-b-quadratics-general-astra.md). A square-root count of transitions remains open here.

There is also an elementary quantitative consequence for equal adjacent pairs. Write $a_i$ for the bits of $x$ again. The coefficients of $3x-a_1$ at $2^{-i}$ are $a_i+a_{i+1}$. Each incoming carry is 0 or 1, since this coefficient string is not eventually all 2. A coefficient 1 transmits the incoming carry unchanged. Thus if $a_i\ne a_{i+1}$ and $a_{i+1}\ne a_{i+2}$, the binary digits of $3x$ at $i,i+1$ agree. Each change in the first $N-1$ fractional bits of $3x$ touches an equal pair among the first $N$ bits of $x$, and each such pair accounts for at most two changes. Applying Bugeaud–Evertse Theorem 3.1 to $\{3x\}$ gives an eventual lower bound of order $(\log N)^{3/2}/\sqrt{\log\log N}$ on $C_{00}(N)+C_{11}(N)$. Selecting one prescribed member of this sum remains open. The previously known ground-return congruences concern common divisors of selected defects. Their bounds do not control the total number of these transitions. [Phase 33 return argument](../phase33/pi-quadratics.md)

## Ternary avoidance and the finite-modulus obstruction

**Paper proof.** At depth $n$ take $Q=3^n,\ H=\lfloor Qx\rfloor,\ K=Q^2-H^2-cQH$, and $U=(H+1)^2+cQ(H+1)-Q^2$. For the actual digit $j$, replace $(Q,H)$ by $(3Q,3H+j)$. Then

$$
K'=9K-3(2H+cQ)j-j^2,\qquad U'=2(3H+j)+3cQ+1-K'.
$$

The exact archimedean branch test is $K'>0,\ U'>0$. Strict monotonicity of $h^2+c(3Q)h$ for $h\ge0$ makes this branch unique. For $n\ge1$, $K\equiv-H^2,\ U\equiv(H+1)^2\pmod3$. A current digit 1 is equivalent to both defects being units modulo 3. A step with $j=0$ gives $K'=9K$, and a step with $j=2$ gives $U'=9U$. For example, a run of $\ell$ zeros starting after depth $n$ forces $3^\ell K_n<\sqrt{c^2+4}\,3^n$ by the upper bound on the final defect. These restrictions bound individual constant runs. Avoidance of 1 also allows unlimited switches between 0 and 2.

For every modulus $m\ge1$, every genuine seed at any depth, and every prescribed infinite word over $\{0,2\}$, there is a path with exactly those labels in the reduction of the polynomial recurrence modulo $m$. This follows by updating $Q,H$ modulo $m$ and taking the polynomial value for $K$ and $U$; substitution proves each edge. For a periodic word of period $p$, attach its phase modulo $p$ to the residue state. The update is deterministic on at most $p m^2$ states because $K,U$ are functions of $Q,H$. It therefore reaches a cycle. The mixed word $0202\ldots$ works for every modulus, including any simultaneous finite family by taking their lcm. Even the compatible reductions modulo all $3^e$ exist for the same formal integer path. On that path $H/Q$ tends to a rational for a periodic continuation, whereas satisfying the actual real branch inequalities at every depth forces $H/Q\to x$. This separates formal congruence compatibility from archimedean admissibility. Finite-modulus cycles obstruct elimination using this recurrence by congruences alone. Infinitely many actual occurrences of 1 remain unproved.

There is an explicit bound on how long an actual orbit can follow one of these cycles. Suppose the $t$ digits after depth $n$ agree with a periodic word of period $p\ge1$ (the last period may be incomplete). Then

$$
3^t<(c+2)3^n(3^p-1)^2.
$$

Indeed, continue the period forever to obtain a rational $z\in[0,1]$ with denominator dividing $D=3^n(3^p-1)$. The common digits give $|z-x|<3^{-n-t}$, including the constant endpoint words. The nonzero integer $D^2(z^2+cz-1)$ has absolute value at least one, whereas $|z^2+cz-1|=|z-x|(z+x+c)\le(c+2)|z-x|$. Combining the inequalities gives the claim. For fixed $p$, Ridout even gives $t=o(n)$ uniformly over these matches as $n\to\infty$: the reduced denominator is supported on the fixed primes dividing $3(3^p-1)$, and $t\ge\epsilon n$ would yield approximation exponent $1+\epsilon/2$ for large $n$. Finitely many reduced fractions cannot approximate $x$ to errors tending to zero. This bound on periodic segments leaves the possibility of an aperiodic avoiding tail open.

## Finite certificate and reproduction

**Finite certificate.** For each signed equation, an additional 512 bits enclose the series tail at every checked cut around a unique integer, which is compared with the recursion. A seeded finite-support test exercises every admissible witness for both linear coefficients on each of 256 sets, including final gaps.

Run the [integer checker](../../scripts/phase50_b_quadratics_astra.py) with Python using flags `-B` and `-B -O`. For each constant it checks the binary and ternary prefix brackets and norm recurrences at every depth from 1 through 1024. It computes the ordered square coefficients by enumeration and independently by squaring an integer whose bits are spaced far enough apart to prevent carries between coefficients. It checks every eligible interval ending by 1024, the complement gap witnesses and positive-tail upper estimates, the implication for equal adjacent pairs, all observed ternary periodic matches for periods 1 through 8, and mixed ternary cycles from a genuine depth-7 seed for every modulus from 1 through 128.

* For $\sqrt2$ the first 1024 fractional binary bits have 522 zeros, 502 ones and 515 changes. The ternary prefix contains 317 ones. Gap witnesses certify positivity at 40 binary cuts.
* For $\varphi$ the corresponding counts are 497, 527, 476, 347 and 49.

The seeded finite-support test checked 3072 witness triples. Windows (Python 3.13.13) and Hail (Python 3.14.4, script streamed on standard input) each returned exit 0 with empty stderr in both modes. All four stdout streams were byte-identical, 206 bytes, SHA-256 `de4868b34a527e0eee107cf25858e1bea7330a4f18b7221c82b46a72b7f56830`. Script SHA-256 `f3126f4a85324122215ddc37ae896337c6c319759867d5d163f45ce70285cbf2`. Syntax-tree inspection found zero assertions, float literals or true divisions.

Cross-provider AI review is not independent human peer review. The paper proof has no Lean kernel verification.
