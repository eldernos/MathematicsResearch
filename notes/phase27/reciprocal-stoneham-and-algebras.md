# Reciprocal expansions, rational functions of Stoneham numbers, the reciprocal Stoneham coefficient theorem and transformation algebras (Phase 27, Track C)

**Headline (Paper proof + Finite certificate).** Let $F(z)=\sum_{j\ge0}z^{c^j}/c^j=zA(z^{c-1})$ and $G=1/A=\sum g_nu^n$. For **every** integer $c\ge2$ the coefficients satisfy $c^ng_n\in\mathbb Z$ and $c^ng_n\equiv(-1)^n\pmod c$, so the reduced denominator of $g_n$ is exactly $c^n$ (Theorem C3.1). For odd primes the congruence holds modulo $p^{p-1}$, with an exact second term modulo $p^{2p-2}$ (Theorem C3.2). For $c\ge3$ the series is absolutely convergent on the closed unit disc, with $\sum|g_n|\le(c-1)/(c-2)$ (Theorem C3.3). The same series expands the reciprocal of a Stoneham number:

```math
\frac1{\alpha(b,p)}=p\,b^{p}\,G\!\left(b^{-p(p-1)}\right),\qquad\text{for example}\qquad \frac1{\alpha(2,3)}=24\sum_{n\ge0}\frac{h_n}{192^{\,n}},\quad h_n\in\mathbb Z,\ h_n\equiv(-1)^n\pmod 9 .
```

So $1/\alpha(2,3)$ has a dense expansion whose shifted prefixes have denominators exactly $3^{N-1}$ for every $N\ge1$ (Theorem C3.4(2), which needs $p\nmid b$ and $N\ge1$; here $3\nmid2$). For the open problem of $1/\alpha(2,3)$ (C2) this note proves the following unconditionally:

- $\mu(1/\alpha(2,3))=3$, together with exact irrationality exponents $\mu(\alpha(b,c))=c$ for every $c\ge3$;
- an isolated-approximant theorem with exponent $(2c-1)/(c-1)$;
- finite irrationality exponents $\mu(R(\alpha(b,c)))\le\max\big(c/d,\ 1+cd/(c-d)\big)$ for nonconstant rational functions $R\in\mathbb Q(X)$ of degree $1\le d<c$, with a proof that uses Liouville's inequality and no transcendence input;
- a **new prefix-separated run theorem**: every constant run of $1/\alpha(2,3)$ after position $N$ has length at most $\frac32N+O(\log N)$ in every base $2^x3^y$ and in every base $2\le b'\le20$ except $11,14,15,20$, in place of the $2N$ given by $\mu=3$. Hence $1/\alpha(2,3)$ has at least $(0.7564\ldots-o(1))\log_2N$ digit transitions and $1-D_N\gg(\log N)/N$.

Full normality of $1/\alpha(2,3)$ is **not** proved. Two exact barriers show why. The dense expansion has fully controlled denominators, but its periods $2\cdot3^{N-2}$ are exponential while its windows are linear (Theorem C3.5). The reciprocal prefixes $Q_K/P_K$ give long windows, but over denominators $P_K$ whose prime factors are not controlled (Theorem C2.2): at most $(3+o(1))\log_2P_K$ digits, while $\operatorname{ord}_{P_K}(2)>3^{K+1}$ was certified for $K\le7$.

**Bonus (C5).** The answer is **yes, and more.** The computable badly approximable construction of GF-46/GF-54 extends from polynomials to all algebraic functions (Theorem C5.B). There are Turing-computable $x\in F_M$ with $M=100/14/8$ and $q\|qx\|>1/(M+2)$ such that **every real number that is algebraic over $\mathbb Q(x)$ but not algebraic over $\mathbb Q$ is normal in every integer base**. In particular $R(x)$ is absolutely normal for every nonconstant $R\in\mathbb Q(X)$, and $x$ is transcendental. Two ingredients go beyond GF-46: a Fourier-decay theorem for $C^2$ functions with admissibility data, and test functions localized to cylinders. Poles inside $F_M$, which do occur (Proposition C5.1), are then never an obstruction.

> **Cross-model review is not independent human peer review.** Nothing in this note changes any benchmark status; in particular `BC-01`…`BC-50` are untouched. Finite digit statistics in this note are finite measurements only and are never used as asymptotic evidence. No registry, benchmark or archived file was edited.

## 0. Notation, scope and evidence

$b\ge2$ is a radix, and $c\ge2$ an integer parameter, written $p$ when it is prime. $\alpha(b,c)=\sum_{j\ge1}c^{-j}b^{-c^j}$ follows the ST-01 convention, starting at $j=1$. $F(z)=\sum_{j\ge0}z^{c^j}/c^j$, so that $F(1/b)=1/b+\alpha(b,c)$. Put $d_j=(c^j-1)/(c-1)$, $A(u)=1+\sum_{j\ge1}c^{-j}u^{d_j}$, so that $F(z)=zA(z^{c-1})$, and $G(u)=1/A(u)=\sum_ng_nu^n$, $h_n=c^ng_n$. Write $P_K/Q_K$ for the Stoneham prefix $\sum_{k\le K}c^{-k}b^{-c^k}$, with $Q_K=c^Kb^{c^K}$ and $P_K=\sum_{k=1}^Kc^{K-k}b^{c^K-c^k}$, and $\tau_K=\alpha-P_K/Q_K$. $\mu(x)$ is the irrationality exponent. A *run of length $L$ after $N$* means $d_{N+1}=\dots=d_{N+L}$. $\chi_N$ counts transitions $d_j\ne d_{j+1}$ with $j<N$. $D_N$, $K_b$ and $M_b$ are as in [research-objectives.md](../../docs/research-objectives.md) and Phase 26 Track E. $F_M$ is the set of reals in $(0,1)$ with partial quotients at most $M$.

| Item | Result | Label | Objectives |
|---|---|---|---|
| C1.1 | Taxonomy of three reciprocal operations; $\ln2\mapsto\sum n2^{-n}=2$ | Paper proof + Finite certificate | 2, 3, 4 |
| **C1.2** | **Coefficient-inversion duality:** the inverted side always lies in $K_b$; regime switch normal ↔ $K_b$ for the ST-01/ST-08/LS-01/GF-11 families; no switch for $b$-smooth weights | Paper proof (uses GF-01, GF-13, ST-01, ST-08, LS-01, GF-11) | 1, 2 |
| C1.3 | Dense schedules: $\sum nb^{-n}=b/(b-1)^2$ has $D_\infty=1/(b-1)$ exactly | Paper proof + Finite certificate | 3 |
| C1.4 | Intermediate regime: normal ↦ exact $D_\infty\in(0,1)$ via a self-dual background | Paper proof (uses GF-05; Wall 1949) | 3 |
| C2.1 | $\mu(\alpha(b,c))=c$ ($c\ge3$); isolated approximants; $\mu(R(\alpha))\le\max(c/d,\,1+cd/(c-d))$ for nonconstant $R$ of degree $1\le d<c$; $\mu(1/\alpha(2,3))=3$ | Paper proof + Finite certificate (Roth 1955 only for transcendence in (e)) | 3, 4 |
| C2.2 | Reciprocal-prefix arithmetic of $1/\alpha(2,3)$: $P_K$ coprime to 6, recurrence, factorizations ($K\le4$), exact orders, recurring-prime automaton | Paper proof + Finite certificate | 4 |
| **C2.3** | **Prefix-separated run theorem:** runs $\le\frac{c}{c-1}N+O(\log N)$ for $1/\alpha(b,c)$ and $1/(1+b\alpha(b,c))$; $\chi_N\ge(1/\log_2\frac52-o(1))\log_2N$ for $1/\alpha(2,3)$ | Paper proof + Finite certificate | **3** |
| C2.4 | Exact barriers for $1/\alpha(2,3)$: single prefix, dense insertion, moving polynomial, Ridout | Paper proof + Finite certificate | **4** |
| **C3.1** | **Reciprocal Stoneham coefficient theorem:** $c^ng_n\equiv(-1)^n\pmod c$, reduced denominator exactly $c^n$, for every $c\ge2$ | Paper proof + Finite certificate | 1, 4 |
| C3.2 | $h_n\equiv(-1)^n\pmod{p^{p-1}}$; $h_n\equiv(-1)^n(1-p^{p-1}(n-p)_+)\pmod{p^{2p-2}}$; $p=2$: $h_n\equiv1\pmod4$; eventual periodicity modulo $p^k$ | Paper proof + Finite certificate | infrastructure |
| C3.3 | $\sum|g_n|\le(c-1)/(c-2)$ ($c\ge3$); radius exactly 1; $p=2$: zero at $u=-1$, Cauchy bound | Paper proof + Finite certificate | infrastructure |
| C3.4 | $G(b^{-(c-1)})=1/(1+b\alpha(b,c))$ and $1/\alpha(b,p)=pb^pG(b^{-p(p-1)})$; exact shifted-prefix denominators, tails and LTE periods | Paper proof + Finite certificate | 3, 4 |
| **C3.5** | **Dense-insertion barrier:** for all large $n$, no window after $n$ that is governed by a dense prefix contains a complete period | Paper proof | **4** |
| C4.1–C4.4 | $C_{p,b}$: construction, absolute convergence, Lambert form, $c^rc_r\equiv(-1)^{r+1}\pmod c$ with denominator exactly $c^r$, enclosures to $10^{-30}$ | Paper proof + Finite certificate | 3, 4 |
| C4.5 | Status of $C_{p,b}$: irrationality and distribution are **Open**; classifying $C_{p,b}$ does not classify $\ln 2$ | — | 4 |
| C5.1–C5.3 | Closure/non-closure matrix for 5 properties under 8 operations, with a self-contained elementary proof that disjunctivity is closed under rational affine maps (the statement may be classical; priority provisional) | Paper proof; External input where marked | 2, 3, 4 |
| **C5.B** | **Computable badly approximable $x$ for which every real algebraic over $\mathbb Q(x)$ and not over $\mathbb Q$ is absolutely normal** | Paper proof (modification of GF-46/GF-54) + Finite certificate; Weil–Estermann for $M=8$ | **1, 3** |

---

## 1. C1 — Three reciprocal operations and coefficient-inversion dualities

### 1.1 Taxonomy (Paper proof + Finite certificate)

Let $x=\sum_{n\in S}t_n$, with $t_n=w_nb^{-n}$, positions $n\in S\subseteq\mathbb Z_{\ge1}$ and weights $w_n\in\mathbb Q^\times$. Three operations are called "reciprocation":

1. **Summand reciprocation** $\sum_n1/t_n$. If $t_n\to0$ this always diverges, since the terms tend to infinity. For $\ln2=\sum1/(n2^n)$ it gives $\sum n2^n=\infty$ (checked: $\sum_{n\le N}n2^n\ge2^N$). The operation becomes meaningful only after the renormalization (3).
2. **Coefficient reciprocation at fixed insertion positions**, $x^\vee=\sum_nw_n^{-1}b^{-n}$. It is an involution on weight sequences. For $\ln2$ it gives $\sum_nn2^{-n}=2$, an integer, so $\ln2^\vee=2\in K_2$ (exact partial sums $\sum_{n\le N}nx^n=x(1-(N+1)x^N+Nx^{N+1})/(1-x)^2$, checked for 480 pairs $(b,N)$).
3. **Grouped-subseries reciprocation**. Partition $S=\bigsqcup_gS_g$ with group sums $L_g$ and leading terms $\ell_g$, and form the renormalized sum $\sum_g(1-\ell_g/L_g)$. For $\ln2$ with $S_m=\{mp^j:j\ge0\}$ ($p\nmid m$) one has $\ell_m=1/(m2^m)$, and $L_m$ is a Stoneham component. The result is the transform $C_{p,2}$ of §4.

None of these operations commutes with the arithmetic of the value. Operation (2) sends the open constant $\ln2$ to a rational number, (3) produces a new constant (§4), and (1) diverges.

### 1.2 The coefficient-inversion duality (Paper proof)

**Theorem C1.2.** Let $b\ge2$. Let $(m_j)$ be strictly increasing positive integers with counting function $S(X)=\#\{j:m_j\le X\}=o(X/\log X)$, and let $a_j$ be positive integers with $a_j\le Cm_j^k$. Put $x=\sum_ja_j^{-1}b^{-m_j}$ and $x^\vee=\sum_ja_jb^{-m_j}$.

