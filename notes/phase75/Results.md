# Normal subsums of the logarithm series at iterated-logarithm cost

This note proves three theorems about the positive odd-index series for $\log 2$. They are the **common selector** (one thin set of terms whose removal makes every listed real number normal in every base divisible by three), the **unequal coefficients** (one partition of $\log 2$ into two positive parts $U,V$ such that $cU+dV$ is normal for every rational $c\ne d$) and the **converse** (a computable real for which every normalizing set must be at least as large as the iterated logarithm, up to an additive constant). None of these proves normality of $\log 2$ itself, and none changes a benchmark.

| Result | Evidence | Where |
| --- | --- | --- |
| [Theorem A](#3-theorem-a-the-common-selector). Common selector with at most $L(X)$ terms through every $X$. | **Kernel-verified** (existence). Effective version: **Paper proof**. | [NormalityChecker.Phase75Normal.all_words](../../NormalityChecker/Phase75Normal.lean) |
| [Theorem B](#4-theorem-b-unequal-coefficients). Every unequal rational form of one partition of $\log 2$ is normal. | **Kernel-verified** | [NormalityChecker.Phase75Normal.complementary](../../NormalityChecker/Phase75Normal.lean), [NormalityChecker.Phase75Diagonal.exact_split](../../NormalityChecker/Phase75Diagonal.lean) |
| [Proposition B′](#41-the-diagonal-modes-and-the-original-logarithm). Joint uniformity of $(b^nU,b^nV)$ is equivalent to normality of $\log 2$. | **Kernel-verified** (Fourier form) | [NormalityChecker.Phase75Diagonal.joint_iff](../../NormalityChecker/Phase75Diagonal.lean) |
| [Theorem C](#5-theorem-c-the-converse). A computable real forcing $d_D(X)\ge L(X)-C_D$ for every set $D$ for which $x_*-U(D)$ is simply normal in base three. | **Paper proof** | this note |
| [Section 6](#6-further-statements-with-published-proofs). Oscillation, rates, moving reference law. | **Paper proof** | public preprint |

**Public version.** Christopher Anderson, *Normal subsums of the logarithm series at iterated-logarithm cost*, version 1.4, 15 December 2026, [preprint](https://www.alphaxiv.org/abs/2612.normal-subsums-logarithm). Its Section 16 states which parts are kernel-verified. The proofs below follow its argument and the formal development, with the shell inequality $M\ge p^{16R}>m_u+m_v$ used in the form the formal proof needs.

**Formal modules.** The theorems rest on [Phase75Gram](../../NormalityChecker/Phase75Gram.lean) (second-moment and selection combinatorics), [Phase75Cancel](../../NormalityChecker/Phase75Cancel.lean) (pairwise cancellation), [Phase75Bridge](../../NormalityChecker/Phase75Bridge.lean) (the selection and the count), [Phase75Normal](../../NormalityChecker/Phase75Normal.lean) and [Phase75Diagonal](../../NormalityChecker/Phase75Diagonal.lean). The module [Phase75Product](../../NormalityChecker/Phase75Product.lean) concerns signed sine products and plays no role here. The kernel statements are existence statements. They do not assert that the set $D$ is computable. No independent human peer review of these arguments has taken place.

## 1. Conventions

For odd $m\ge1$ put $a_m=2/(m3^m)$. For a set $D$ of odd positive integers put

$$
U(D)=\sum_{m\in D}a_m,\qquad d_D(X)=\#\{m\in D:m\le X\}.
$$

Integrating the geometric series for $2/(1-t^2)$ from $0$ to $1/3$ gives $\ell:=\log 2=\sum_{m\ \mathrm{odd}}a_m$. All $a_m$ are positive rationals, so every $U(D)$ converges absolutely and rearrangement is harmless. Let $T_0=1$, $T_{j+1}=2^{T_j}$, and $L(X)=\min\{j\ge0:X\le T_j\}$ for $X\ge1$. For example $T_4=65536<10^{100}<2^{65536}=T_5$, so $L(10^{100})=5$. A term can change infinitely many digits; the count $d_D$ counts indices, not digits.

Write $e(t)=\exp(2\pi it)$ and $\{y\}$ for the fractional part. In base $b\ge2$ the digit $n+1$ of $y$ is $\lfloor b\{b^ny\}\rfloor$. A real $y$ is **normal** in base $b$ if every word of length $r\ge1$ has limiting frequency $b^{-r}$ among the starting positions $0,\dots,N-1$, counting overlapping occurrences. It is **simply normal** if this holds for $r=1$.

**Weyl criterion (classical input).** $y$ is normal in base $b$ if and only if, for every nonzero integer $h$,

$$
\frac1N\sum_{n=0}^{N-1}e(hb^ny)\ \longrightarrow\ 0\qquad(N\to\infty).
\tag{W}
$$

This is the equidistribution criterion of Weyl applied to the orbit $\{b^ny\}$, together with the equivalence between normality and equidistribution of that orbit (a word of length $r$ occurs at position $n$ exactly when $\{b^ny\}$ lies in an interval of length $b^{-r}$). The library proves the directions used here, in the form of Fourier-to-words and words-to-Fourier bridges. Conjugation shows that (W) for $h>0$ suffices.

**Lemma 1 (tails).** For every integer $K\ge1$ the sum of $a_m$ over odd $m\ge K$ is at most $3^{1-K}$.

*Proof.* $a_m\le 2\cdot3^{-m}$ and $\sum_{m\ge K}2\cdot3^{-m}=3^{1-K}$. $\square$

**Lemma 2 (rational operations).** Let $b\ge2$.

1. If $y$ is normal in base $b$ and $r\in\mathbb Q$, then $y+r$ is normal.
2. If $y$ is normal and $m\ne0$ is an integer, then $my$ is normal.
3. If $my$ is normal for some integer $m\ne0$, then $y$ is normal.

Consequently, for every rational $\lambda\ne0$, $\lambda y$ is normal if and only if $y$ is.

*Proof.* (2) The average in (W) for $my$ at frequency $h$ is the average for $y$ at frequency $hm\ne0$.

(1) and (3) use one device. Let $Z$ be a positive integer and fix $h\ne0$. Among the residues $b^s\bmod Z$ some residue is taken for infinitely many $s$, so for every $H$ there are $H$ distinct exponents $s_1,\dots,s_H$ with equal residue, and then $b^{s_i}\ne b^{s_k}$ for $i\ne k$. Write $z_n=e(hb^ny')$ for a suitable $y'$ below. Then

$$
z_{n+s}\overline{z_{n+t}}=e\bigl(h(b^s-b^t)b^ny'\bigr).
$$

For (1) take $y'=y+r$ and $Z$ a denominator of $r$. Then $(b^s-b^t)r\in\mathbb Z$, so $z_{n+s}\overline{z_{n+t}}=e(h(b^s-b^t)b^ny)$, whose averages tend to $0$ by (W) for $y$ at the nonzero frequency $h(b^s-b^t)$. For (3) take $y'=y$ and $Z=|m|$. Then $h(b^s-b^t)/m$ is a nonzero integer and $z_{n+s}\overline{z_{n+t}}=e\bigl(\tfrac{h(b^s-b^t)}{m}b^n(my)\bigr)$, whose averages tend to $0$ by (W) for $my$.

In both cases expanding the square gives

$$
\frac1N\sum_{n<N}\Bigl|\frac1H\sum_{i=1}^Hz_{n+s_i}\Bigr|^2\longrightarrow\frac1H .
$$

Shifting a bounded sequence by a fixed amount changes its Cesàro mean by $o(1)$, so the mean of $z_n$ differs from the mean of $\frac1H\sum_iz_{n+s_i}$ by $o(1)$. Cauchy–Schwarz bounds the upper limit of $|\frac1N\sum_nz_n|$ by $H^{-1/2}$. Since $H$ is arbitrary the limit is $0$. In (1) this is (W) for $y+r$. In (3) it is (W) for $y$. The last sentence follows from (2) and (3) applied to the numerator and denominator of $\lambda$. $\square$

In particular, deleting or adding finitely many terms $a_m$ (rational numbers) never changes normality. A normalization of $\log 2$ after any finite deletion would therefore settle $\log 2$ itself.

## 2. The three theorems

**Theorem A (common selector).** Let $(x_i)_{i\ge1}$ be any sequence of real numbers. There is a set $D$ of odd positive integers with $D\ne\varnothing$, $1\notin D$ and

$$
d_D(X)\le L(X)\qquad\text{for every real }X\ge1,
$$

such that for every $i$ and every integer $b\ge3$ divisible by $3$ the number $x_i-U(D)$ is normal in base $b$.

**Theorem B (unequal coefficients).** There is a set $D$ of odd positive integers with $d_D(X)\le L(X)$ for all $X\ge1$ such that, with $U=U(D)$ and $V=\ell-U$ (the sum over the complementary odd indices), we have $U>0$, $V>0$, $U+V=\log2$, and for every integer $b\ge3$ divisible by $3$ and all rationals $c\ne d$,

$$
cU+dV\ \text{ is normal in base } b .
$$

**Theorem C (converse).** There is a computable real $x_*$ such that for every set $D$ of odd positive integers: if $x_*-U(D)$ is simply normal in base $3$, then there is a finite $C_D$ with $d_D(X)\ge L(X)-C_D$ for all sufficiently large $X$.

The quantifier order matters. In Theorem A the list $(x_i)$ comes first and $D$ second. No fixed $D$ works for all inputs, since the input $x=U(D)$ defeats $D$. In Theorem C, $x_*$ comes first and $D$ is arbitrary, including noncomputable sets, but the additive constant depends on $D$. Theorem C gives no lower bound for the particular input $\log 2$. Theorem B makes no normality assertion for equal coefficients, in particular for $U+V=\log 2$.

## 3. Theorem A, the common selector

**Evidence.** Kernel-verified as [`NormalityChecker.Phase75Normal.all_words`](../../NormalityChecker/Phase75Normal.lean). The proof below is the argument formalized in [Phase75Gram](../../NormalityChecker/Phase75Gram.lean), [Phase75Cancel](../../NormalityChecker/Phase75Cancel.lean) and [Phase75Bridge](../../NormalityChecker/Phase75Bridge.lean). The Lean statement is an existence statement relative to a list indexed from zero (a shift of the indexing used here); the computability of $D$ for a uniformly computable list is a separate paper argument (Section 3.8).

The idea: choose one index per stage. At each stage compare any two candidate terms on the same range of cuts. All background terms are common to both, and the factors $3^m$ cancel, so only an arithmetic difference survives. That difference has a large prime power in its denominator, which gives an exact period and an almost complete cancellation. A second-moment bound over all candidates then says that most candidates are good for each fixed background.

### 3.1 Candidates

Let $R_1=32$ and $R_{j+1}=2^{R_j}$. At stage $j$ put $R=R_j$ and let $p$ be the largest prime with $p\le R$. Then $31\le p\le R$ and $p$ is nondecreasing in $j$. The stage-$j$ candidate set is

$$
\mathcal U_j=\{u=1+6p(p-1)t:\ t\in\mathbb Z,\ t\ge0,\ u\le p^{2R}\},\qquad m_u=p^{8R}u .
$$

The chosen index at stage $j$ is $m_u$ for one $u\in\mathcal U_j$. Each $u$ is odd, prime to $6p$ and congruent to $1$ modulo $p-1$, and $m_u$ is odd. Let $B=|\mathcal U_j|$. Since $\lfloor x\rfloor+1\ge x$,

$$
B\ \ge\ \frac{p^{2R}-1}{6p(p-1)}\ \ge\ \frac{p^{2R-2}}6,\qquad p^{8R}\le m_u\le p^{10R}.
\tag{3.1}
$$

(The second inequality is equivalent to $p^{2R-1}\ge1$.) Since $p$ does not decrease and $8\cdot2^R>10R$, the index ranges of consecutive stages are disjoint and increasing. By induction $R_j\ge T_j$ and $m_u>R_j\ge T_j$. Hence if $d$ indices are chosen at stages $1,\dots,d$ and all are at most $X$, then $X>T_d$, so $L(X)>d$. Therefore a set containing exactly one index from each of the stages $1,2,\dots$ satisfies $d_D(X)\le L(X)$, and stage $1$ contributes an index above $T_1$, so $1\notin D$.

### 3.2 Tests

Stage $j$ handles the dyadic blocks $[M,2M)$ of cuts $n$ with

$$
M=2^k,\qquad 16R^2\le k<16\,(2^R)^2 .
$$

Since $R_{j+1}=2^{R_j}$, the stages tile all $k\ge16R_1^2$. Let $Q=2^{16\cdot4^R}$, so $2M\le Q$. A **test** is a tuple $(k,b,h,i,r)$ with $k$ as above, $b$ an integer with $3\mid b$ and $3\le b<p$, integers $1\le h\le R$, $1\le i\le R$ and $1\le r\le R$. There are fewer than $16\cdot4^R$ values of $k$ and at most $R^4$ values of the rest, so

$$
\#\text{tests at stage }j\ \le\ 16\cdot4^R\cdot R^4 .
$$

For a test put $J=\lfloor rM/R\rfloor\le M$. Because $\log_2p\le R$ we have $M\ge p^{16R}$, so $M>m_u+m_v$ for all candidates.

For a real $W$ (a background) and $u\in\mathcal U_j$ define the **test value**

$$
\tau(u)=\Bigl|\frac1M\sum_{n=M}^{M+J-1}e\bigl(hb^n(x_i-W-a_{m_u})\bigr)\Bigr| .
$$

This is $|\langle f,v_u\rangle|$ for the inner product $\langle f,g\rangle=\frac1M\sum_{n=M}^{M+J-1}f(n)\overline{g(n)}$, with $f(n)=e(hb^n(x_i-W))$ and $v_u(n)=e(hb^na_{m_u})$. Both $f$ and $v_u$ have modulus one, and $f$ does not depend on $u$.

### 3.3 Pairwise cancellation

**Lemma 3 (denominator).** Fix a stage, a test and distinct $u,v\in\mathcal U_j$. Write $hb^M(a_{m_u}-a_{m_v})=A/q$ in lowest terms with $q>0$. Then

$$
q=p^aw,\qquad 5R<a\le8R,\qquad w\mid uv,\quad w\le p^{4R},\quad \gcd(w,bp)=1 .
$$

*Proof.* Take $u<v$. Using $m_u=p^{8R}u$ and $m_v=p^{8R}v$,

$$
hb^M(a_{m_u}-a_{m_v})=\frac{2hb^M\bigl(v3^{m_v}-u3^{m_u}\bigr)}{p^{8R}\,uv\,3^{m_u+m_v}} .
$$

Since $u\equiv v\equiv1\pmod{p-1}$ and $m_v-m_u=p^{8R}(v-u)$, the exponent difference $m_v-m_u$ is divisible by $(p-1)p^{8R-1}=\varphi(p^{8R})$. Hence $3^{m_v}\equiv3^{m_u}\pmod{p^{8R}}$ and

$$
v3^{m_v}-u3^{m_u}\equiv3^{m_u}(v-u)\pmod{p^{8R}} .
$$

As $0<v-u<p^{2R}$, the valuation $v_p(v-u)$ is below $2R$, hence the bracket has $p$-adic valuation $v_p(v-u)$. Since $p\nmid2\cdot3\cdot b$ ($b<p$) and $h\le R<p^R$ gives $v_p(h)<R$, the numerator has valuation $v_p(h)+v_p(v-u)$. The denominator has valuation exactly $8R$, because $u,v\equiv1\pmod p$. So the reduced denominator has $p$-valuation $a=8R-v_p(h)-v_p(v-u)>5R$ and $a\le 8R$.

The factor $3^{m_u+m_v}$ divides $b^M$, since $3\mid b$ and $M>m_u+m_v$, and $3\nmid uv$. For a prime $\lambda\mid b$ other than $3$, the exponent of $\lambda$ in $uv$ is at most $\log_2(uv)\le4R\log_2p<M$, so $b^M$ cancels it completely. The remaining denominator is $p^a$ times a divisor $w$ of $uv$ with $\gcd(w,bp)=1$ and $w\le uv\le p^{4R}$. $\square$

**Lemma 4 (period).** In the situation of Lemma 3, for every integer $J$ with $0\le J\le M$,

$$
\Bigl|\sum_{s=0}^{J-1}e\bigl(Ab^s/q\bigr)\Bigr|\le p^{12R},
\qquad\text{hence}\qquad
\bigl|\langle v_u,v_v\rangle_J\bigr|\le p^{-4R},
$$

where $\langle\cdot,\cdot\rangle_J$ is the inner product on the segment $[M,M+J)$ normalized by $M$.

*Proof.* The summand at $n=M+s$ is $e(hb^{M+s}(a_{m_u}-a_{m_v}))=e(Ab^s/q)$.

Let $d$ be the order of $b$ modulo $p$ (so $d\mid p-1$) and $e=v_p(b^d-1)\ge1$. Since $b<p$, $b^d-1<p^d$, so $e<d<p\le R$. For odd $p$ the lifting-the-exponent lemma gives $v_p(b^{dk}-1)=e+v_p(k)$, so the order of $b$ modulo $p^a$ is $dp^{a-e}$ and $a-e>4R$. Let $P=\mathrm{lcm}(dp^{a-e},\operatorname{ord}_wb)$ be the order of $b$ modulo $q$, with $\operatorname{ord}_1b=1$. Then $P\le p^{a-e+1}w\le p^aw\le p^{12R}$. Since $\operatorname{ord}_wb\le w\le p^{4R}<p^{a-e}$, we have $v_p(\operatorname{ord}_wb)\le4R<a-e$, so $v_p(P)=a-e$ exactly.

Consider $z=b^{P/p}$. The number $P/p$ is divisible by $\operatorname{ord}_wb$ (because $v_p(\operatorname{ord}_wb)\le a-e-1=v_p(P/p)$ and the other prime factors of $P$ are untouched) and by $dp^{a-1-e}$, which is the order of $b$ modulo $p^{a-1}$ (note $a-1\ge e$). Hence $z\equiv1\pmod w$ and $z\equiv1\pmod{p^{a-1}}$. But $v_p(P/p)=a-e-1<a-e$, so $z\not\equiv1\pmod{p^a}$. Therefore $z=1+cq/p$ with $p\nmid c$. Because $a\ge2$, $q$ divides $(q/p)^2$, so $z^r\equiv1+rcq/p\pmod q$ for every $r\ge0$ and

$$
\sum_{r=0}^{p-1}e\Bigl(\frac{Ab^{s+rP/p}}q\Bigr)=e\Bigl(\frac{Ab^s}q\Bigr)\sum_{r=0}^{p-1}e\Bigl(\frac{rcAb^s}p\Bigr)=0 ,
$$

because $p\nmid cAb^s$ ($A$ is prime to $q$, $p\mid q$, and $p\nmid b$). The groups $\{s+rP/p:0\le r<p\}$, $0\le s<P/p$, partition a full period of length $P$. So complete periods contribute $0$, and a segment of length $J\le M$ differs from a union of complete periods by fewer than $P\le p^{12R}$ terms. Dividing by $M\ge p^{16R}$ gives the inner-product bound. $\square$

The formal counterpart is `NormalityChecker.Phase75Cancel.menu_pair` and `NormalityChecker.Phase75Cancel.dyadic_pair`. The formal proof works with the unreduced denominator and a cofactor step (`cofactor_step`), which also covers composite $b$ sharing primes with $uv$.

### 3.4 Second moment

**Lemma 5.** Fix a stage and a test, and let $f$ be any function on $[M,M+J)$ with $|f|\le1$. Then

$$
\frac1B\sum_{u\in\mathcal U_j}\bigl|\langle f,v_u\rangle\bigr|^2\ \le\ B^{-1}+p^{-4R}\ \le\ 175\cdot25^{-R}.
$$

*Proof.* Let $c_u=\langle f,v_u\rangle$ and $S=\sum_u|c_u|^2$. By Lemma 4 the Gram matrix of the $v_u$ has diagonal entries at most $1$ and off-diagonal entries of modulus at most $p^{-4R}$. Hence, using $(\sum|c_u|)^2\le B\sum|c_u|^2$,

$$
\Bigl\|\sum_uc_uv_u\Bigr\|^2\le\bigl(1+(B-1)p^{-4R}\bigr)S .
$$

Also $S=\langle f,\sum_uc_uv_u\rangle\le\|f\|\,\|\sum_uc_uv_u\|\le\sqrt{(1+(B-1)p^{-4R})S}$, so $S\le1+(B-1)p^{-4R}$ (trivially if $S=0$). Divide by $B$. By (3.1), $B^{-1}\le6p^{2-2R}$ and $p^{-4R}\le p^{2-2R}$, so the bound is at most $7p^{2-2R}\le7\cdot25^{1-R}=175\cdot25^{-R}$ because $p\ge5$. $\square$

(Formal: `NormalityChecker.Phase75Gram.synthesis`, `gram`, `partial_shell`, `mean_bound`.)

**Corollary 6 (few bad candidates).** For fixed $f$ as above, the proportion of $u\in\mathcal U_j$ with $|\langle f,v_u\rangle|>1/R$ is at most $175R^2\,25^{-R}$ (Markov). Over all tests at stage $j$, for a fixed background and any frozen choices, the proportion of $u$ failing at least one test is at most

$$
\delta_R:=16\cdot4^R\cdot R^4\cdot175R^2\,25^{-R}=2800\,R^6\Bigl(\frac4{25}\Bigr)^R<\frac1{16}\qquad(R\ge32).
$$

Indeed $\delta_{32}<2^{-22}$ (a direct computation gives $\delta_{32}\approx10^{-13}$) and $\delta_{R+1}/\delta_R\le(33/32)^6\cdot\frac4{25}<\frac12$ for $R\ge32$. (Formal: `NormalityChecker.Phase75Gram.budget`.)

### 3.5 Choosing a path with one stage of lookahead

Fix choices $u_1,\dots,u_{j-1}$ at earlier stages and a candidate $y\in\mathcal U_{j+1}$ for the next stage. Put $W=\sum_{s<j}a_{m_{u_s}}+a_{m_y}$. Call the history $(u_1,\dots,u_{j-1},u,y)$ **bad at stage $j$** if some stage-$j$ test, computed with this $W$ and $u_j=u$, has $\tau(u)>1/R_j$. By Corollary 6, for every fixed $(u_1,\dots,u_{j-1},y)$ at most $\delta_{R_j}B_j$ values of $u$ make the history bad. There is no union over $y$. For fixed earlier choices and $u$ let $\rho_j(u)$ be the proportion of $y\in\mathcal U_{j+1}$ making the history bad. Averaging over $u$ and exchanging the order of summation gives

$$
\frac1{B_j}\sum_{u}\rho_j(u)\le\delta_{R_j}<\frac1{16},
$$

so at most a quarter of the $u$ have $\rho_j(u)>1/4$.

Choose $u_1,u_2,\dots$ successively: given $u_1,\dots,u_{j-1}$, let $u_j$ be the least element of $\mathcal U_j$ with (a) the history $(u_1,\dots,u_{j-1},u_j)$ is not bad at stage $j-1$ (vacuous for $j=1$) and (b) $\rho_j(u_j)\le1/4$. By (b) at the previous step at most a quarter of the candidates violate (a), and by the averaging at most a quarter violate (b), so $u_j$ exists. By construction every stage-$j$ test passes with the truncated sum through stage $j+1$:

$$
\tau\le\frac1{R_j}\qquad\text{for every test at stage }j .
\tag{3.2}
$$

Let $D=\{m_{u_j}:j\ge1\}$. (Formal: `NormalityChecker.Phase75Gram.heavy_small`, `pick_spec`, `selection`, and `NormalityChecker.Phase75Bridge.simultaneous_selection`.)

### 3.6 Restoring all terms

The terms of stages $j+2,j+3,\dots$ are missing from (3.2). Every such index is at least $K=5^{8\cdot2^{2^R}}$, and $\log_2K>8\cdot2^{2^R}\ge256\cdot4^R>2\log_2Q$ (using $2^R\ge2R+5$). By Lemma 1 their total contribution $T$ satisfies $0\le T\le3^{1-K}$. For $b<p\le R$, $h\le R$ and $n<2M\le Q$, $|e(hb^nT)-1|\le2\pi R\,R^{Q}\,3^{1-K}<\frac1{4R}$, because $K\ge Q^2$. Therefore every normalized sum in (3.2) changes by less than $1/(4R)$ when the missing terms are restored, and with $x_i-U(D)$ in place of the truncated phase,

$$
\Bigl|\frac1M\sum_{n=M}^{M+J-1}e\bigl(hb^n(x_i-U(D))\bigr)\Bigr|\le\frac5{4R_j}
$$

for every grid length $J=\lfloor rM/R\rfloor$. For an arbitrary length $0\le J\le M$ let $r=\lfloor JR/M\rfloor$. The grid length $J'=\lfloor rM/R\rfloor$ satisfies $0\le J-J'<M/R+1$, so

$$
\Bigl|\sum_{n=M}^{M+J-1}e\bigl(hb^n(x_i-U(D))\bigr)\Bigr|\le\frac{5M}{4R}+\frac MR+1\le\frac{4M}R .
\tag{3.3}
$$

### 3.7 Conclusion

Fix $i$, an integer $b\ge3$ with $3\mid b$, and an integer $h>0$. Let $\eta>0$. Choose a stage $j_0$ with $p_{j_0}>b$ and $R_{j_0}\ge\max(i,h,4/\eta)$, and put $M_0=2^{16R_{j_0}^2}$. For every stage $j\ge j_0$ and every dyadic block of stage $j$ the tuple $(k,b,h,i,r)$ is a test, and $4/R_j\le\eta$. For $N\ge M_0$ split $[0,N)$ into $[0,M_0)$, complete dyadic blocks, and one final partial block. By (3.3) each block contributes at most $\eta$ times its length (the partial block counted at full length), and the lengths sum to at most $2N$. Hence

$$
\Bigl|\frac1N\sum_{n<N}e\bigl(hb^n(x_i-U(D))\bigr)\Bigr|\le\frac{M_0}N+2\eta .
$$

Let $N\to\infty$ and then $\eta\to0$. Conjugation covers $h<0$. By (W), $x_i-U(D)$ is normal in base $b$. Every integer $b\ge3$ divisible by $3$ is below $p_j$ for large $j$, which completes the proof. $\square$

### 3.8 What is and is not proved

* The kernel proves existence for an arbitrary list. The count bound $d_D(X)\le L(X)$ and the properties $D\ne\varnothing$, $1\notin D$ and absolute convergence of $U(D)$ are part of the formal statement.
* **Paper proof.** For a uniformly computable list the choices can be made by exact finite computations (rational approximations of the test values with fixed margins; no comparison of a computable real with a threshold is ever required), so $D$ is decidable and $U(D)$ is computable by Lemma 1. Starting the whole procedure at a later stage gives $0<U(D)<\epsilon$ for any prescribed $\epsilon>0$. The search sizes make this useless for producing digits.
* **Paper proof.** Under independent uniform choices at each stage, a bad stage $t\ge j$ has total probability at most $\sum_{t\ge j}\delta_{R_t}\to0$, so almost every path succeeds for a prescribed list. The formal statement does not assert this probabilistic version.
* Bases not divisible by $3$ are not treated: the cancellation of $3^{m}$ by $b^n$ is essential.
* Theorem A says nothing about a single prescribed target such as the unchanged series for $\log 2$.

## 4. Theorem B, unequal coefficients

**Evidence.** Kernel-verified: [`NormalityChecker.Phase75Normal.complementary`](../../NormalityChecker/Phase75Normal.lean) and the first conjunct of [`NormalityChecker.Phase75Diagonal.exact_split`](../../NormalityChecker/Phase75Diagonal.lean).

*Proof.* Let $(x_i)$ enumerate all numbers $q\ell$ with $q\in\mathbb Q$. Apply Theorem A and let $D$ be the resulting set, $U=U(D)$ and $V=\ell-U=U(\text{odd}\setminus D)$. Since $D\ne\varnothing$, $U>0$. Since $1\notin D$, $V\ge a_1>0$. Let $b\ge3$ with $3\mid b$ and let $c\ne d$ be rationals. Because $V=\ell-U$,

$$
cU+dV=(c-d)U+d\ell=(d-c)\Bigl(\frac d{d-c}\,\ell-U\Bigr).
$$

The number $\frac d{d-c}\ell$ is on the list, so the bracket is normal in base $b$ by Theorem A. Multiplication by the nonzero rational $d-c$ preserves normality by Lemma 2. $\square$

In particular $U$ (take $(c,d)=(1,0)$), $V$, $U-V$ and $2U+V$ are all normal in every base divisible by $3$. The count of terms used for $U$ is at most $L(X)$ through every $X$.

### 4.1 The diagonal modes and the original logarithm

For a base $b$ and the partition of Theorem B, call the pair **jointly Weyl** if for all integers $(c,d)\ne(0,0)$

$$
\frac1N\sum_{n<N}e\bigl(b^n(cU+dV)\bigr)\longrightarrow0 .
$$

By the multidimensional Weyl criterion this is equivalent to equidistribution of $(\{b^nU\},\{b^nV\})$ on the torus.

**Proposition B′ (kernel-verified, [`NormalityChecker.Phase75Diagonal.joint_iff`](../../NormalityChecker/Phase75Diagonal.lean)).** For the partition of Theorem B and a base $b\ge3$ divisible by $3$, the pair is jointly Weyl if and only if $\log 2$ is normal in base $b$.

*Proof.* The characters with $c\ne d$ have averages tending to $0$ by Theorem B and (W) with $h=1$. For $c=d=a\ne0$ we have $e(b^n(aU+aV))=e(ab^n\ell)$ at every cut. So the diagonal characters are exactly the characters of $\log2$ at frequency $a$ and tend to $0$ precisely when (W) holds for $\log2$. $\square$

Hence the diagonal characters are unchanged by the choice of $D$. A proof that this partition is jointly uniform would settle normality of $\log 2$ in base $b$, and no information about it is gained by the selection. (Formal: `NormalityChecker.Phase75Diagonal.original`, `off`.)

## 5. Theorem C, the converse

**Evidence.** Paper proof. No Lean statement.

### 5.1 The background $x_*$

For $j\ge5$ put

$$
A_j=2^{\lfloor\sqrt{T_j}\rfloor},\qquad B_j=(A_j+1)^j .
$$

List the subsets $F$ of at most $j$ odd positive integers up to $A_j$ (padding a list with zeros to length $j$ shows there are at most $B_j$ of them), by size and then lexicographically, and number the list $r=0,1,\dots$. For entry $r$ put $n_r=A_j(j+2)^r$ and define the ternary digits of $x_*$ by the rule

$$
\text{at the positions }n_r+1,\ \dots,\ (j+2)n_r,\ \text{copy the digits of }U(F)\text{ at the same positions;}
$$

all remaining digits of $x_*$ are $0$. Use the terminating ternary expansion of $U(F)$ when it has one. The blocks of one stage are adjacent and do not overlap, because $(j+2)n_r=n_{r+1}$.

*Room.* Put $T=T_j$. For $j\ge5$ we have $j\le\sqrt T/16$ (true at $j=5$ and preserved since $\sqrt{2^T}\ge2\sqrt T$). Then

$$
\log_2B_j\le j(1+\sqrt T)\le T/8,\qquad\log_2(j+2)\le\sqrt T\le2^{T/8}.
$$

The last position used at stage $j$ is at most $A_j(j+2)^{B_j}$, whose base-two logarithm is at most $\sqrt T+2^{T/4}<2^{T/2}=\log_2A_{j+1}$ (for even $T$, $\sqrt{T_{j+1}}=2^{T/2}$). So all stage-$j$ blocks end before $A_{j+1}$, zero digits separate the stages (the expansion does not end in recurring twos), and every digit of $x_*$ is determined by integer arithmetic on finitely many stages. Thus $x_*$ is computable and does not depend on $D$.

### 5.2 An empty interval of indices forces no digit one

Fix $D$ and a stage $j\ge5$ and suppose

$$
d_D(A_j)\le j\qquad\text{and}\qquad D\cap(A_j,A_{j+1}]=\varnothing .
\tag{5.1}
$$

Then $F=D\cap[1,A_j]$ is a listed set. Let $n=n_r$ be its associated position and $\|t\|$ the distance to the nearest integer. For every cut $i$ with $n\le i<(j+1)n$:

* the digits of $x_*$ at positions $i+1,\dots,(j+2)n$ equal those of $U(F)$, and there are at least $n+1$ of them, so the fractional parts of $3^ix_*$ and $3^iU(F)$ differ by less than $3^{-n}$ and $\|3^i(x_*-U(F))\|<3^{-n}$ (a borrow across zero is why the circular distance is used);
* all elements of $D\setminus F$ exceed $A_{j+1}$, so by Lemma 1, $3^i|U(D)-U(F)|\le3^{i-A_{j+1}}\le3^{-n}$, using $i+n<(j+2)n<A_{j+1}$.

Consequently

$$
\|3^i(x_*-U(D))\|\le2\cdot3^{-n}<\tfrac13\qquad(n\le i<(j+1)n).
$$

So $\{3^i(x_*-U(D))\}$ lies within $2\cdot3^{-n}$ of $0$ or $1$ and the digit at position $i+1$ is $0$ or $2$, never $1$. Among the first $N=(j+1)n$ digits the digit $1$ can therefore occur only at positions at most $n$, a proportion at most $1/(j+1)$. If (5.1) holds for infinitely many $j$, then (since $n\ge A_j\to\infty$) the lower frequency of the digit $1$ is $0$, and $x_*-U(D)$ is not simply normal in base $3$.

### 5.3 Every cutoff

Suppose $x_*-U(D)$ is simply normal in base $3$. By 5.2, (5.1) fails for every $j\ge j_0$. Put $d_j=d_D(A_j)$. For $j\ge j_0$ either $d_j\ge j+1$ or $D$ meets $(A_j,A_{j+1}]$, so

$$
d_{j+1}\ge\min(d_j+1,\ j+1).
$$

Hence the deficit $\max(0,j-d_j)$ is nonincreasing for $j\ge j_0$ and bounded by some $C$ depending on $D$, so $d_j\ge j-C$. For large real $X$ choose $j$ with $A_j\le X<A_{j+1}$. Since $A_{j+1}=2^{\lfloor\sqrt{T_{j+1}}\rfloor}\le2^{T_{j+1}}=T_{j+2}$, we have $L(X)\le j+2$ and

$$
d_D(X)\ge d_j\ge j-C\ge L(X)-(C+2).
$$

This proves Theorem C for every set $D$ of odd positive integers, computable or not. $\square$

**Scope.** The theorem is a worst-case statement about one constructed real $x_*$. It is silent about $\log 2$ and every other particular input. It does not imply that a smaller count is impossible for the original series. Only simple normality in base $3$ is used, and any set $D$ allowed by the hypothesis may be taken.

## 6. Further statements with published proofs

The following results use the same construction or the same copying device and have **Paper proofs** in the public preprint cited above. They are listed here for the scope they imply and are not proved in this note.

* **Maximal oscillation (Sections 9 and 10).** There is a computable $x_\star$ such that for every set $D$ with $\sup_X(L(X)-d_D(X))=\infty$ and every base $b\ge2$, every shift-invariant probability measure is a subsequential limit of the empirical measures of the digits of $x_\star-U(D)$. In particular each digit has lower frequency $0$ and upper frequency $1$, and extreme discrepancy has lower limit $0$ and upper limit $1$.
* **A quantitative rate (Sections 11 and 12).** One selection works for a prescribed list and gives $D_N(x_i-U(D);b)=o(\exp(-(\log\log N)^A))$ for every $A>0$, at the same count bound. No selection with count $L(X)+O(1)$ can give $D_N(-U;b)=O(\exp(-\exp((\log\log N)^\eta)))$ for any $\eta>0$.
* **The moving reference law (Section 13).** For a suitable selection the empirical law of the pair $(\{b^nU\},\{b^n(x-U)\})$ agrees with the reference law, which has uniform marginals and the diagonal Fourier coefficients of the pair, on every rectangle up to $o(\exp(-(\log\log N)^A))$.
* **Sharp liminf for one schedule (Section 14).** For the slower schedule that includes the input $0$, $\liminf\log\log(1/D_N)/(\log\log\log N)^2=1/\log2$.

## 7. Scope and boundaries

* **Unchanged logarithm: open.** No prescribed digit, recurrence, frequency or normality statement for $\log2$ follows from these results. Every diagonal Fourier mode of the pair is unchanged by the choice of $D$ (Proposition B′). By Lemma 2, proving normality of the series after any fixed finite deletion is equivalent to proving normality of $\log 2$ in the same base.
* **Existence versus computation.** The kernel proves existence for arbitrary lists. Decidability of $D$ and computability of $U(D)$ for uniformly computable lists is a paper argument. The converse and all rate statements are paper arguments.
* **Bases.** Theorems A and B concern integer bases divisible by $3$. The cost $L(X)$ is for that class.
* **Earlier work.** Sparse single backgrounds are classical in base three (Korobov; Bailey and Crandall, Corollary 4.9). See [Korobov, 1990](https://www.mathnet.ru/eng/mzm3165) and [Bailey and Crandall](https://www.davidhbailey.com/dhbpapers/bcnormal.pdf). Constructions of normal numbers with prescribed free digits or in sparse sets are due to Becher and Lew Deveali and to Becher, Bugeaud and Lew Deveali. The statements above differ in the simultaneous quantifiers (a prescribed countable list and all bases divisible by $3$ with one selection) and in the cost measured by indices of terms of the series. No priority is claimed.
* **Review status.** The kernel statements are checked in Lean. All other arguments in this note are paper proofs. No independent human peer review has taken place.