1. **(Inverted side.)** $x^\vee\in K_b$, that is, $D_N(x^\vee;b)\to1$.
2. **(No switch for $b$-smooth weights.)** If every prime factor of every $a_j$ divides $b$, then $x\in K_b$ as well.
3. **(Regime switch.)** In each of the following families $x$ is normal in base $b$, so $a\mapsto1/a$ exchanges $D_N\to0$ and $D_N\to1$:
   - (a) $m_j=mc^j$, $a_j=mc^j$ ($j\ge0$), with $c\ge3$ odd and $\gcd(b,c)=1$. Here $x=T_{b,c,m}$ is normal by ST-08 (Bailey–Crandall).
   - (b) $\{m_j\}=M(P)$ and $a_j=m_j^s$ with an integer $s\ge1$, where $P$ is a finite set of primes containing a prime $\nmid b$ (LS-01). If $P\subseteq\operatorname{primes}(b)$, part 2 applies and **both** sides lie in $K_b$, exactly as LS-01's second case.
   - (c) $m_i=ti^d$ and $a_i=p^{s\,v_p(i)}$, with an integer $s\ge1$, $d\ge2$, $p\nmid b$ an odd prime and $t=\operatorname{ord}_p(b)$ (GF-11). Here GF-11 makes every nonconstant polynomial of low degree in $x$ normal.
   - (d) $m_j=p^{ej}$ and $a_j=p^{ej}$ ($j\ge1$), with $p\nmid b$ an odd prime. This is ST-01's $\alpha_{b,p^e}$. The case $e=1$ is the pair $\sum_jp^{-j}b^{-p^j}$ (normal) versus $\sum_jp^jb^{-p^j}\in K_b$ (GF-01/GF-13) of the brief.

*Proof.* (1) $x^\vee$ is an integer series $\sum a(m)b^{-m}$ with $|a(m)|\le Cm^k$. Its cumulative mass satisfies $A(X)\le CX^kS(X)\le CX^{k+1}$, a polynomial, and its support count is $o(X/\log X)$. The kernel-verified polynomial-mass transfer of GF-13 (`GeneralMassTransfer.lean`) gives $x^\vee\in K_b$. In (a) and (d) the mass is linear, $\sum_{mc^j\le X}mc^j\le cX/(c-1)$, and GF-01 already suffices. (2) Let $e_j$ be minimal with $a_j\mid b^{e_j}$. Then $e_j\le\log_2a_j\le k\log_2m_j+\log_2C$, and $1/a_j=A_jb^{-e_j}$ with $A_j=b^{e_j}/a_j\le(Cm_j^k)^{\log_2b}$. So $x=\sum_jA_jb^{-(m_j+e_j)}$ is an integer series. At most $O(\log X)$ indices land on any one position $\le X$, its coefficients are polynomially bounded, and its support count is $\le S(X)=o(X/\log X)$. GF-13 gives $x\in K_b$. (3) The normality statements are the cited theorems, and part 1 handles the inverted side. ∎

Finite checks: the mass and support hypotheses hold on the stated ranges for the Stoneham and $M(P)$ families (80 checks). Because the map is an involution, the theorem reads in both directions. Coefficient reciprocation maps $K_b$ onto normal numbers inside these families, the coefficient analogue of GF-16(3).

### 1.3 Dense schedules land on rationals (Paper proof + Finite certificate)

**Proposition C1.3.** $\sum_{n\ge1}nb^{-n}=b/(b-1)^2$, and its base-$b$ orbit consists of $b-1$ equally spaced points. Hence $D_N\to D_\infty=1/(b-1)$ exactly: for $b=2$ the value is the integer $2\in K_2$, for $b=3$ it is $3/4$ with $D_\infty=\frac12$, for $b=5$ it is $5/16$ with $\frac14$, and for $b=10$ it is $10/81$ with $\frac19$. More generally, polynomial weights on any eventually periodic $S$ give a rational inverted value.

*Proof.* $b^{n+1}\equiv1+(n+1)(b-1)\pmod{(b-1)^2}$, so $\{b^n\cdot b/(b-1)^2\}=\{(b-1)^{-2}+(n+1)/(b-1)\}$. These are $b-1$ points at spacing $1/(b-1)$, whose extreme discrepancy is $1/(b-1)$. ∎

So on dense schedules coefficient inversion collapses to rational numbers with explicit intermediate discrepancy, while the direct side, $\ln(b/(b-1))$, remains **Open**. The script computes these discrepancies exactly with Niederreiter's formula.

### 1.4 An exact intermediate regime (Paper proof)

**Proposition C1.4.** Let $p\nmid b$ be an odd prime, $q\ge2$ with $\gcd(p,q)=1$, and use weights $1/n$ on $\{p^j\}$ and weight $1$ (self-dual) on $q\mathbb N$; the supports are disjoint. Then $x_w=T_{b,p,1}+1/(b^q-1)$ is normal, while $x_{1/w}=\sum_jp^jb^{-p^j}+1/(b^q-1)$ satisfies $D_N\to D_\infty(1/(b^q-1))\in(0,1)$. Examples: $\frac23$ for $(b,q)=(2,2)$, $\frac47$ for $(2,3)$, $\frac{11}{20}$ for $(2,4)$, $\frac56$ for $(5,2)$ and $\frac{100}{111}$ for $(10,3)$.

*Proof.* A rational translate of a normal number is normal (Wall 1949). For the inverted side, $|D_N(y+z)-D_N(y)|\le1-D_N(z)\to0$ for $z\in K_b$ (GF-05, kernel-verified), and $\sum_jp^jb^{-p^j}\in K_b$ by C1.2(1). ∎

---

## 2. C2 — Rational functions of Stoneham numbers; $1/\alpha(2,3)$

Inversion does not preserve normality (GF-16(3), GF-45), so nothing below is inferred from ST-01. Every statement uses the arithmetic of $\alpha$ itself.

### 2.1 Prefix arithmetic and exact irrationality exponents

**Lemma C2.0 (Paper proof + Finite certificate).** For all $b,c\ge2$ and $K\ge1$:

- (a) $P_K\equiv1$ modulo $b$ and modulo $c$, so $\gcd(P_K,Q_K)=1$;
- (b) $P_{K+1}=c\,b^{c^{K+1}-c^K}P_K+1$, hence $P_K\equiv1\pmod{c\,b^{(c-1)c^{K-1}}}$ and $\gcd(P_K,P_{K+1})=1$;
- (c) $c^{-(K+1)}b^{-c^{K+1}}<\tau_K<2c^{-(K+1)}b^{-c^{K+1}}$.

*Proof.* In $P_K$, every term with $k<K$ carries the factors $c^{K-k}$ and $b^{c^K-c^k}$, while the term $k=K$ equals 1. This gives (a), and splitting off the term $k=K+1$ gives (b). For (c), consecutive tail terms have ratio at most $1/2$. ∎ Checked on 156 triples $(b,c,K)$ with $b\in\{2,3,4,5,6,10\}$, $c\in\{2,3,4,5,6,9\}$; Lemma C2.0(c) on 27 more.

**Lemma C2.1 (approximation-exponent transfer; Paper proof).** Let $\xi$ be real and let $p_K/q_K$ be reduced fractions with $q_K\uparrow\infty$. Suppose that for every $\varepsilon>0$ and all large $K$: $q_{K+1}\le q_K^{\theta+\varepsilon}$, and $q_K^{-(1+\rho)-\varepsilon}\le|\xi-p_K/q_K|\le q_K^{-(1+\delta)+\varepsilon}$, with $\delta>0$. Then $\mu(\xi)\le\max(1+\rho,1+\theta/\delta)$. Moreover, every reduced $p/q\notin\{p_K/q_K\}$ satisfies $|\xi-p/q|\ge q^{-1-\theta/\delta-o(1)}$.

*Proof.* Given a large $q$, let $K$ be least with $q_K^{\delta-\varepsilon}\ge2q$. If $p/q\ne p_K/q_K$, then $|\xi-p/q|\ge\frac1{qq_K}-q_K^{-1-\delta+\varepsilon}\ge\frac1{2qq_K}$, and $q_K\le q_{K-1}^{\theta+\varepsilon}<(2q)^{(\theta+\varepsilon)/(\delta-\varepsilon)}$. If $p/q=p_K/q_K$, then $q=q_K$ and the lower bound $q^{-(1+\rho)-\varepsilon}$ applies. Let $\varepsilon\to0$. ∎ This generalizes the argument recorded for $\alpha_{2,3}$ in [stoneham-powers-products.md](../stoneham-powers-products.md).

**Theorem C2.1 (Paper proof + Finite certificate; External input Roth 1955 for (e) only).** Parts (a)–(d) use only Lemma C2.0, Lemma C2.1 and Liouville's inequality.

- (a) $\mu(\alpha(b,c))=c$ for every $b\ge2$ and $c\ge3$, and $2\le\mu(\alpha(b,2))\le3$.
- (b) *Isolated approximants.* Every reduced $p/q$ other than a prefix satisfies $|\alpha(b,c)-p/q|\ge q^{-(2c-1)/(c-1)-o(1)}$; for $c=3$ the exponent is $5/2$, while the prefixes have exponent $3$.
- (c) $\mu(M(\alpha))=\mu(\alpha)$ for every Möbius map $M$ with integer entries and nonzero determinant. In particular $\mu(1/\alpha(2,3))=\mu(1/(1+2\alpha(2,3)))=3$.
- (d) *Degree barrier.* Let $R=P/Q\in\mathbb Q(X)$ be nonconstant and in lowest terms, of degree $d=\max(\deg P,\deg Q)$ with $1\le d<c$. Then $R(\alpha(b,c))$ is irrational and
  ```math
  \max\!\Big(2,\frac cd\Big)\ \le\ \mu\big(R(\alpha(b,c))\big)\ \le\ \max\!\Big(\frac cd,\ 1+\frac{cd}{c-d}\Big).
  ```
  For $\alpha(2,3)$: every Möbius image has $\mu=3$, and every degree-2 rational function has $\mu\le7$. Degree $\ge c$ is **Open** for this method.
- (e) $\alpha(b,c)$ and every $R(\alpha(b,c))$ with $R$ nonconstant are transcendental for $c\ge3$, by Roth's theorem since $\mu=c>2$ (Mahler's method gives this for all $c$).

*Proof.* (a) Lemma C2.1 with $q_K=Q_K$, $\theta=c$ and $1+\delta=1+\rho=c$, by Lemma C2.0. This gives $\mu\le\max(c,1+c/(c-1))=c$ for $c\ge3$ (since $c^2-3c+1>0$), and $\mu\le3$ for $c=2$. (b) This is the second statement of Lemma C2.1, with $1+\theta/\delta=1+c/(c-1)$. (c) Classical and elementary. (d) No transcendence input is used; for $c=2$ necessarily $d=1$ and (d) is (c), but the argument below covers every $c\ge2$.

- *Step 1 (Liouville).* By Lemma C2.0(c), $0<\tau_K<2c^{-(K+1)}b^{-c^{K+1}}=Q_K^{-c+o(1)}$, because $c^K=O(\log Q_K)$. If $\alpha$ were algebraic of degree $n\le d\le c-1$ (rational when $n=1$), Liouville's inequality would give $\tau_K\ge C_\alpha Q_K^{-n}\ge C_\alpha Q_K^{-(c-1)}$, which is false for large $K$. So $\alpha$ is not algebraic of degree $\le d$. (Whether it is transcendental is part (e).) Hence $Q(\alpha)\ne0$, and for every $r\in\mathbb Q$ the nonzero polynomial $P-rQ$ of degree $\le d$ does not vanish at $\alpha$, so $R(\alpha)\notin\mathbb Q$.
- *Step 2 (heights).* Clear denominators and write $R=P^{(d)}/Q^{(d)}$ with integral degree-$d$ homogenizations. Their resultant is nonzero, since $P,Q$ are coprime and not both of degree $<d$. For the coprime pair $(P_K,Q_K)$, $\gcd(P^{(d)}(P_K,Q_K),Q^{(d)}(P_K,Q_K))$ divides this resultant. Because $Q^{(d)}(P_K,Q_K)=Q_K^dQ(P_K/Q_K)$ and $Q(\alpha)\ne0$, the reduced denominator $v_K$ of $R(P_K/Q_K)$ satisfies $v_K\asymp Q_K^d$, and $v_{K+1}\le v_K^{c+o(1)}$.
- *Step 3 (vanishing order).* Let $m$ be the order of vanishing of $R(X)-R(\alpha)$ at $X=\alpha$. Its numerator $P(X)-R(\alpha)Q(X)$ is a nonzero real polynomial of degree $\le d$, so $1\le m\le d$. Taylor's formula gives $|R(\alpha)-R(P_K/Q_K)|\asymp\tau_K^m=v_K^{-mc/d+o(1)}$, and the difference is nonzero since $R(\alpha)\notin\mathbb Q$. Lemma C2.1 with $1+\delta=1+\rho=mc/d$ and $\theta=c$ (so $\delta>0$, as $mc\ge c>d$) gives $\mu(R(\alpha))\le\max\big(mc/d,\ 1+cd/(mc-d)\big)$. The same approximations give $\mu(R(\alpha))\ge mc/d\ge c/d$, and $\mu\ge2$ because $R(\alpha)$ is irrational.
- *Step 4 (the case $m\ge2$).* For $m=1$, Step 3 is the stated bound. If $m\ge2$, then $R'(\alpha)=0$, so $\alpha$ is a root of the nonzero polynomial $P'Q-PQ'$ of degree $\le2d-2$, and Step 1 forces $2d-2\ge c$. Then $mc/d\le c<1+cd/(c-d)$; the last inequality is equivalent to $2cd+c-d>c^2$, which holds once $2d\ge c+2$. Also $1+cd/(mc-d)<1+cd/(c-d)$. So the stated upper bound holds in every case. ∎

The script checks the inequalities of Step 4 exactly for $3\le c\le12$ (25 + 150 checks).

*Finite certificate (C2.4).* Take the continued fraction of $\alpha(2,3)$ from the exact enclosure $P_7/Q_7<\alpha<P_7/Q_7+2\cdot3^{-8}2^{-6561}$, built from the prefix $K=7$. Its 314 certified convergents reach a denominator of 2 195 bits, so they cover the whole window $2^{10}\le q\le2^{900}$; the script asserts this. Among the **139** convergents in that window, the convergents satisfying $|\alpha-p/q|<q^{-12/5}$ are **exactly** the prefixes $K=2,3,4,5,6$, with denominators of 13, 32, 88, 251 and 739 bits. Every other convergent is decided by the enclosure, and none passes. (An enclosure built from $K=6$ is not enough: the continued fraction of $P_6/Q_6$ terminates, its certified convergents stop at 735 bits, and the passing prefix $K=6$ is missed.)

### 2.2 Arithmetic of the reciprocal prefixes (Paper proof + Finite certificate)

**Theorem C2.2.** $1/\alpha_K=Q_K/P_K$. Inversion moves the persistent poles into the numerator: $v_3(1/\alpha_K)=+K$ and $v_2=+3^K$ for $(b,c)=(2,3)$. The new denominators $P_K$ are coprime to $bc$, as Lemma C2.0(a) shows, so 3 never divides them. Consecutive denominators are coprime, by Lemma C2.0(b). For $\alpha(2,3)$:

| $K$ | $P_K$ | $\log_2P_K$ | $\operatorname{ord}_{P_K}(2)$ | window $3^{K+1}$ |
|---|---|---|---|---|
| 2 | $193$ (prime) | 7.6 | $96$ | 27 |
| 3 | $11\cdot47\cdot173\cdot1697$ | 27.2 | $4\,193\,360$ ($\approx2^{22}$) | 81 |
| 4 | $5\cdot23\cdot79990111\cdot891713556810277$ | 82.8 | $43\,589\,495\,581\,955\,416\,115\,220$ ($\approx2^{75}$) | 243 |

Factor primality is certified by deterministic Miller–Rabin, and each order is certified exact. For $K=2,\dots,7$ the script certifies $2^d\not\equiv1\pmod{P_K}$ for all $d\le3^{K+1}$, so that $\operatorname{ord}_{P_K}(2)>3^{K+1}$, and also $3^K-3\le\log_2P_K\le3^K+2K$.

**Recurring primes (exact).** For a prime $\ell\ge5$, Lemma C2.0(b) shows that the pair $(P_K\bmod\ell,\ 3^K\bmod\operatorname{ord}_\ell(4))$ evolves by a deterministic map on a finite set. Hence $\{K:\ell\mid P_K\}$ is an eventually periodic set, decidable for each $\ell$. Among the 166 primes $5\le\ell\le1000$, **154 divide $P_K$ for infinitely many $K$** (for example $5\mid P_K\iff4\mid K$ and $7\mid P_K\iff6\mid K$). The other **12 never divide any $P_K$**: $37, 73, 109, 181, 271, 379, 433, 577, 613, 757, 883, 937$, all $\equiv1\pmod9$ (a finite observation). For these 12 the script checks every automaton state, pre-period included, so they divide no $P_K$ with $K\ge1$ at all (12 checks). The automaton was checked against direct residues for 264 pairs $(\ell,K)$. So after inversion, prime divisors do recur periodically, but no prime persists across consecutive $K$. Every $P_K$ also carries a large cofactor that is not controlled.

### 2.3 The prefix-separated run theorem (Paper proof + Finite certificate)

**Theorem C2.3.** Let $b\ge2$, $c\ge2$, $\alpha=\alpha(b,c)$, let $M$ be an integer Möbius map with nonzero determinant, let $y=M(\alpha)$, and let $b'\ge2$ be a base. Let $\delta_K$ be the reduced denominator of $M(P_K/Q_K)$. Suppose that for all large $K$, $\delta_K$ divides no number $(b'-1)b'^n$. Then every constant run of $y$ in base $b'$ after $N$, and every escape-free stretch $[N,N+L]$, satisfies

```math
L\ \le\ \frac{c}{c-1}\,N+O_{b,b',c,M}(\log N).
```

Consequently $\chi_N(y)\ge\big(1/\log\lambda_c-o(1)\big)\log N$ with $\lambda_c=(2c-1)/(c-1)$, there are as many escapes, and $1-D_N(y;b')\gg(\log N)/N$.

*Proof.* A run after $N$ gives an integer $A$ with $|y-A/B|\le C\,b'^{-N-L}$, where $B=(b'-1)b'^N$ (Phase 26 Lemma 2.0 and Theorem 4.1). Pull back: $u/v=M^{-1}(A/B)$ has height $v\le C''B$ and $|\alpha-u/v|\le C'b'^{-N-L}$, since $M^{-1}$ has integer entries and is Lipschitz near $y$. If $u/v=P_K/Q_K$ then $A/B=M(P_K/Q_K)$, which forces $\delta_K\mid B$; this is excluded. So $|u/v-P_K/Q_K|\ge1/(vQ_K)$. Let $K$ be least with $(c-1)c^K\log b\ge N\log b'+C_0$; by Lemma C2.0(c) this guarantees $\tau_K\le1/(2vQ_K)$, and $K\to\infty$ as $N\to\infty$, so the hypothesis on $\delta_K$ applies for large $N$. Then $C'b'^{-N-L}\ge1/(2vQ_K)$ gives $L\log b'\le c^K\log b+O(K)$, and minimality of $K$ gives $c^K\log b\le\frac c{c-1}(N\log b'+O(1))$. Escapes are handled through Lemma 2.0(2) in the same way. The transition count follows from $t_{i+1}\le\lambda_ct_i+O(\log t_i)$, and the gap from the escape count as in Phase 26 Corollary 2.3. ∎

**Explicit base-$b$ constant for $y=1/\alpha(b,c)$.** For $b'=b$ one has $\delta_K=P_K$, and the hypothesis holds for every $K\ge2$, since $P_K$ is coprime to $b$ and $P_K>b-1$. Tracking constants (using $1/\alpha\le cb^c$, $8(b-1)\le b^4$ and $2(b-1)\alpha<1$):

```math
L\ \le\ M_N+\log_bM_N,\qquad M_N=\max\!\Big(c^2,\ \frac{c}{c-1}\,(N+c+4)\Big).
```

For $1/\alpha(2,3)$ in base 2 this reads $L\le\frac32(N+7)+\log_2(\frac32(N+7))$ once $\frac32(N+7)\ge9$. The script checks this inequality exactly, in the equivalent integer form $4^{L-M_N}\le M_N^2$ (where $2(L-M_N)\in\mathbb Z$), on all 2 512 runs of the first 5 000 certified binary digits.

**Corollary C2.3 (for $1/\alpha(2,3)$).** The hypothesis holds in every base $b'$ whose prime-to-6 part of $b'(b'-1)$ is a prime power or 1. Indeed, if the prime-to-6 part is 1, then $P_K\mid(b'-1)b'^n$ with $\gcd(P_K,6)=1$ forces $P_K=1$, which is false. Otherwise it is a power of one fixed prime $\ell\ge5$, which depends only on $b'$, so $P_K\mid(b'-1)b'^n$ forces $P_K=\ell^e$. Lemma C2.0(b) gives $P_K\equiv1\pmod{2^{E}}$ with $E=2\cdot3^{K-1}$. If $e$ is odd, then $v_2(\ell^e-1)=v_2(\ell-1)$, which is $<E$ for all large $K$. If $e$ is even, lifting the exponent gives $v_2(\ell^e-1)=v_2(\ell^2-1)+v_2(e)-1$, so $2^{E-v_2(\ell^2-1)+1}\mid e$, and for all large $K$ this makes $\ell^e\ge5^e>2^{3^K+2K}>P_K$. In a base $b'=2^x3^y$ the argument is shorter: $\gcd(P_K,b')=1$ turns $P_K\mid(b'-1)b'^n$ into $P_K\mid b'-1$, impossible once $P_K>b'$. So the hypothesis holds in **all bases $2^x3^y$ and all bases $2\le b'\le20$ except $11,14,15,20$**. There runs are at most $(\frac32+o(1))N$, and

```math
\chi_N\big(1/\alpha(2,3)\big)\ \ge\ \Big(\frac{1}{\log_2(5/2)}-o(1)\Big)\log_2N=(0.7564\ldots-o(1))\log_2N,
```

with as many escapes and $1-D_N\gg(\log N)/N$. In every other base, Möbius run transfer with $\mu=3$ gives runs at most $(2+o(1))N$ and $\chi_N\ge(0.6309\ldots-o(1))\log_2N$. The same theorem holds for $y=1/(1+b\alpha(b,p))$, where $\delta_K=p^Kb^{p^K-1}+P_K$ is coprime to $bp$. For $K\ge2$ one also has $\delta_K\equiv P_K\equiv1\pmod{b^{(p-1)p^{K-1}}}$, since $p^K-1\ge(p-1)p^{K-1}$; this is the analogue of the congruence used in Corollary C2.3. By Phase 26 Proposition 2.5, linear run bounds cap every such argument at order $\log N$.

**Dichotomy (classical contrast).** For $\alpha(2,3)$ itself in base 6, $\delta_K=Q_K=3^K2^{3^K}$ divides $5\cdot6^{3^K}$. The runs are then *prefix-explained*: after position $3^K$ the base-6 digits are those of $6^{3^K}\tau_K\approx(3/4)^{3^K}/3^{K+1}$, a zero run of length about $0.1606\cdot3^K$. This is certified for $K=4,5,6$ (at least $3^K/7$), and it makes $\alpha(2,3)$ non-normal in base 6, recovering Bailey–Borwein (2012). For $1/\alpha(2,3)$ in base 6 such runs are impossible by Corollary C2.3. *Finite measurements* (not evidence): over $N\ge100$, the largest observed ratio $L/N$ for $1/\alpha(2,3)$ is $11/123$ in base 2 and $2/103$ in base 6.

### 2.4 Exact barriers for full normality of $1/\alpha(2,3)$ (Paper proof + Finite certificate)

**Proposition C2.4.**

1. *Single-prefix barrier.* $|1/\alpha-Q_K/P_K|\asymp\tau_K/\alpha^2$, so $Q_K/P_K$ governs the digits up to $W_K=3^{K+1}-O(K)\le(3+o(1))\log_2P_K$. Since $\operatorname{ord}_{P_K}(2)>\log_2P_K$, each window contains at most $3+o(1)$ periods, and for $K=2,\dots,7$ it contains none, because $\operatorname{ord}>3^{K+1}$. A complete-period certificate would need the orbit segment $\{2^nQ_K/P_K\}$ of length $O(\log P_K)$ to be equidistributed. That is below the $P^\delta$ range of every known estimate (Korobov; Bourgain–Glibichuk–Konyagin). When the order is close to $\log_2P$, as for $P=2^\ell-1$, such orbits can be maximally clustered. Compare Stoneham's own prefixes: their prime-to-2 denominator is $3^K$, their window $2\cdot3^K$ equals $3\operatorname{ord}_{3^K}(2)$, and their orbit is the full unit group, which is exactly equidistributed. **Stoneham's window is comparable to its denominator; the reciprocal window is comparable to the logarithm of its denominator.**
2. *Dense-insertion barrier.* $1/\alpha(2,3)=24\,G(2^{-6})$ has prefixes with exactly controlled denominators $3^{N-1}$ (§3.4), but Theorem C3.5 applies: for all large $n$, no window after $n$ that a dense prefix governs contains a complete period.
3. *Moving polynomial barrier.* $1/\alpha=24\sum_{j\ge0}(-24\tau_1)^j$ with $1/193<24\tau_1<1/191$ (an enclosure). Each truncation is a polynomial in $\alpha$, normal by ST-01, but it matches $1/\alpha$ only through about $7.58(J+1)$ binary digits. At position $n$ one needs $J\gtrsim n/7.58$. The power $\tau_1^J$ has leading 3-adic denominator $3^{2J}$, but the factor $24^{J+1}$ in the $J$-th term $24(-24\tau_1)^J$ cancels $3^{J+1}$, so each new term inserts a 3-adic denominator of order $3^{J-1}$ every $\approx7.58$ digits, consistent with the $3^{N-1}$ of Theorem C3.4(2). This is the dense-insertion barrier again, and ST-01 supplies no rate uniform in the degree.
4. *Ridout barrier.* By Lemma 2.0, runs of $1/\alpha$ are equivalent to small values of $|A\alpha-(b-1)b^N|$. Sublinear runs are therefore equivalent to a $b$-adic Ridout property $\min_A|A\alpha-(b-1)b^N|\ge b^{-o(N)}$, the analogue of Phase 26 Proposition 2.6. Ridout's theorem covers algebraic numbers only, and $\alpha$ is transcendental.

The two faces in (1) and (2) are exact: approximants with controlled denominators have exponential periods, and approximants with long windows have uncontrolled denominators. Full normality, simple normality, $D^+<1$ and $1/\alpha(2,3)\notin K_2$ all remain **Open**.

**Mahler functional equation (exact).** $\Phi=1/F$ satisfies $\Phi(z)=p\Phi(z^p)/(pz\Phi(z^p)+1)$, so $\Phi(1/b)=M_0M_1\cdots(\Phi(b^{-p^K}))$ with $M_k=\begin{pmatrix}pb^{p^k}&0\\p&b^{p^k}\end{pmatrix}$. Evaluating at $\Phi_K=\infty$ reproduces $1/F_K(1/b)$ exactly (12 checks). The prefix recursion is this chain, and Padé approximants of the degree-one Mahler equation give nothing beyond exponent $p$.

---

## 3. C3 — The reciprocal Stoneham coefficient theorem

### 3.1 Integrality and the exact denominator (Paper proof + Finite certificate)

**Theorem C3.1.** Let $c\ge2$ be any integer. Then

```math
A(cu)=1+u+\sum_{j\ge2}c^{\,d_j-j}u^{d_j}\in\mathbb Z[[u]],\qquad A(cu)\equiv1+u\pmod c,
```

so $G(cu)=\sum h_nu^n\in\mathbb Z[[u]]$ with $h_n=c^ng_n$ and $G(cu)\equiv(1+u)^{-1}\pmod c$:

```math
c^n g_n\in\mathbb Z,\qquad c^n g_n\equiv(-1)^n\pmod c\qquad(n\ge0).
```

Since $(-1)^n$ is a unit modulo every prime dividing $c$, **the reduced denominator of $g_n$ is exactly $c^n$**; for prime $p$, $v_p(g_n)=-n$. The $h_n$ satisfy the lacunary integer recursion

```math
h_0=1,\qquad h_n=-\sum_{j\ge1,\ d_j\le n}c^{\,d_j-j}\,h_{n-d_j}\qquad(n\ge1).
```

*Proof.* $d_1=1$, and $d_j-j\ge1$ for $j\ge2$ because $d_2=c+1>2$ and $d_{j+1}-d_j=c^j\ge2$. Comparing coefficients in $A(cu)G(cu)=1$ gives the recursion, and reducing it modulo $c$ gives $h_n\equiv-h_{n-1}$. ∎ Checked for $c\in\{2,3,5,7,11,13,4,6,9,10,12,15\}$ and $n\le300$: 3 612 congruences and 3 612 exact reduced denominators, plus 1 127 explicit convolutions $A\cdot G=1$. For $p=3$ the sequence begins $h=(1,-1,1,-1,-8,17,-26,35,37,-190,\dots)$, with $h_n=-h_{n-1}-9h_{n-4}-3^{10}h_{n-13}-3^{36}h_{n-40}-\cdots$.

### 3.2 Higher congruences (Paper proof + Finite certificate)

**Theorem C3.2.**

1. For odd primes $p$: $\min_{j\ge2}(d_j-j)=p-1$, so $A(pu)\equiv1+u\pmod{p^{p-1}}$ and $h_n\equiv(-1)^n\pmod{p^{p-1}}$.
2. $A(pu)\equiv1+u+p^{p-1}u^{p+1}\pmod{p^{p^2+p-2}}$, whence
   ```math
   h_n\equiv(-1)^n\bigl(1-p^{p-1}(n-p)_+\bigr)\pmod{p^{2p-2}} .
   ```
   This is sharp: modulo $p^p$, $h_{p+1}\not\equiv(-1)^{p+1}$.
3. For $p=2$: $A(2u)\equiv1+u+2u^3\pmod 8$, and $h_n\equiv1\pmod4$ for every $n\ge2$.
4. For each $k$, $h_n\bmod p^k$ is an eventually periodic linear recurrence, since $A(pu)\bmod p^k$ is a polynomial. Observed eventual periods on $[450,900]$: for $p=3$, $2,2,6,18$ ($k=1..4$); for $p=5$, $2,2,2$ ($k\le3$); for $p=2$, $1,1,2,4,8$ ($k=1..5$).

*Proof of (2).* $G(pu)=\sum_k(-\varepsilon u^{p+1})^k(1+u)^{-k-1}$ with $\varepsilon=p^{p-1}$. Truncate modulo $\varepsilon^2$, and use $[u^n]\,u^{p+1}(1+u)^{-2}=(-1)^{n-p-1}(n-p)$. For $p=2$ the same expansion modulo 4 gives $h_n\equiv(-1)^n(2n-3)\equiv1$. ∎ Checked: 1 505 + 1 505 congruences for $p\le13$ and $n\le300$, 5 sharpness checks, 299 checks for $p=2$, and 12 periods.

### 3.3 Analytic behaviour (Paper proof + Finite certificate)

**Theorem C3.3.**

1. *($c\ge3$.)* $\sum_{n\ge0}|g_n|\le(c-1)/(c-2)$. So $G$ converges absolutely on $|u|\le1$, and $A$ has no zero there, with $|A|\ge(c-2)/(c-1)$. The radius of convergence of $G$ is exactly 1: $A$ has the natural boundary $|u|=1$ by Hadamard's gap theorem, and $1/G=A$ would continue across any arc where $G$ did, since $|G|\ge(c-1)/c$. Hence $\limsup|h_n|^{1/n}=c$, while $|g_n|\ge c^{-n}$ because $h_n\ne0$.
2. *($c=2$.)* Here $\sum2^{-j}=1$ and every $d_j=2^j-1$ is odd, so $A(-1)=0$ and the radius is exactly 1. $A$ has no zero in $|u|<1$. On $|u|=\frac12$, $|A|\ge1-\sum_j2^{-(2^j+j-1)}>7177/10000$, so $|g_n|\le\frac{10000}{7177}2^n$, and $G(1/b)$ converges for every $b\ge3$.

*Proof of the $\ell^1$ bound (elementary, Lean-ready).* From the recursion, $|g_n|\le\sum_{j\ge1}c^{-j}|g_{n-d_j}|$. Summing over $1\le n\le N$ gives $s_N-1\le s_N\sum_{j\ge1}c^{-j}=s_N/(c-1)$, so $s_N\le(c-1)/(c-2)$. ∎ Checked: 2 709 exact partial-sum bounds and 2 709 nonvanishing checks over 9 values of $c$; 301 Cauchy checks and 118 checks of $A(-1)$ for $c=2$. *Finite measurements:* the largest $|g_n|$ over $100<n\le300$ is $0.1375$ for $p=2$, $0.0041$ for $p=3$ and $0.0016$ for $p=5$. Thus $|g_n|$ is **not** of size $p^{-n}$: the coefficients carry exact $p$-adic denominators but do not decay like them.

### 3.4 Shifted prefixes at $u=b^{-(c-1)}$ and the reciprocal of $\alpha$ (Paper proof + Finite certificate)

**Theorem C3.4.** Let $u=b^{-(c-1)}$, $S_N=\sum_{n\le N}g_nu^n$ and $y=G(u)$.

1. $bF(1/b)=A(u)=1+b\alpha(b,c)$, so $y=1/(1+b\alpha(b,c))$. Moreover $\alpha(b,c)=(1+b^c\alpha(b^c,c))/(cb^c)$, so
   ```math
   \frac1{\alpha(b,c)}=c\,b^c\,G\!\left(b^{-c(c-1)}\right),\qquad \frac1{\alpha(2,3)}=24\sum_{n\ge0}h_n\,192^{-n}.
   ```
2. $J_N=c^Nb^{(c-1)N}S_N\in\mathbb Z$, with $J_N\equiv(-1)^N\pmod c$ and $J_N\equiv h_N\pmod{b^{c-1}}$. So the shifted prefix $b^{(c-1)N}S_N$ has reduced denominator **exactly $c^N$**. For $1/\alpha(b,p)$ with $p$ prime, apply this in the base $b^p$: the shifted dense prefix $b^{p(p-1)N}\cdot pb^p\sum_{n\le N}g_nb^{-p(p-1)n}$ equals $b^pJ'_N/p^{N-1}$, where $J'_N\equiv(-1)^N\pmod p$. **If $p\nmid b$ and $N\ge1$**, its denominator is exactly $p^{N-1}$. Both hypotheses are needed: in general the denominator is $p^{\max(0,\,N-1-p\,v_p(b))}$, so the prefix is an integer for $N=0$, and also for $b=p=3$, $N=2$.
3. $|y-S_N|\le u^{N+1}/(c-2)$ for $c\ge3$, and $|y-S_N|\le\frac{10000}{7177}(2u)^{N+1}/(1-2u)$ for $c=2$, $b\ge3$.
4. *Periods.* For an odd prime $p\nmid b$ with $t=\operatorname{ord}_p(b)$ and $s=v_p(b^t-1)$, $\operatorname{ord}_{p^N}(b)=t\,p^{\max(0,N-s)}$ (lifting the exponent). For odd $b$: $\operatorname{ord}_{2^N}(b)=2^{\max(0,N-v_2(b-1))}$ if $b\equiv1\pmod 4$, and $2^{1+\max(0,N-1-v_2(b+1))}$ if $b\equiv3\pmod4$ ($N\ge2$).

Checked:

- 80 truncated identities;
- 410 enclosures $|y-S_N|\le$ tail for 10 pairs $(p,b)$, with $N\le40$;
- $4\times410$ checks: integrality of $J_N$, $J_N$ modulo $p$, the exact shifted denominator $p^N$, and $J_N$ modulo $b^{p-1}$;
- 722 checks for $1/\alpha(b,p)=pb^pG(b^{-p(p-1)})$: 20 identities, 305 enclosures, 300 denominators $p^{N-1}$ ($p\nmid b$, $N\ge1$), 61 checks of $24\sum h_n192^{-n}$, and 36 checks of the general denominator $p^{\max(0,N-1-p\,v_p(b))}$ for $(p,b)\in\{(3,2),(3,3),(3,6),(5,5)\}$ and $0\le N\le8$;
- 456 LTE orders and 200 orders modulo $2^N$.

For example $y(3,2)=0.922707248228561097\ldots$.

### 3.5 The dense-insertion barrier (Paper proof; Objective 4)

**Theorem C3.5.** Let $p\nmid b$ be prime. Take either $y=1/(1+b\alpha(b,p))$ with the dense prefixes $S_{N'}=\sum_{n\le N'}g_nb^{-(p-1)n}$, or $y=1/\alpha(b,p)$ with the dense prefixes $pb^p\sum_{n\le N'}g_nb^{-p(p-1)n}$. Say that a prefix *governs $W$ digits after position $n$* when $|y-S_{N'}|<b^{-n-W}$. The base-$b$ expansion of $S_{N'}$ is eventually periodic: its periodic part starts by position $\kappa_0N'$, where $\kappa_0=p-1$ (respectively $p(p-1)$), and has exact period $\operatorname{ord}_{p^{N'}}(b)$ (respectively $\operatorname{ord}_{p^{N'-1}}(b)$), by Theorem C3.4(2). There is $n_0(b,p)$ such that for all $n\ge n_0$ and all $N'$, no window after $n$ governed by a dense prefix contains a complete period of that prefix's periodic part.

*Proof.* $y$ is irrational with $\mu(y)=p$ (Theorem C2.1(a),(c); $\mu(y)\le3$ if $p=2$). The reduced denominator of $S_{N'}$ is at least $p^{N'-1}$ and at most $p^{N'}b^{\kappa_0N'}$ (Theorem C3.4(2)). Fix $\mu'>\mu(y)$. There is $s_0$ with $|y-r/s|\ge s^{-\mu'}$ for all fractions with $s\ge s_0$; choose $N_{\rm small}\ge1$ with $p^{N_{\rm small}}\ge s_0$.

- *$N'>N_{\rm small}$.* A window of length $W$ after $n$ governed by $S_{N'}$ satisfies $b^{-n-W}>|y-S_{N'}|\ge(p^{N'}b^{\kappa_0N'})^{-\mu'}$, that is, $n+W<\mu'\kappa N'$ with $\kappa=\kappa_0+\log_bp$. A complete period inside the window needs $n+W\ge W\ge\operatorname{ord}$. For odd $p$, Theorem C3.4(4) gives $\operatorname{ord}\ge tp^{N'-1-s}$; the exponent $N'-1$ covers the smaller modulus $p^{N'-1}$ of $1/\alpha$. For $p=2$ the odd-prime law does not apply. Instead the 2-adic law of C3.4(4) gives $\operatorname{ord}_{2^M}(b)\ge2^{M-s_2}$ for every $M\ge0$, with $s_2=v_2(b^2-1)$, so $\operatorname{ord}\ge2^{N'-1-s_2}$. Then $tp^{N'-1-s}<\mu'\kappa N'$ (respectively $2^{N'-1-s_2}<\mu'\kappa N'$) bounds $N'\le N_1$, and therefore $n<\mu'\kappa N_1$.
- *$N'\le N_{\rm small}$.* These are finitely many prefixes, including $N'=0$ and, for $1/\alpha$, $N'=1$, where the shifted prefix is an integer and the period is degenerate. Since $y$ is irrational, each $|y-S_{N'}|$ is positive, and a governed window ($W\ge1$) needs $n<-\log_b|y-S_{N'}|$.

So $n_0:=\max\big(\mu'\kappa N_1,\ \max_{0\le N'\le N_{\rm small}}\lceil-\log_b|y-S_{N'}|\rceil+1\big)$ works. ∎

Exact orders illustrate the gap: $\operatorname{ord}_{3^N}(2)=2\cdot3^{N-1}$ equals $162$, $39\,366$, $2\,324\,522\,934$ and $8\,105\,110\,306\,037\,952\,534$ for $N=5,10,20,40$. The windows, by contrast, are linear in $N$. So $1/(1+b\alpha(b,p))$ and $1/\alpha(b,p)$ hit a **linear-window / exponential-period barrier**. The $p$-adic structure of the $h_n$ (C3.2) concerns their residues, not the real size of the tails, and windows of length $O(N)$ leave no room for short-orbit cancellation.

---

## 4. C4 — The normalized reciprocal transform $C_{p,b}$

### 4.1 Construction (Paper proof + Finite certificate)

Let $p\nmid m$, $z=b^{-(p-1)}$, and $L_m=\sum_{j\ge0}1/(mp^jb^{mp^j})=T_{b,p,m}$, normal in base $b$ for odd $p\nmid b$ by ST-08. Then

```math
L_m=\frac{F(b^{-m})}{m}=\frac{1+b^m\alpha(b^m,p)}{m\,b^m},\qquad m\,b^mL_m=A(z^m),\qquad \frac1{m\,b^mL_m}=G(z^m),
```

since $mp^j-m=(p-1)m\,d_j$. Every $n\ge1$ is uniquely $mc^j$ with $c\nmid m$, for every $c\ge2$, so $\ln\frac{b}{b-1}=\sum_{c\nmid m}L_m^{(c)}$; at $b=2$ this is $\ln2=\sum_{p\nmid m}L_m$. Checks: 7 bijections up to 3000, 3 exact $\ln2$ truncation identities, and 80 identities for $mb^mL_m=A(z^m)$.

### 4.2 Absolute convergence and the Lambert form (Paper proof + Finite certificate)

**Theorem C4.2.** For $c\ge3$, and for $c=2$ with $b\ge3$,

```math
C_{c,b}=\sum_{c\nmid m}\Big(1-\frac1{m\,b^mL_m}\Big)=-\sum_{n\ge1}g_n\Big(\frac{z^n}{1-z^n}-\frac{z^{cn}}{1-z^{cn}}\Big)=\sum_{r\ge1}c_rz^r,\qquad c_r=-\sum_{n\mid r,\ c\nmid r/n}g_n .
```

*Proof.* $\sum_{m}\sum_{n\ge1}|g_n|z^{mn}\le\frac1{1-z}\sum_{n\ge1}|g_n|z^n<\infty$, by Theorem C3.3 (for $c=2$ use $|g_n|\le\frac{10000}{7177}2^n$ and $2z<1$). So Fubini applies, and $\sum_{c\nmid m}w^m=\frac w{1-w}-\frac{w^c}{1-w^c}$. ∎ The formal identity is checked to degree 80 for $c\in\{2,3,5\}$ (240 coefficients).

### 4.3 Exact $c$-adic denominators (Paper proof + Finite certificate)

**Theorem C4.3.** For every $r\ge1$: $c^rc_r\in\mathbb Z$, $c^rc_r\equiv(-1)^{r+1}\pmod c$, and **the reduced denominator of $c_r$ is exactly $c^r$**. For $c\ge3$, $|c_r|\le1/(c-2)$.

*Proof.* $c^rc_r=-h_r-\sum_{n\mid r,\,n<r,\,c\nmid r/n}c^{r-n}h_n\equiv-h_r\equiv(-1)^{r+1}\pmod c$. The bound follows from $|c_r|\le\sum_{n\ge1}|g_n|\le(c-1)/(c-2)-1$. ∎ Checked for $c\in\{3,5,7,2,4,9,15\}$ and $r\le300$: $3\times2\,100$ congruence and denominator checks, plus 1 800 bounds.

### 4.4 Enclosures and shifted prefixes (Finite certificate)

Two independent routes, the Lambert series with a rigorous tail and the direct sum over $m$ with rigorous tails in $n$ and $m$, give overlapping enclosures of width below $10^{-30}$ (21 enclosure checks):

| $(p,b)$ | $C_{p,b}$ |
|---|---|
| $(3,2)$ | $0.099354181554147684854912533614\ldots$ |
| $(5,2)$ | $0.013178211667834060622160962050\ldots$ |
| $(3,4)$ | $0.021715585779907239718649266275\ldots$ |
| $(3,10)$ | $0.003355595828882491536819715838\ldots$ |
| $(5,3)$ | $0.002493917398168224010979099118\ldots$ |
| $(2,3)$ | $0.170152249660200326710386107999\ldots$ |
| $(2,5)$ | $0.096711132949594137794451843411\ldots$ |

The shifted Lambert prefixes $J'_R=p^Rb^{(p-1)R}\sum_{r\le R}c_rz^r$ are integers with $J'_R\equiv(-1)^{R+1}\pmod p$ (420 + 420 checks). So the shifted Lambert prefix has denominator exactly $p^R$ and period $\operatorname{ord}_{p^R}(b)$.

### 4.5 Status (Open, with exact reasons)

- **Irrationality of $C_{p,b}$ is Open.** The natural integers are $E_R=p^Rb^{(p-1)R}(C-S'_R)=\sum_{k\ge1}(p^{R+k}c_{R+k})(z/p)^k$. The digits $p^{R+k}c_{R+k}\equiv\pm1\pmod p$ can be as large as $p^{R+k}$, so $E_R$ is not small and no Liouville-type contradiction is available. This is the dense-insertion phenomenon of C3.5 once more. No irrationality exponent of $C_{p,b}$ is known, so for $C_{p,b}$ Theorem C3.5 holds only for the *certified* windows: the tail bound certifies $p-1+O(1)$ digits beyond $(p-1)R$, against a period of order $p^R$.
- **No distributional theorem** (normality, simple normality, $D^+<1$, or membership in $K_b$) is proved for $C_{p,b}$.
- **Classifying $C_{p,b}$ would not classify $\ln2$.** $C_{p,b}$ is one linear functional of the reciprocals $1/L_m$, while $\ln2=\sum L_m$ is a functional of the $L_m$ themselves.
- *Remark.* The terms with $p\mid m$, omitted from $C_{p,b}$, are reciprocals of dilated Stoneham numbers: $G(z^{pm'})=1/(pb^{pm'}\alpha(b^{m'},p))$, by Theorem C3.4(1) applied to the base $b^{m'}$.

---

## 5. C5 — Transformation algebras

### 5.1 Closure matrix

Key: ✓ closed (theorem), ✗ not closed (counterexample), "Ext" = the counterexample uses an External input. Here $z=\sum_k2^{-k!}\in M_2$, $E_b=\prod(1-b^{-k})$, and "Cantor" denotes a homogeneous self-similar set $C$ avoiding one digit (or one aligned $k$-block for $b=2$), with its natural measure.

| Operation | Normal | Simply normal | Disjunctive | $D^+<1$ | $K_b$ |
|---|---|---|---|---|---|
| Rational affine $x\mapsto rx+s$ | ✓ (Wall 1949) | ✗ $x=\frac13+z$, $3x-1=3z\in K_2$ | **✓ (Prop. C5.2)** | ✗ $E_2+\frac13\mapsto E_2$ (GF-05); $E_b/d\mapsto E_b$ (GF-16) | ✗ $E_2\mapsto E_2+\frac13$; $E_b\mapsto E_b/d$ (GF-16(1)). ✓ for $r=A/b^k$, $s\in\mathbb Z[1/b]$ |
| Polynomials, $\deg\ge2$ | ✗ Ext: $x=\sqrt{1+t}$, $t\in C$ | ✗ $(3x-1)^2=9z^2\in K_2$ | ✗ Ext: as for normality | ✗ $(3x-1)^2=9z^2$ | ✗ GF-08 (squaring) |
| Rational functions (nonpolynomial) | ✗ GF-16(3) | ✗ GF-45, $b\ge3$ | ✗ Ext: $1/(1+t)$, $t\in C$ | ✗ GF-45 | ✗ GF-16(3), GF-45 |
| Inversion $x\mapsto1/x$ | ✗ GF-16(3): normal $1/x\mapsto x\in K_b$ | ✗ GF-45 ($\alpha=0$): $x\in M_b$, $b\ge3$ | ✗ Ext (as above) | ✗ GF-45: $D_\infty=\alpha\mapsto K_b$ | ✗ GF-45: $K_b\ni x\mapsto$ any $D_\infty\in[0,1]$ |
| Products $xy$ of algebraically independent $x,y$ that both have the property | ✗ Prop. C5.3 | ✗ Prop. C5.3 | ✗ Prop. C5.3 | ✗ Prop. C5.3 | ✗ GF-08 + sparse perturbation (notes) |
| Algebraic functions | ✗ (contains inversion) | ✗ | ✗ | ✗ | ✗ |
| Analytic functions | ✗ (contains inversion) | ✗ | ✗ | ✗ | ✗ |
| Infinite compositions / limits | ✗ normal $\to$ $b$-adic rational | ✗ | ✗ | ✗ | ✗ $b$-adic truncations $\to$ normal |
| *(Sums, for comparison)* | ✗ CR-03 (kernel-verified) | — | — | — | — |

**Positive results on special classes.**

- Polynomials in one Stoneham number are normal (ST-01), as are products along one prime axis (ST-02) and the GF-11 power schedules.
- Products of two independent Stoneham numbers have $D^+<1$ and are transcendental (ST-07).
- Rational functions of degree $d<c$ in Stoneham numbers have finite irrationality exponent and linear runs (C2.1(d)).
- **On the computable sets of GF-54 every algebraic function preserves absolute normality (Theorem C5.B)**, and so does every countable analytic family (C5.B′).

*Notes on the cells.*

- **Simply normal, affine.** $\{2^nz\}\to0$ along a density-one set of $n$, and $\{2^n/3\}\in\{\frac13,\frac23\}$ lies at distance $\frac16$ from the digit boundaries. So $x=\frac13+z$ has binary digit frequencies $\frac12$, while $3x-1=3z\in M_2$ has digit 0 with density 1. This is a finite illustration with 2 exact checks; the proof is elementary.
- **$K_b$, affine.** Let $D_N(z)\to1$. Then a proportion $\to1$ of the orbit lies in arcs $J_N$ with $|J_N|\to0$, and $\times A$ maps them into arcs of length $A|J_N|$. Division by $b^k$ is a shift, and translation by $\mathbb Z[1/b]$ leaves the orbit eventually unchanged.
- **Polynomials, $D^+<1$.** By GF-05, $D_N(\frac13+z)\to\frac23$. Then $(3x-1)^2=9z^2$, where $z^2$ is a sparse integer series, so $9z^2\in K_2$ by GF-01.
- **Inversion, simply normal.** Elements of $M_b$ have digits in $\{0,b-1\}$ with density 1 when $b\ge3$. No base-2 witness is recorded here.
- **Products, $K_b$.** GF-08 gives the Moser–de Bruijn factors $U,V\in K_b$ (with $r\ge2$): sparse integer series with support counts $O(\sqrt X)$ and $UV=b^r/(b^r-1)\notin K_b$. These $U,V$ are algebraically dependent, since $UV\in\mathbb Q$, so perturb them by sparse digits. For $S\subseteq\mathbb Z_{\ge2}$ put $\varepsilon_S=\sum_{k\in S}b^{-k!}$; the map $S\mapsto\varepsilon_S$ is injective. Let $U'=U+\varepsilon_{S_1}$ and $V'=V+\varepsilon_{S_2}$. Each of $\varepsilon_S$, $U\varepsilon_{S_2}$, $V\varepsilon_{S_1}$ and $\varepsilon_{S_1}\varepsilon_{S_2}$ is an integer series with polynomially bounded coefficients and support count $O(\sqrt X\log X)=o(X/\log X)$, so it lies in $K_b$ (GF-13). $K_b$ is closed under addition, because GF-05 gives $D_N(y+z)\ge D_N(y)-(1-D_N(z))$. Hence $U',V'\in K_b$ and $U'V'-UV\in K_b$, and GF-05 again gives $D_N(U'V')-D_N(UV)\to0$, so $U'V'\notin K_b$. Only countably many $S_1$ make $U'$ algebraic. For a transcendental $U'$, only countably many $S_2$ make $V'$ algebraic over $\mathbb Q(U')$. Any other choice gives algebraically independent $U',V'\in K_b$ with $U'V'\notin K_b$.
- **Ext cells.** These use polynomial Fourier decay of $C^2$ images $g_*\nu$ ($g''\neq0$) of homogeneous self-similar measures (Kaufman 1984; Mosquera–Shmerkin 2018, quoted and not re-verified), together with Davenport–Erdős–LeVeque (1963). For $\nu$-a.e. $t\in C$, $g(t)$ is absolutely normal, while $t$ is not disjunctive. Take $g=\sqrt{1+t}$, so that $g^2-1=t$, or $g=1/(1+t)$, the inverse of the non-disjunctive number $1+t$.
- **Limits.** Normal $x_K=r+y/K$ converges to a $b$-adic rational $r\in K_b$, and $b$-adic truncations ($\in K_b$) converge to any normal $y$. A more interesting instance is $1/\alpha(2,3)=\lim P_J(\alpha)$ with every $P_J(\alpha)$ normal (C2.4(3)); there the status of the limit is **Open**.

**Proposition C5.2 (disjunctivity is closed under rational affine maps; Paper proof, self-contained and elementary).** If $x$ is disjunctive in base $b$, so is $(A/D)x+s$, for $A\in\mathbb Z\setminus\{0\}$, $D\ge1$ and $s\in\mathbb Q$. The statement may well be classical; priority is provisional (§7).

*Proof.* Disjunctivity is equivalent to density of the orbit $\{b^nx\}$.

- *Residue classes.* For every modulus $P$ and residue $j$, the suborbit with $n\equiv j\pmod P$ is dense. Given a word $w$, take $k$ with $\gcd(|w|+k,P)=1$; the occurrences of $w$ inside one occurrence of $(w0^k)^P$ then cover all residues modulo $P$.
- *Translation by $s$.* $\{b^ns\}$ is constant on each residue class modulo its eventual period, so each suborbit is merely translated.
- *Multiplication by $A$.* $t\mapsto At$ is a continuous surjection of the circle, so it maps dense sets to dense sets.
- *Division by $D$.* Let $\hat S$ be the orbit closure of $x/D$. It is closed and $T_b$-invariant, and $D\hat S\supseteq\overline{\{b^nx\}}=\mathbb T$. If $\hat S\neq\mathbb T$, it misses some open cylinder $I_w$. By invariance, $T_b^nt\notin I_w$ for every $t\in\hat S$ and $n\ge0$. So the expansion of $t$ avoids $w$ at every position, unless some $T_b^nt$ is the left endpoint of $I_w$, which forces $t\in\mathbb Z[1/b]$. Hence $\hat S\subseteq X_w\cup\mathbb Z[1/b]$, where $X_w$ is the set of points whose expansion avoids $w$ at every position. $X_w$ is covered by $(b^{|w|}-1)^n$ intervals of length $b^{-n|w|}$, so it is Lebesgue-null, and $\mathbb Z[1/b]$ is a countable null set. So $\hat S$ is null, and hence so is $D\hat S$. This contradicts $D\hat S=\mathbb T$. ∎

**Proposition C5.3 (products; Paper proof, elementary + Borel).** Fix the non-disjunctive Liouville number $z=\sum_kb^{-k!}\in M_b$. For Lebesgue-a.e. $x\in[1,2]$, both $x$ and $y=z/x$ are normal: $t\mapsto z/t$ is a diffeomorphism, so it preserves null sets. They are algebraically independent, because $x$ algebraic over $\mathbb Q(z)$ is a countable condition. Yet $xy=z$ is non-disjunctive, not simply normal and in $K_b$.

### 5.2 Bonus: rational and algebraic functions on computable badly approximable points

**Proposition C5.1 (poles do lie in $F_M$; exact).** $R=1/(X^2+X-1)$ has its pole at $(\sqrt5-1)/2=[0;1,1,1,\dots]\in F_1$. Indeed $Q(F_n/F_{n+1})=(-1)^{n+1}/F_{n+1}^2$ by Cassini's identity (199 checks). Among the 272 even block words of lengths 2 and 4 over $\{1,\dots,4\}$, the closed cylinder meets the pole **iff all digits are 1**, as Sturm counts of the composed denominators show. So pole avoidance is necessary, and it must be built into the construction.

**Definition (admissibility data).** A real function $f\in C^2([0,1])$ has admissibility data $\mathfrak D(f)=(M_f,L_f,k_f,C_f,\kappa_f,r_f,\delta_f)$ if:

- (a) $0<\sup|f'|\le M_f$ and $\sup|f''|\le L_f$;
- (b) for $0<\delta\le1$, the set $\{|f'|<\delta\}$ is covered by at most $k_f$ intervals of length at most $C_f\delta^{\kappa_f}$, with $0<\kappa_f\le1$;
- (c) for $0<\delta\le\delta_f$, each of $\{f'\ge\delta\}$ and $\{f'\le-\delta\}$ has at most $r_f$ components.

The data are *rational* when $M_f,L_f,C_f,\delta_f\in\mathbb Q_{>0}$, $k_f,r_f\in\mathbb Z_{\ge1}$ and $\kappa_f=1/D$ with $D\in\mathbb Z_{\ge1}$. All data produced below are rational, and rationality is what makes $\bar C(f)$ computable in Theorem C5.A.

**Theorem C5.A (Fourier decay for admissible functions; Paper proof).** Let $\mu$ be a GF-46/GF-54 block measure in Regime A (no external input) or Regime B (Weil–Estermann). For every $f$ with rational data $\mathfrak D(f)$ there are rational $\bar C(f)$ and $\eta=\min\{m_{\rm lin},2\alpha s,s\theta\kappa_f,m_A/2,m_B/4\}>0$ with $|\int e(\xi f)\,d\mu|\le\bar C(f)(1+|\xi|)^{-\eta}$. Both are computable from $\mathfrak D(f)$.

*Proof.* This is GF-46 Theorem 2.3 in its $r\ge2$ branch ($\theta>0$, $\delta=|\xi|^{-\theta}$) with the following substitutions; in effect the proof uses only the data $\mathfrak D(f)$ listed above.

- *Step 1.* The excised set is covered by $k_f$ intervals of length $C_f\delta^{\kappa_f}$, so it has mass at most $k_fC_FC_f^s|\xi|^{-s\theta\kappa_f}+4k_f|\xi|^{-2\alpha s}$. In the rational constant, $C_f^s$ is replaced by its rational upper bound $\max(1,C_f)$ (as $0<s<1$).
- *Step 2.* $|(f\circ T_{\mathbf a})''|\le(L_f+2M_f)R_1^{-2}$.
- *Step 3.* $U=M_f|\xi|R_1^{-2}$.
- *Step 4.* $\Delta'=L_f|\xi|R_1^{-4}$ and $|F_q'|\le2(M+1)B_0L_f\delta^{-1}$, with at most $r_f$ components. The modular-hyperbola count, which uses $pq'\equiv-1\pmod q$, depends only on $\mu$.
- *Step 5.* Constants as before, with $(r+1)\to(r_f+1)$ and $M_P,L_P\to M_f,L_f$, plus $|\xi|\ge\delta_f^{-1/\theta}$. This is enforced by the extra integer $X_6=\max(1,\lceil\delta_f^{-1}\rceil)^{\lceil1/\theta\rceil}\ge\delta_f^{-1/\theta}$ in the threshold, $\bar\xi_0(f):=\max(16,X_1,\dots,X_6)$.

For the GF-46/GF-54 regimes, the five inequalities (2.5) hold at the midpoint parameters and $\eta>0$ for every $\kappa_f=1/D$ with $D\le60$ (480 exact checks). For example $\eta=1/4864$ at $s=18/19$ and $\eta=1/4896$ at $s=46/51$ (with $\kappa_f\ge1/2$), and the GF-54 midpoints $(33/76,11/304)$ and $(27/68,43/816)$ are reproduced. ∎

**Lemma C5.A′ (algebraic branches are admissible; Paper proof + Finite certificate).** Let $G\in\mathbb Q[X,Y]$ be irreducible with $\deg_X G,\deg_Y G\ge1$, put $d=\deg_YG$, and suppose its leading coefficient $a_d(X)$ and its discriminant $\operatorname{Disc}_YG$ have no zero on $[0,1]$. Then every real branch $g$ on $[0,1]$ is nonconstant and has rational data $\mathfrak D(g)$, computable from $G$. Let $B$ be a rational Cauchy bound for the complex roots of $G(t,\cdot)$, uniform in $t\in[0,1]$, and let $e_X$ be the formal $Y$-degree of $G_X$.

- (a) *($M_g$, $L_g$.)* The roots $y_1,\dots,y_d$ of $G(t,\cdot)$ satisfy $|G_Y(t,g)|\ge|a_d|^{2-d}\sqrt{|\operatorname{Disc}|}\,\big/\,(2B)^{\binom{d-1}2}$, since $|a_d|\,\big/\,|a_d|^{d-1}=|a_d|^{2-d}$. Sturm sequences certify that $a_d$ and $\operatorname{Disc}_YG$ have no zero on $[0,1]$. So a dyadic grid search with a Lipschitz bound terminates and gives rationals $\ell_a,\ell_D>0$ with $|a_d|\ge\ell_a$ and $|\operatorname{Disc}_YG|\ge\ell_D$ on $[0,1]$; take a rational $r_D>0$ with $r_D^2\le\ell_D$. The factor $|a_d|^{2-d}$ uses the lower bound $\ell_a$ when $d=1$, is $1$ when $d=2$, and uses a rational upper bound $u_a\ge\sup|a_d|$ when $d\ge3$. This gives a rational lower bound for $|G_Y(t,g)|$, and then rational $M_g$ and $L_g$ from $g'=-G_X/G_Y$ and $g''=-(G_{XX}+2G_{XY}g'+G_{YY}g'^2)/G_Y$.
- (b) *($k_g$, $C_g$, $\kappa_g$.)* $\rho=\operatorname{Res}_Y(G,G_X)\not\equiv0$: otherwise $G\mid G_X$ in $\mathbb Q(X)[Y]$, forcing $G=a(X)G_0(Y)$, which is excluded. The formal-degree identity $\rho=a_d^{e_X}\prod_iG_X(t,y_i)$ and $G_X(t,g)=-g'G_Y(t,g)$ give $|\rho(t)|\le C|g'(t)|$, with a rational $C\ge\sup|a_d|^{e_X}\cdot\sup|G_Y|\cdot\sup|G_X|^{d-1}$ (suprema over $t\in[0,1]$, $|y|\le B$). Put $D=\deg\rho$ and $\kappa_g=1/\max(1,D)$.
  - If $D\ge1$, write $\rho=\lambda\prod_{i=1}^D(t-\tau_i)$. Then $|g'(t)|<\delta$ forces $|t-\operatorname{Re}\tau_i|<(C\delta/|\lambda|)^{1/D}$ for some $i$. So $k_g=D$ intervals suffice, with $C_g$ a rational $\ge2\max(1,C/|\lambda|)$.
  - If $D=0$, then $\rho=\rho_0$ is a nonzero constant. This happens for every $G=Y-(c_1X+c_0)$, including $Y-X$, and also for $Y^3+Y-X$, where $\rho=-1$. Then $|g'|\ge|\rho_0|/C$ on $[0,1]$. So $\{|g'|<\delta\}$ is empty for $\delta\le|\rho_0|/C$ and is covered by $[0,1]$ otherwise, and $k_g=1$, $C_g=\max(1,C/|\rho_0|)$, $\kappa_g=1$ are valid data. (Without this branch the formula $1/\deg\rho$ would divide by zero.)
- (c) *($r_g$, $\delta_g$.)* If $g'(t)=\pm\delta$, then $R_{\pm\delta}(t):=\operatorname{Res}_Y(G,G_X\pm\delta G_Y)$ vanishes at $t$. Write $R(t,\delta)=\sum_j\omega_j(\delta)t^j$. Since $R(t,0)$ is a power of $a_d$ times $\rho$, it is not identically zero, so some $\omega_j$ has $\omega_j(0)\ne0$. If $\omega_j$ is constant, then $R_{\pm\delta}\not\equiv0$ for every $\delta$, and $\delta_g=1$. Otherwise every root of $\omega_j$ has modulus at least $\beta=|\omega_j(0)|/(|\omega_j(0)|+\max_{i\ge1}|[\delta^i]\omega_j|)$ (Cauchy's lower root bound), and $\delta_g=\min(1,\beta/2)$. For $0<\delta\le\delta_g$, $R_{\pm\delta}$ is a nonzero polynomial with at most $N_G\le(d+\max(e_X,d-1))\deg_XG$ zeros (the Bézout number). The boundary of $\{g'\ge\delta\}$ in $[0,1]$ consists of such zeros, so $\{g'\ge\delta\}$ has at most $r_g=N_G+1$ components, and likewise $\{g'\le-\delta\}$. This covers $N_G=0$, as for $G=Y-X$ (one component).

For a rational function $R=P/Q$ with no pole on $[0,1]$, $N=P'Q-PQ'\ne0$. As in (b), $|N|\le\sup Q^2\cdot|R'|$ gives $\kappa_R=1/\max(1,\deg N)$, with $\{|R'|<\delta\}$ empty for small $\delta$ when $N$ is constant. Also $r_R\le\max(\deg N,2\deg Q)+1$ for all $\delta$. Composition with a cylinder map $T_{\mathbf a}$ preserves all of this, as a Möbius change of variable. Checks: 270 transported rational functions with $N\ne0$ and 3 240 uniform component counts; 64 sample functions and 2 affine cases; for $G=Y^3+XY^2-3Y+X^2-X-\frac12$, a discriminant of degree 5 with no zero on $[0,1]$ and $\rho$ with one root in $[0,1]$, both obtained by exact interpolation of Sylvester resultants and verified at extra points, plus 12 Bézout component counts.

**Theorem C5.B (Paper proof + Finite certificate; External input Weil 1948 + Estermann 1961 for $M=8$ only).** Let $(M,s,\rho_{\rm Klo})$ be $(100,19/20,3/4)$ (no external input, hand-checkable), $(14,18/19,3/4)$ (no external input; GF-54 certificate) or $(8,46/51,1/2)$ (Weil–Estermann; GF-54 certificate). There is a Turing machine computing the partial quotients of a real $x=[0;a_1,a_2,\dots]$ with $1\le a_n\le M$ such that:

1. $q\|qx\|>1/(M+2)$ for every $q\ge1$, and $x$ is transcendental;
2. **every real $y$ that is algebraic over $\mathbb Q(x)$ and not algebraic over $\mathbb Q$ is normal in every integer base $b\ge2$.** In particular $R(x)$ is absolutely normal for every nonconstant $R\in\mathbb Q(X)$, and indeed for every nonconstant $R$ with real algebraic coefficients. Every real root of $F(x,Y)$ is absolutely normal, for every irreducible $F\in\mathbb Q[X,Y]$ with $\deg_XF,\deg_YF\ge1$.

*Proof.* Enumerate computably all quintuples $e=(F,\mathbf a,k,b,h)$ with the following entries.

- $F\in\mathbb Q[X,Y]$ is irreducible with $\deg_X,\deg_Y\ge1$; irreducibility in $\mathbb Q[X,Y]$ is decidable by Kronecker's algorithm.
- $\mathbf a$ is a block word (the empty word allowed) such that $a_d\operatorname{Disc}_YF$ has no zero on $\overline{I_{\mathbf a}}$, which is decidable by Sturm sequences.
- $k$ is the index of a real branch $f=f_e$ on $\overline{I_{\mathbf a}}$, namely the $k$-th smallest real root of $F(x,\cdot)$, the same index for every $x\in\overline{I_{\mathbf a}}$.
- $b\ge2$ and $h\ge1$.

Use the localized test functions

```math
\varphi_{e,N}(x)=\mathbf 1_{I_{\mathbf a}}(x)\,\Big|\frac1N\sum_{n<N}e\big(hb^nf(x)\big)\Big|^2 .
```

We follow the proof of GF-46 Theorem 2.4 (Paper XVI, Theorem 5.1) step by step. Steps 1, 2 and 4 carry over with the indicated changes, and Step 3 needs two genuine modifications.

*Step 1.* Exact self-similarity $\mu|_{I_{\mathbf a}}=w(\mathbf a)(T_{\mathbf a})_*\mu$ (GF-46 Lemma 2.2(4)) gives $\int\varphi_{e,N}d\mu=w(\mathbf a)\int|S_N(f\circ T_{\mathbf a})|^2d\mu\le K(f\circ T_{\mathbf a})/N\le\bar K_e/N$. This uses Theorem C5.A, Lemma C5.A′ applied to $G(t,Y)=(q_n+q_{n-1}t)^{\deg_XF}F(T_{\mathbf a}(t),Y)$, and the DEL step of GF-46; $\bar K_e$ is the rational majorant of that step.

*Step 2* is unchanged: $J_e=\lfloor2^{e+3}\bar K_e\rfloor+1$, $\Psi=\sum_e\sum_{j\ge J_e}\varphi_{e,j^2}$ and $\int\Psi\,d\mu<\frac14$.

*Step 3.* We compute $\widehat E(\mathbf c)$ with $|\widehat E(\mathbf c)-\mathbb E[\Psi\mid I_{\mathbf c}]|<\delta$ for a block cylinder $I_{\mathbf c}$ and a rational $\delta>0$. Here $\widehat E(\mathbf c)$ is the weighted sum, over sub-cylinders $I_{\mathbf c\mathbf v}$ with exact rational conditional weights $w(\mathbf c\mathbf v)/w(\mathbf c)$, of the approximated values below.

- (a) *Tail truncation in $e$ and $j$ (budget $\delta/2$, one-sided).* Unchanged, because $0\le\int\varphi_{e,j^2}d\mu\le\bar K_e/j^2$. This fixes $E$, $J$, $\mathcal F=\{(e,j):e\le E,\ J_e\le j<J\}$ and $N_{\mathcal F}=|\mathcal F|$.
- (b) *Cylinder alignment and discretization (budget $\delta/6$).* Let $M_e$ be a rational upper bound for $\sup_{\overline{I_{\mathbf a_e}}}|f_e'|$; one can take $M_e=M_{f_e\circ T_{\mathbf a_e}}(q_n+q_{n-1})^2$, because $|T_{\mathbf a}'(t)|=(q_n+q_{n-1}t)^{-2}$. On $\overline{I_{\mathbf a_e}}$,
  ```math
  \Big|\frac{d}{dx}|S_N|^2\Big|\le2|S_N'|\le\frac{4\pi h_eM_e}{N}\cdot\frac{b_e^N-1}{b_e-1}\le16\,h_eb_e^NM_e .
  ```
  Put $\bar L_{e,j}=16h_eb_e^{j^2}M_e$ and $\bar L_{\rm tot}=\sum_{\mathcal F}\bar L_{e,j}$. Choose the refinement depth $d$, in blocks, with
  ```math
  d\ \ge\ \max\Big(1,\ \max_{e\le E}|\mathbf a_e|-|\mathbf c|\Big)\qquad\text{and}\qquad\bar L_{\rm tot}\,(5/8)^{2(dL-1)}<\delta/6 .
  ```
  The first condition is new. Every sub-cylinder then has $|\mathbf c\mathbf v|\ge|\mathbf a_e|$ for all $e\le E$, so exactly one of two cases occurs. Either $\mathbf c\mathbf v$ extends $\mathbf a_e$, and $I_{\mathbf c\mathbf v}\subseteq I_{\mathbf a_e}$, where $\varphi_{e,j^2}=|S_{j^2}(f_e)|^2$ is $C^1$ with Lipschitz constant $\bar L_{e,j}$. Or the two words are incomparable, the cylinders share at most an endpoint, and $\varphi_{e,j^2}=0$ $\mu$-almost everywhere on $I_{\mathbf c\mathbf v}$, since $\mu$ has no atoms. Without the first condition, when $I_{\mathbf a_e}\subsetneq I_{\mathbf c}$, a sub-cylinder $I_{\mathbf c\mathbf v}\supsetneq I_{\mathbf a_e}$ could remain, on which $\varphi_{e,j^2}$ jumps at $\partial I_{\mathbf a_e}$ and $f_e$ is not even defined off $\overline{I_{\mathbf a_e}}$. In the first case we evaluate at a rational endpoint $x_{\mathbf c\mathbf v}\in\overline{I_{\mathbf c\mathbf v}}\subseteq\overline{I_{\mathbf a_e}}$; in the second we use the value 0. Since $\operatorname{diam}I_{\mathbf c\mathbf v}<(5/8)^{2(dL-1)}$, the discretization error summed over $\mathcal F$ is $<\delta/6$.
- (c) *Algebraic branch values (budget $\delta/6$).* This replaces GF-46's truncation of $S$, which is not needed here. The value $y=f_e(x_{\mathbf c\mathbf v})$ is generally an algebraic irrational. It is the $k_e$-th real root of $F_e(x_{\mathbf c\mathbf v},Y)\in\mathbb Q[Y]$, which is squarefree with nonzero leading coefficient because $a_d\operatorname{Disc}_YF_e\ne0$ at $x_{\mathbf c\mathbf v}\in\overline{I_{\mathbf a_e}}$. Sturm sequences and bisection give a rational $\tilde y$ with $|\tilde y-y|<\varepsilon_{\rm alg}$, where
  ```math
  \varepsilon_{\rm alg}=\frac{\delta}{96\,\max(1,N_{\mathcal F})\,h_e\,b_e^{\,j^2}}\in\mathbb Q_{>0}.
  ```
  For $n<j^2$, $|e(h_eb_e^ny)-e(h_eb_e^n\tilde y)|\le2\pi h_eb_e^n|y-\tilde y|<8h_eb_e^{j^2}\varepsilon_{\rm alg}$. So $S_{j^2}$ moves by less than $8h_eb_e^{j^2}\varepsilon_{\rm alg}$, and $|S_{j^2}|^2$ (both values of modulus at most 1) moves by less than $16h_eb_e^{j^2}\varepsilon_{\rm alg}=\delta/(6\max(1,N_{\mathcal F}))$. The conditional weights sum to 1, so after averaging over $\mathbf v$ and summing over the $N_{\mathcal F}$ terms the error is $<\delta/6$.
- (d) *Rational trigonometric evaluation (budget $\delta/6$).* Unchanged, applied to the rational angles $\{h_eb_e^n\tilde y\}$, with $\varepsilon_{\rm trig}=\min(\frac12,\delta/(36\max(1,N_{\mathcal F})))$.

The truncation error lies in $[0,\delta/2)$, and the three two-sided errors (b)–(d) are each $<\delta/6$. So $|\widehat E(\mathbf c)-\mathbb E[\Psi\mid I_{\mathbf c}]|<\delta/2+\delta/6+\delta/6+\delta/6=\delta$. The selection rule, with thresholds $B_m=1-2^{-m-1}$ and accuracy $\delta_m=2^{-m-4}$, is then GF-46's, with the G1-corrected weight rule (GF-54 E3).

*Step 4.* For each $T$, $\Psi_T=\sum_{e\le T}\sum_{J_e\le j\le T}\varphi_{e,j^2}$ is continuous at every point that is not an endpoint of a cylinder $I_{\mathbf a_e}$ with $e\le T$. The selected point $x$ is irrational, so it is such a point. The averages of $\Psi_T$ over the selected cylinders $I_m\ni x$ are $<1$, and they converge to $\Psi_T(x)$. So $\Psi_T(x)\le1$ for every $T$, and $\Psi(x)\le1$.

*Conclusion.* Taking $F=Y-P(X)$ with the empty word shows that every $P(x)$, $P\in\mathbb Q[X]$ nonconstant, is normal, hence irrational, so $x$ is transcendental. Now let $y$ be algebraic over $\mathbb Q(x)$ but not over $\mathbb Q$, with minimal polynomial $F$, which is irreducible with $\deg_X\ge1$. Then $a_d(x)\operatorname{Disc}(x)\neq0$, so $y=f(x)$ for a real-analytic branch near $x$. The selected cylinders shrink to $x$, so some $\overline{I_{\mathbf a}}\ni x$ avoids every zero of $a_d\operatorname{Disc}$. The corresponding $e$ is enumerated, $\mathbf 1_{I_{\mathbf a}}(x)=1$, and $S_N(x;e)\to0$ for all $b$ and $h$. Weyl's criterion completes the proof, and the badly approximable bound is the convergent inequality. ∎

**Theorem C5.B′ (existence for countable analytic families; Paper proof).** For every countable family $\mathcal F$ of nonconstant real-analytic functions $f:U_f\to\mathbb R$ on open intervals, there is $x\in F_M$ with $q\|qx\|>1/(M+2)$ such that $f(x)$ is absolutely normal for every $f\in\mathcal F$ with $x\in U_f$. Here $M$ is as above, with Weil–Estermann for $M=8$. The point $x$ is computable when $\mathcal F$ is computably presented with computable data. *Proof.* On compact subintervals, analytic nonconstant $f$ satisfy (b) by the one-variable Łojasiewicz inequality (zeros of $f'$ have finite order) and (c) because $f''$ has finitely many zeros, so $f'$ is piecewise monotone. $C^2$ functions with $|f'|\ge c_0>0$ are admissible with $\delta_f=c_0$. ∎

**Scope and priority.** Existence statements of this type are classical in spirit: Kaufman (1980) and Queffélec–Ramaré (2003) for $F_M$, Hochman–Shmerkin (2015) for $C^1$ images. The contribution of C5.B is Turing computability with explicit rational constants, uniformly over **all** algebraic functions with poles, critical points and branch points. Priority is provisional, and no MathSciNet/zbMATH search has been performed. As in GF-54 E3, the machine is not computationally practical, and no discrepancy rate is claimed.

---

## 6. Lean-ready lemma specifications (Track H4, Priority #5)

All statements are about integer sequences and formal power series. The proofs are strong induction on $n$ plus the elementary $\ell^1$ summation, with no analysis beyond finite sums.

```lean
-- d c j = 1 + c + ... + c^(j-1)
def d (c j : ℕ) : ℕ := ∑ i ∈ Finset.range j, c ^ i
lemma d_spec (hc : 2 ≤ c) : (c - 1) * d c j = c ^ j - 1
lemma le_d (hc : 2 ≤ c) : j ≤ d c j
lemma d_sub_ge (hc : 2 ≤ c) (hj : 2 ≤ j) : c - 1 + j ≤ d c j        -- d_j − j ≥ c − 1

-- integer lacunary recursion, computable by well-founded recursion on n:
--   h 0 = 1,  h n = −∑_{1 ≤ j, d c j ≤ n} c^(d c j − j) * h (n − d c j)
def h (c : ℕ) : ℕ → ℤ
theorem h_modEq (hc : 2 ≤ c) (n : ℕ) : h c n ≡ (-1) ^ n [ZMOD (c : ℤ)]
theorem h_modEq_pow (p : ℕ) [Fact p.Prime] (hp : 3 ≤ p) (n : ℕ) :
    h p n ≡ (-1) ^ n [ZMOD (p : ℤ) ^ (p - 1)]
theorem h_modEq_sq (p : ℕ) [Fact p.Prime] (hp : 3 ≤ p) (n : ℕ) :
    h p n ≡ (-1) ^ n * ((1 : ℤ) - (p : ℤ) ^ (p - 1) * (((n : ℤ) - p).toNat : ℤ))
      [ZMOD (p : ℤ) ^ (2 * p - 2)]
theorem h_two_mod_four (n : ℕ) (hn : 2 ≤ n) : h 2 n ≡ 1 [ZMOD 4]

-- formal power series: A * G = 1 in ℚ⟦X⟧ with G = mk (fun n => (h c n : ℚ) / (c : ℚ) ^ n)
theorem A_mul_G (hc : 2 ≤ c) : Aser c * Gser c = 1
theorem coprime_h (hc : 2 ≤ c) (n : ℕ) : Int.gcd (h c n) c = 1
theorem den_g (hc : 2 ≤ c) (n : ℕ) : ((h c n : ℚ) / (c : ℚ) ^ n).den = c ^ n
theorem padicValRat_g (p : ℕ) [Fact p.Prime] (n : ℕ) :
    padicValRat p ((h p n : ℚ) / (p : ℚ) ^ n) = -(n : ℤ)
theorem l1_bound (hc : 3 ≤ c) (N : ℕ) :
    ∑ n ∈ Finset.range (N + 1), |(h c n : ℚ) / (c : ℚ) ^ n| ≤ ((c : ℚ) - 1) / ((c : ℚ) - 2)

-- Lambert coefficients
def cr (c r : ℕ) : ℚ :=
  - ∑ n ∈ r.divisors.filter (fun n => ¬ c ∣ r / n), (h c n : ℚ) / (c : ℚ) ^ n
theorem cr_int_modEq (hc : 2 ≤ c) (hr : 1 ≤ r) :
    ∃ m : ℤ, (c : ℚ) ^ r * cr c r = m ∧ m ≡ (-1) ^ (r + 1) [ZMOD (c : ℤ)]
theorem den_cr (hc : 2 ≤ c) (hr : 1 ≤ r) : (cr c r).den = c ^ r
theorem lambert_coeff (hc : 2 ≤ c) (R r : ℕ) (hr : 1 ≤ r) (hrR : r ≤ R) :
    PowerSeries.coeff r (∑ m ∈ (Finset.Icc 1 R).filter (fun m => ¬ c ∣ m),
      (1 - (Gser c).subst ((PowerSeries.X : ℚ⟦X⟧) ^ m))) = cr c r

-- Stoneham prefixes (C2): P b c K = ∑_{k=1}^{K} c^(K-k) * b^(c^K - c^k) : ℕ, and α_trunc b c K : ℚ
theorem stoneham_prefix_rec : P b c (K + 1) = c * b ^ (c ^ (K + 1) - c ^ K) * P b c K + 1
theorem stoneham_prefix_coprime (hb : 2 ≤ b) (hc : 2 ≤ c) (hK : 1 ≤ K) :
    Nat.Coprime (P b c K) (c ^ K * b ^ (c ^ K))
theorem stoneham_functional (hb : b ≠ 0) (hc : c ≠ 0) :
    α_trunc b c (K + 1) = (1 + (b : ℚ) ^ c * α_trunc (b ^ c) c K) / ((c : ℚ) * (b : ℚ) ^ c)
```

The congruence lemmas reduce to `h_rec` together with `d_sub_ge` (every lag-$d_j$ term with $j\ge2$ carries $c^{d_j-j}$). `den_g` follows from `coprime_h`, and `cr_int_modEq` follows from `h_modEq` because $c^{r-n}\equiv0$ for $n<r$. The specifications avoid the usual coercion traps. Every subtraction and division in $\mathbb Z$ or $\mathbb Q$ is cast explicitly, so no truncated $\mathbb N$-subtraction (as in `h_modEq_sq`) or $\mathbb N$-division (as in `l1_bound`) can occur. `stoneham_prefix_coprime` needs `1 ≤ K`, since `P b c 0 = 0` is not coprime to $b\ge2$. `stoneham_functional` needs `b ≠ 0` and `c ≠ 0` for the division. The syntax follows current Mathlib (`∑ x ∈ s`, implicit ring in `PowerSeries.coeff`).

---

## 7. Prior art, external inputs and internal dependencies

- **Internal (kernel-verified or registered).** GF-01 and GF-13 (mass transfers into $K_b$); GF-05 (translation identity); ST-01, ST-02, ST-07 and ST-08 (Stoneham normality and products); LS-01; GF-11; GF-16(1),(3) and GF-34(2); GF-45 (reciprocal spectra); GF-08 ($K_b$ under squaring); CR-03 (sums); GF-46 and GF-54 (computable $F_M$ construction); Phase 26 Track F Lemma 2.0, Theorem 4.1 and Propositions 2.5–2.6 (run transfer and its ceiling); [stoneham-powers-products.md](../stoneham-powers-products.md) ($\mu(\alpha_{2,3})=3$).
- **External inputs (cited, not re-proved).**
  - Wall (1949): rational affine maps preserve normality.
  - Roth (1955): transcendence from $\mu>2$, used only in C2.1(e).
  - Weil (1948) and Estermann (1961): $M=8$ only.
  - Kaufman (1984) and Mosquera–Shmerkin (2018): Fourier decay of smooth images of homogeneous self-similar measures; quoted and not re-verified; used only in the "Ext" cells of §5.1.
  - Davenport–Erdős–LeVeque (1963, *Michigan Math. J.* 10).
  - Hadamard's gap theorem.
  - Bailey–Borwein (2012, *Ramanujan J.*): non-normality of $\alpha_{b,c}$ in base $bc$, recovered here as the prefix-explained case of the dichotomy in §2.3.
- **Classical elementary tools** (textbook statements, not counted as external inputs). Liouville's inequality (C2.1(d), and the transcendence of $z$ in C5.3); Sturm sequences, Cauchy root bounds and Kronecker's factorization algorithm in $\mathbb Q[X,Y]$ (C5.A′, C5.B).
- **Priority** is provisional throughout. In particular $\mu(\alpha(b,c))=c$, the integrality of $c^ng_n$ and the closure of disjunctivity under rational affine maps (Prop. C5.2) may already appear in the literature; no database search has been done.

## 8. Reproduction and certificate counts

```sh
python -B scripts/phase27_reciprocal_stoneham.py
```

On Windows (Python 3.13) the script exits **0** in about 5–8 seconds. It uses the standard library only. **It contains no floating-point operation at all.** Every division goes through one helper on Fractions, and a final AST audit (8 checks) certifies that the source contains no float literal, no call of `float()`, `round()` or `complex()`, no negative integer exponent, no division outside that helper, and no `math` import beyond `gcd` and `isqrt`. It was not run on Hail: the Track C constraints require a direct Windows run.

| Group | Assertions | of which `[encl]` |
|---|---|---|
| C1 (taxonomy, duality hypotheses, exact $D_\infty$) | 783 | 0 |
| C2 (prefixes, factorizations, orders, recurring primes, runs, isolated approximants, degree-barrier inequalities, Möbius chain, $1/\alpha$ dense expansion) | 4 628 | 459 |
| C3 (integrality, congruences, $\ell^1$, enclosures, shifted denominators, LTE) | 20 509 | 410 |
| C4 (bijection, $L_m$ identities, $c_r$ denominators, Lambert identity, enclosures, shifted prefixes) | 9 291 | 21 |
| C5 (Cassini, cylinders and Sturm, admissibility data, resultants, (2.5) with $\kappa$, matrix witnesses) | 5 028 | 0 |
| AST self-audit | 8 | 0 |
| **Total** | **40 247** | **890** |

The per-counter breakdown is printed by the script; the largest counters are C3.1 (8 547), C4.2 (8 100), C3.3 (5 838), C5.2 (4 124) and C3.2 (3 326). `[finite]` lines (run ratios, transition counts and coefficient sizes) are printed separately and support no theorem.

## 9. Open problems

1. **Normality, simple normality, $D^+<1$ or $\notin K_2$ for $1/\alpha(2,3)$.** Sublinear runs are equivalent to a $b$-adic Ridout property for $\alpha$ (C2.4(4)), and the run method is capped at $\log N$ transitions.
2. $\mu(R(\alpha(2,3)))$ for rational functions of degree $\ge3$, beyond the degree barrier of C2.1(d). Also, the exact value of $\mu(\alpha(b,2))\in[2,3]$.
3. Corollary C2.3 in the bases $11,14,15,20,\dots$, which needs $P_K$ to be non-$\{\ell_1,\ell_2\}$-smooth (2-adic linear forms in two logarithms). The never-dividing primes of $P_K$: is every one $\equiv1\pmod9$?
4. Irrationality, an irrationality measure, or any distributional statement for $C_{p,b}$.
5. Exact growth of $|h_n|$, given $\limsup|h_n|^{1/n}=p$, and the structure of the eventual periods of $h_n\bmod p^k$.
6. An effective rate in Theorem C5.B, a practical algorithm, and the caps $M<8$.
7. A base-2 witness that inversion does not preserve simple normality, and a proof of the Ext cells of §5.1 without external input.

## 10. Objectives advanced and evidence summary

- **Objective 1 (normality).** Theorem C5.B makes absolute normality, at computable badly approximable points, hold for all algebraic functions rather than polynomials only. C1.2(3) collects the normal sides of the duality.
- **Objective 2 (nonnormality).** C1.2(1),(2) and C1.4 give the $K_b$ and exact-$D_\infty$ sides of coefficient inversion; §5.1 collects the counterexamples for closure.
- **Objective 3 (quantification).** C1.3, C1.4 and C2.3 give exact $D_\infty$ values, linear runs at ratio $\frac32$, transitions at least $0.7564\log_2N$ and $1-D_N\gg(\log N)/N$ for $1/\alpha(2,3)$. C2.1 gives exact irrationality exponents, and §4.4 gives enclosures.
- **Objective 4 (limitations).** C2.4 and C3.5 give the single-prefix, dense-insertion, moving-polynomial and Ridout barriers. C2.1(d) is the degree barrier, and §4.5 gives the reasons the questions about $C_{p,b}$ stay open.

**Evidence labels.** Every theorem here is a `Paper proof`, several carry a `Finite certificate`, and none is `Kernel-verified`; §6 gives specifications for Track H4. The external inputs are listed in §7. Finite digit statistics are measurements only. Cross-model review is not independent human peer review. No benchmark status changes; `BC-01`…`BC-50` are unaffected.
