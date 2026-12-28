# Binary Champernowne ties force a purely periodic cut of large order

**Paper proof.** Suppose a rational cut $t=a/q$ in lowest terms globally minimizes the binary Champernowne profile defined below. Write $q=2^p d$ with $d$ odd, let $P$ be the multiplicative order of $2$ modulo $d$, and let $Q$ be the additive order of $1+t$ modulo $2$. Then

~~~math
p=0,\qquad Q<4P.
~~~

Equivalently, at the resulting odd denominator $d$, the order $P$ exceeds $d/4$ for odd $a$ and $d/2$ for even $a$.

**Every pair** of distinct active endpoints encloses an early cyclic visit in the sense of [GF-661](../../phase92/Binary/README.md). Thus **R3 and R5 are impossible**. R1 was already excluded by [GF-673](../../phase93/Binary/README.md). R2 and R4 remain open only under the restrictions below. The argument uses the residue of each actual sweep tilt together with the carries in a four-power congruence. It gives no additional digits of the minimum.

Package G1, Phase 94 Wave 2. Base `08b0ee98d904eb35add3838b6618a78c3519f707`, tree `c1a9df61a77a84996270759b5d0000759b7eb261`. The [finite certificate](verify.py) checks small models and arithmetic steps. The general exclusions are written proofs. No Lean claim or benchmark change. Cross-model review is not independent human peer review.

## 1. The three objects and the inherited inputs

For $0\le t,z\le1$ put $Sx=\{2x\}$, $h=1+t$ and

~~~math
c_t(y)=\min(y,1-y)-\min(t,(2y-1)_+)+ty,\qquad K(u,z)=\min(u,z)-uz,
~~~
~~~math
C(t,z)=\sum_{i\ge0}2^{-i}c_t(S^iz),\qquad W(t,z)=\sum_{i\ge0}2^{-i}K(S^it,z).
~~~

The **cut** is $t$. Its profile value is $\Psi(t)=\max_z H(t,z)$ for $H=(C-W)/h$. The **active endpoints** are $Z(t)=\{z:H(t,z)=\Psi(t)\}$. The **minimum** is the number $M=\min_t\Psi(t)$. A local equality between two piece scores, attainment of the maximum over **all** pieces at this cut, and attainment of $M$ over **all** cuts are separate obligations.

| Source and prior result | Use here |
| --- | --- |
| [GF-645](../../phase90/Profile/README.md) and [GF-646](../../phase90/Extremizers/README.md) | Twin control at $1/3$ and localized profile enclosures |
| [GF-650](../../phase91/Binary/README.md) | Rational-minimum conditions, sweep supports, optimal branch rule, exclusion of a shared piece or a threshold at an active tilt |
| [GF-661](../../phase92/Binary/README.md), §§1–5 | Two-sided comparison, carry and cyclic-count tests, opposite-drift cusp, R1–R5 |
| [GF-673](../../phase93/Binary/README.md), §§1–5 | Five-interval rotation, four powers, integral-length exclusion, R1 and full denominator |
| This note, §§3–5 | Use the tilt residue in both orders of the four powers, force a bound on every circular gap, exclude positive preperiod and all-late visits |

This is a comparison with the repository results. No external priority claim is made.

Until the finite tests, assume a **rational global minimizer**. By the cited inputs $d>1$, $t\in I$, $Z(t)\subset J$, where

~~~math
2^{50}I=[363204619577674,363204619577687],\qquad
2^{50}J=[640229913544984,640229913545000].
~~~

There are at least two active endpoints. They avoid the sweep visits $u_i=S^it$, the mesh $j/P$ and the dyadics. The first $p$ visits have respective reduced denominators $2^{p-i}d$, followed by a cycle of length $P$ with denominator $d$. The drift

~~~math
\delta_z=z-\frac{\#\{0\le\ell<P:u_{p+\ell}<z\}}{P}
~~~

takes both signs on $Z(t)$. Across a pair $z_r<z_s$ it changes by $z_s-z_r-\nu/P$ if $\nu$ cyclic visits lie between them. The opposite-sign requirement applies to the set as a whole. With no cyclic visit in the whole hull, opposite signs would require a mesh point strictly inside it. Holding the appropriate peak fixed on each side gives the positive lower cusp coefficients $-\min_{Z(t)}\delta_z/h$ on the left and $\max_{Z(t)}\delta_z/h$ on the right for the rise divided by $|\epsilon|\log_2(1/|\epsilon|)$, by GF-661 Theorem 5. This local minimum test makes no global comparison.

Use $T=167809/520192$, its active endpoint $w$ of period $R=1040384$, $\eta=|t-T|>0$ and the GF-661 comparison lengths

~~~math
N=\left\lfloor\frac{36}{66064384\,\eta}\right\rfloor
-\left\lfloor\log_2\frac1{100\eta}\right\rfloor-404
\ge67108864,\qquad H_b=N-40.
~~~

Every rational in the active hull has reduced denominator $>2^{N-R}$. In particular $d>2^{66068480}$ by GF-650, and as soon as there is a cyclic visit in that hull, $d>2^{N-R}$. The variable bound is important for R3.

## 2. From the exact score to four powers

Write $B=2^P-1$, $E=2^Q-1$, $\lambda=Q/(2q)\in\{1/2,1\}$. In fact $Q=2q/\gcd(q+a,2q)$, so $Q=2q$ whenever $p>0$. Put $v=\lambda(q+a)$ and choose $1\le n<Q$ with $nv\equiv1\bmod Q$.

### Sweep and carry

The convex function $-W(t,\cdot)$ is the maximum of its affine pieces $L_j z+\beta_j$. At an interior point of a piece,

~~~math
L_j=\sum_i w_i(u_i-\mathbf1_{u_i>z}),\qquad
\beta_j=-\sum_{u_i<z} w_i u_i.
~~~

Here $i$ runs over the $p+P$ distinct visits. Geometric summation gives $w_i=2^{-i}$ for $i<p$ and $w_{p+\ell}=2^{P-\ell}/(2^p B)$. The total is 2. Put $G(L)=\max_x(C(t,x)+Lx)$. Then $h\Psi(t)=\max_j(G(L_j)+\beta_j)$. GF-650 gives a unique optimizer at every active tilt, so distinct active endpoints use different pieces.

Fix any such pair in increasing order. Index its strictly intervening preperiodic visits by $I_0$ and cyclic ones by $I_1$ (index $\ell$). Define

~~~math
A=\sum_{i\in I_0}2^{p-i},\qquad C_1=\sum_{\ell\in I_1}2^{P-\ell},
\qquad c_i=2^{\max(p-i,0)}d u_i,\qquad \nu=|I_1|.
~~~

Subtracting the scores and integrating the convex function gives

~~~math
\Delta L=L_s-L_r=2^{-p}(A+C_1/B),\qquad
\beta_r-\beta_s=\int_{L_r}^{L_s}G'(L)\,dL,
~~~
~~~math
Bq(\beta_r-\beta_s)=
B\sum_{i\in I_0}c_i+\sum_{\ell\in I_1}2^{P-\ell}c_{p+\ell}
\equiv \nu a\pmod d. \tag{1}
~~~

Likewise $BqL_j$ is integral and congruent to $Pa\bmod d$. Each preperiodic term vanishes modulo $d$, and $2^{P-\ell}c_{p+\ell}\equiv2^P a\equiv a\bmod d$. The same residue holds at **both** tilts. GF-661 gives $0<\Delta L\le2^{-39}$, with all intermediate tilts within $2^{-36}$ of $1496319/8258048$.

The intermediate slopes away from kinks are purely periodic words of length $Q$, agreeing with $w$ on the first $N$ and last $H_b$ bits in the sense of GF-661 Theorems 1–2. In particular $G'(L)\equiv w\bmod 2^{H_b}$ in the 2-adics. Integrating each constant piece after scaling by $2^p$ is legitimate because the scaled breakpoint tilts have odd denominator (the threshold formulas below). This recovers

~~~math
B\sum_{i\in I_0}(c_i-2^{p-i}dw)
+\sum_{\ell\in I_1}2^{P-\ell}(c_{p+\ell}-dw)
\equiv0\pmod{2^{H_b}}. \tag{2}
~~~

In particular $|I_0|$ is even. For a cyclic singleton without preperiodic visits and with $k=P-\ell<H_b$, one must have $c_{p+\ell}\equiv dw\bmod 2^{H_b-k}$. Reversing the doubling recurrence then matches the preceding $H_b-k$ cyclic digits to the corresponding trailing digits of $w$. Our exclusion below applies even if all those digits match.

For comparison, if $I_0$ is empty and $\ell_0=\min I_1$, (2) already forces $d\,2^{P-\ell_0}>2^{N+H_b-R-1}$. Indeed every intervening visit lies strictly on the same side of $w$ and within $2^{-N}$ by GF-650 and GF-661. Multiply the cyclic sum in (2) by $2^R-1$ to get a nonzero integer divisible by $2^{H_b}$, of absolute value less than $2^{R+P-\ell_0+1-N}d$. This product bound by itself allows late visits at large $d$.

### Rotation and integrality

The GF-650 actions $0,4,2$ in increasing state order are separated by

~~~math
\alpha=(3-7t)/5,\qquad \beta=(4108699+83543707t)/28760941.
~~~

Action $k$ emits the bit $\mathbf1_{k\ne0}$ and sends $x$ to $x+h-k$. For phase $y=(x-\alpha)\bmod2$, the GF-673 lift $x=\alpha+y+e$ is

| Open interval | Offset $e$ | Action | Next row (from 0) |
| --- | ---: | ---: | --- |
| $(0,2t)$ | 0 | 4 | 3 |
| $(2t,4t)$ | −2 | 0 | 4 then 0 |
| $(4t,h)$ | 0 | 2 | 0 |
| $(h,1+3t)$ | −4 | 0 | 1 |
| $(1+3t,2)$ | −2 | 0 | 2 |

Split row 1 at $2-h$. On each resulting interval substitution gives the displayed action and the next offset $e-k$ before wrapping or $e-k+2$ after wrapping. All endpoint inequalities are affine and checked at the two ends of $I$ in the verifier. The localized starting tilts are in row 0. The five boundaries are $0,h,2h,3h,4h$ modulo 2, so in $Y=(Q/2)(L-\alpha)$ coordinates they are integral. In a nonintegral cell $j<Y<j+1$ let $N_j$ be the integer of the $Q$ emitted bits, most significant first. The orbit returns after $Q$ steps and the maximizing slope there is $N_j/E$. For transport, define the same lifted words on all cells modulo $Q$.

Moving one cell rotates by $n$ bits. Across the seam at zero, changes at times $0,1,2,3,4$ are $+1,-1,-1,0,+1$. With $X=2^n$ this gives

~~~math
N_0-N_{-1}=5\cdot2^{Q-5},\quad N_{j+1}\equiv X N_j,\quad
32(X-1)N_j\equiv5X^{j+1}\pmod E. \tag{3}
~~~

Since $\gcd(n,Q)=1$, $\gcd(X-1,E)=1$. In particular every transported jump is nonzero, and each word has reduced denominator $E/\gcd(5,E)$ when divided by $E$. This also gives exact period $Q$ since $E/5>2^{Q/2}-1$ here, too large for a period properly dividing $Q$. Neither active tilt can be at an integral cell boundary, by uniqueness of the maximizing slope.

Set $K_0=10B$ and write

~~~math
Y_r=j+b/K_0,\qquad Y_s=j+D+c/K_0,\qquad 0<b,c<K_0.
~~~

The offsets are integers by (1) and $5q\alpha\in\mathbb Z$. Distinct slopes force $D\ge1$, and $D<1+Q/2^{40}$ gives $32(D+1)\le Q$. The length and the common residue are

~~~math
\mathcal L=Y_s-Y_r=\lambda d(A+C_1/B),\qquad
nb\equiv nc\equiv10P\pmod d. \tag{4}
~~~

Indeed $b\equiv10\lambda(BqL_r)-2\lambda B(3q-7a)\bmod K_0$ and $n\lambda a\equiv1\bmod d$ with 2 invertible modulo $d$. The length is integral exactly when $B/d\mid C_1$ because $A,C_1$ are even and $B/d$ is odd.

The full score equation reads

~~~math
K_0\sum_{i=0}^{D-1}N_{j+i}-bN_j+cN_{j+D}
=10\lambda Bq(\beta_r-\beta_s)E. \tag{5}
~~~

Reducing modulo $d$ recovers the GF-661 cyclic-count condition $\nu E\equiv P(N_{j+D}-N_j)\bmod d$ after canceling $10\lambda a$ where invertible. To avoid losing factors of 5, in the **unscaled** integral write each kink contribution as $(L_s-\xi)(N_+-N_-)$ after multiplying by $E$. Across a localized kink the seam word change is a single shifted five-bit block, as its contributing times avoid the common prefix and suffix. Thus $5\mid N_+-N_-$ and $5q\xi\in\mathbb Z$. Multiplication by $Bq$ kills $\xi(N_+-N_-)$ modulo $d$, while $Bq L_s\equiv Pa$. The initial term $Bq\Delta L N_j$ vanishes modulo $d$. Telescoping and canceling the unit $a$ proves the condition at **all** primes of $d$.

Reducing (5) modulo $E$ and multiplying by the unit $32(X-1)^2$, then applying (3), gives

~~~math
5\big[X^D(K_0-c+cX)-(K_0-b+bX)\big]\equiv0\pmod E. \tag{6}
~~~

This is equivalent to integrality of the left side of (5) divided by $E$. The integer still has to equal the prescribed right side divided by $E$.

For comparison, if $b=c$ then with $g=\gcd(D,Q)$, (6) implies $E/(2^g-1)\mid5(K_0-b+bX)$. Rotate if necessary to use the shorter of $n,Q-n$, exchanging the coefficients. This gives a positive multiple smaller than $2^{P+6+\lfloor Q/2\rfloor}$ of a number greater than $2^{Q-g}$. Hence $P+6+g\le\lceil Q/2\rceil$ excludes integral lengths. This applies when $p>0$ since $P<d\le Q/4$ and $D<1+Q/2^{40}$, and also when $d=B$ since then $P+6\le Q/4$. This is the GF-673 exclusion of R1 and of every full denominator.

## 3. The simultaneous carry argument

**Gap theorem.** For any pair considered above, the four exponents

~~~math
0,\quad n,\quad nD,\quad n(D+1)\pmod Q
~~~

have **every circular gap at most $P+5$**, with multiplicities retained. This strengthens the GF-673 isolation test. The proof uses only the rotation and sweep arithmetic above, $D\ge1$ and $32(D+1)\le Q$.

### Two elementary facts

First, for integers $H\ge32$ and $0<m<H$,

~~~math
2^H-1\mid 10(2^P-1)(2^m-1)\quad\Longrightarrow\quad H\mid P. \tag{7}
~~~

Otherwise $u=\gcd(H,P)$ and $v_0=\gcd(H,m)$ are both proper divisors of $H$. The power gcd identity gives $2^H-1\le10(2^u-1)(2^{v_0}-1)$ by comparing prime valuations. Unless both are $H/2$, the sum $u+v_0\le5H/6$ makes this too small. If both equal $H/2$, the factor $2^{H/2}+1$ is coprime to both $2^P-1$ and $2^m-1$, so would divide 10. This proves (7).

Second, if $H\mid P$, put $S_H=B/(2^H-1)$. For an odd prime $r\mid 2^H-1$ and $a_r=v_r(P)$,

~~~math
H S_H\equiv P\pmod{r^{a_r+1}}. \tag{8}
~~~

In fact set $u=2^H-1$, $j=P/H$. In $((1+u)^j-1)/u$ the first term is $j$. For each $i\ge2$, the valuation of $\binom ji u^{i-1}$ is at least $v_r(j)-v_r(i)+i-1\ge v_r(j)+1$ using $i\binom ji=j\binom{j-1}{i-1}$. Multiply by $H$. In particular $4\mid P$ when $5\mid d$, and then $4(B/5)\equiv3P\bmod 5^{v_5(P)+1}$ by taking $H=4$.

### Cut the circular sum at a long gap

Suppose some gap is at least $P+6$. Rotate (6) to put the first exponent after this gap at zero and reduce exponents to $[0,Q)$. Each side has positive coefficient mass $5K_0<2^{P+6}-1$. Hence both sides are strictly below $E$, giving an ordinary integer equality. Cancel the factor 5. Each side consists of two powers with strictly positive coefficients adding to $K_0$.

If there is another such gap, the equality splits across it. The absolute difference contributed below the gap is strictly less than the power of 2 at the start of the upper group, while the upper difference is a multiple of that power. Thus each group balances separately and must have one term from each side.

Orient each side from its lower to its higher exponent. The distance on that side is either $n$ or $Q-n$. We consider both orders. In either case call the distance on the first side $l$ and set $l\equiv\epsilon n\bmod Q$, $\epsilon=\pm1$. Use $b',c'$ equal to $b,c$ when $\epsilon=1$ and $K_0-b,K_0-c$ when $\epsilon=-1$, relabeling the sides together if exchanged. Thus

~~~math
l b'\equiv l c'\equiv10P\pmod d,\qquad \gcd(l,d)=1. \tag{9}
~~~

In this notation the first side has coefficients $K_0-b',b'$ from low to high. The second has $K_0-c',c'$ in the same order case and $c',K_0-c'$ in the opposite order case.

### Same order

Exchange sides so the second lower exponent exceeds the first by $m$. Equality of the lower exponents would give $nD\equiv0\bmod Q$, impossible. The two intervals must overlap strictly since dividing by $K_0$ gives equal strict averages of their respective endpoint powers. Thus $0<m<l$, with $m\equiv\pm nD\bmod Q$. In particular $lD\equiv\pm m\bmod Q$ implies $l(D+1)>Q$ since $lD>m$. Hence $l\ge32$. After removing the common power of 2, equality says

~~~math
(2^l-1)(b'-2^m c')=10B(2^m-1).
~~~

By (7), $l\mid P$. Divide by $2^l-1$, multiply by $l$ and reduce by (9). We obtain

~~~math
d\mid 10(2^m-1)(P+lS_l).
~~~

For $r^e$ exactly dividing $d$ with $v_r(P)<e$, either $r\nmid2^l-1$ and $r^e\mid S_l$, or (8) gives $P+lS_l\equiv2P\bmod r^{v_r(P)+1}$. In both cases $v_r(P+lS_l)=v_r(P)$. Consequently

~~~math
d\mid 10P(2^m-1). \tag{10}
~~~

Here the factor 5 needs care. Write $g=\gcd(d,P)$. If $d/g\mid2^m-1$, the order modulo $d/g$ divides $m$. The reduction of the unit group modulo $d$ to that modulo $d/g$ has kernel of size at most $g$, just by counting lifts. Thus $P\le gm$. But $l\mid P$ and $\gcd(l,d)=1$ force $l\mid P/g$, contradicting $m<l$.

Otherwise (10) forces $5^e$ exactly dividing $d$ with $e>v_5(P)$. In fact $e=v_5(P)+1$ since $5^e\mid B$ and $v_5(B)=1+v_5(P)$ by (8) at 4. Thus $5\nmid2^m-1$. Put $d_0=d/(5g)$, so $5\nmid d_0$ and $P_0=\mathrm{ord}_{d_0}(2)$ divides $m$ (order 1 at modulus 1).

* If $4\mid l$, we recover the lost factor directly. Both offsets are multiples of 5. Dividing their actual expressions from (4) by 5 and using $l\equiv\epsilon n$ gives
  ~~~math
  l b'/5\equiv l c'/5\equiv2(P+7B/5)\pmod{5^e}.
  ~~~
  Indeed the complement contributes $K_0/5=2B$, the term involving $3q$ vanishes and $n\lambda a\equiv1$. Now divide $b'-2^m c'=10S_l(2^m-1)$ by 5 before reducing. Since $5\nmid 2^m-1$, we need $P+7B/5+lS_l\equiv0\bmod 5^e$. By (8) this is $(2+21/4)P=(29/4)P\bmod5^e$, impossible.
* If $4\nmid l$, write $x_{\rm odd}$ for the odd part of $x$. Reduction modulo $d_0$ gives $P\mid P_0 F$, where
  ~~~math
  F=\varphi(d)/\varphi(d_0)=4g\prod_{r\in U}(r-1)/r,
  ~~~
  and $U$ consists of the primes other than 5 dividing $d$ but absent from $d_0$. This kernel size follows by prime-power reduction and the Chinese remainder theorem. If $U$ is nonempty, $F_{\rm odd}=g\prod_{r\in U}(r-1)_{\rm odd}/r<g/2$. Therefore
  ~~~math
  l\le 2P_{\rm odd}/g\le 2(P_0)_{\rm odd} F_{\rm odd}/g<P_0\le m,
  ~~~
  a contradiction. If $U$ is empty, $l\mid4gP_0$ and $\gcd(l,g)=1$ give $l\mid2P_0$ since $4\nmid l$. Then $l\mid2m$, forcing $2m=l$. This contradicts $lD\equiv\pm m\bmod Q$ because $l$ is a unit modulo $Q$ and $0<2D-1\le2D+1<Q$.

### Opposite orders

Take the shorter side first, so $l<Q/2$ and the other distance is $Q-l$. A second long gap must exist. Indeed reflection $x\mapsto n(D+1)-x\bmod Q$ permutes the four marked exponents, interchanging $0$ with $n(D+1)$ and $n$ with $nD$. If the chosen gap were its own reflection, in the cut interval this reflection would reverse the linear order and exchange the two sides with their labels reversed. Their linear distances would then be equal. Thus the reflected gap is distinct and the splitting argument applies.

The lower terms balance in one group and the higher terms in the other. The longer interval strictly contains the shorter. To see this, if both its ends lay weakly to the right, the two individual coefficients would be weakly smaller than their partners, at least one strictly, contradicting the equal mass. The same holds to the left. Thus the longer interval extends $u>0$ places to the left and $v_1>0$ places to the right. Set $H=u+v_1=Q-2l$. The exact balances are

~~~math
2^u(K_0-b')=c',\qquad b'=2^{v_1}(K_0-c').
~~~

The displacement of the terms with coefficients $K_0-b',K_0-c'$ is $l+v_1\equiv\pm nD\bmod Q$. Doubling gives $HD\equiv\pm(v_1-u)\bmod Q$. Since $|v_1-u|<H$, again $H(D+1)>Q$ and $H\ge32$. Solving gives

~~~math
(2^H-1)b'=10B\,2^{v_1}(2^u-1).
~~~

Thus $H\mid P$ by (7), and $\gcd(H,d)=1$ since $H=Q-2l$ and $d$ is odd.

If $d\mid10P$, then $d/g\le5$ and $H\mid P/g<d/g$ with $g=\gcd(d,P)$, contradicting $H\ge32$. Otherwise choose a prime $r$ of $d$ with $e=v_r(d)>j=v_r(10P)$. By (9) both offsets coincide modulo $r^e$ with valuation $j$. The two balances force $2^u\equiv2^{v_1}\equiv-1\bmod r$ since $K_0\equiv0\bmod r^e$. In particular $r\mid2^H-1$. But now (8) and the solved equation give

~~~math
H b'=10 H S_H\,2^{v_1}(2^u-1)\equiv20P\pmod{r^{j+1}},
~~~

whereas $H=Q-2l$ and (9) give $H b'\equiv-20P$ there. This requires $r^{j+1}\mid40P$, impossible at an odd prime. Both orders have been excluded, proving the gap theorem.

## 4. Consequences for the two periods

If $Q\ge4P$, each of the four gaps is at most $Q/4+5$. The arc of length $n$ is the sum of $k$ consecutive gaps for some $1\le k\le3$. Bounding that arc and its complement gives $|4n-kQ|\le60$. The integer $s=4n-kQ$ is nonzero because $n$ is a unit and $Q>4$. Multiplication by $v$ gives $sv\equiv4\bmod Q$. Hence $s(1+t)/2$ lies within $4/Q$ of an integer. This contradicts localization. At $T$ the reduced denominator of $(1+T)/2$ is $1040384$, giving distance at least $1/1040384$ for $1\le |s|\le60$. The change is at most $30\cdot13/2^{50}$ and $Q\ge d>2^{66068480}$. Thus $Q<4P$.

Since $P\le\varphi(d)<d$, a positive preperiod would give $Q=2^{p+1}d\ge4d$, impossible. At $p=0$ the parity of $a$ gives the two bounds in the introduction. The residual denominator shapes are correspondingly narrow.

* For even $a$, $P>d/2$ forces $P=\varphi(d)$ and $d$ a prime power.
* For odd $a$, $P>d/4$ allows only a prime power with $\varphi(d)/P\in\{1,2,3\}$ or two distinct prime factors with $\varphi(d)/P=2$.

Indeed the index is integral and strictly less than 2 or 4, respectively. For $k$ distinct odd prime factors, $P$ divides the least common multiple of the $k$ prime-power totients. Those totients are even, so $2^{k-1}$ divides the index.

## 5. The last cyclic indices and family verdicts

All visits are now cyclic. Let $\ell_0=\min I_1$, $k=P-\ell_0$, and $b_d$ be the binary length of $d$. Then $2^k\le C_1<2^{k+1}$ and $N<b_d+R$. The following alternatives hold for **every** distinct active pair.

* If $D\ge2$, $\mathcal L>1$, so $B<\lambda d C_1<d\,2^{k+1}$. Since $B=2^P-1$ and the upper bound is even, $2^{\ell_0}\le2d$, hence $\ell_0\le b_d$. For a singleton $C_1=2^k$ the same reasoning gives $\ell_0\le b_d-1$.
* If $D=1$, (6) factors and $X-1$ cancels, giving $E\mid 5(K_0-b+cX)$. Rotate by $2^{Q-n}$ if $n>Q/2$. Positivity gives
  ~~~math
  E\le 5(K_0-b+c)2^{\lfloor Q/2\rfloor}
  =50\lambda d C_1\,2^{\lfloor Q/2\rfloor}.
  ~~~
  Thus $2^{\lceil Q/2\rceil-1}<50\lambda d C_1<2^{b_d+k+7}$, in particular $k>\lceil Q/2\rceil-b_d-8$.

In the first case $k\ge P-b_d>d/4-b_d$. In the second $k>d/2-b_d-8$. Both bounds exceed $b_d+R>N$ since $d\ge2^{b_d-1}$ and $b_d>66068480$. For instance $2^{b_d-3}>3b_d+8$ already at 32 and persists by doubling. Thus at least one visit satisfies $P-\ell\ge H_b$. In R4 this leaves other visits free to be late subject to (1)–(6).

| Family | Verdict at a rational global minimizer |
| --- | --- |
| R1, preperiodic only | Excluded by GF-673, also impossible by §4 |
| R2, early singleton | Open only at $p=0$ under §§3–5 and all inherited tests. In particular every prime $r\mid\gcd(d,P)$ must have $\mathrm{ord}_r(2)\mid Q$ by the cyclic-count condition |
| R3, late singleton | Excluded even with successful backward digit matching |
| R4, at least two cyclic visits | Open only at $p=0$ under §§3–5, with at least one early visit. For $r\mid\gcd(d,P)$ with $\mathrm{ord}_r(2)\nmid Q$, the count must be divisible by $r^{\min(v_r(d),v_r(P))}$ |
| R5, mixed | Excluded in full, independently of the number of preperiodic visits |

For example an R2 prime power $d=r^e$, $e\ge2$, is impossible for odd $a$. Indeed $P\le r^{e-1}(r-1)$ and the index is at most 3. If $r>3$, $r\mid P$ follows, and for $r=3$ the identity $\mathrm{ord}_{3^e}(2)=2\cdot3^{e-1}$ follows by expanding $(1+3)^{3^j}$ successively. Yet $\mathrm{ord}_r(2)>1$ divides $r-1$ and cannot divide $Q=r^e$. For even $a$ the same argument with $P=\varphi(d)$ leaves only $r=3$ among repeated prime powers since $\mathrm{ord}_r(2)\mid2r^e$ requires $r\mid3$.

## 6. Finite certificate and controls

The [verifier](verify.py) enumerates each proper divisor $1<d<2^P-1$ with exact order $P$, for $2\le P\le12$ (period 1 gives no $d$). Each unit $a_0\bmod d$ in $[1,d)$ gives a **pointed** cyclic pattern. Rotations are retained because they change the weights. There are 28 denominators and 2,998 pointed cycles. The counts of denominators by nonempty period are $1,2,3,1,4,2,15$ at $4,6,8,9,10,11,12$ respectively.

The graph is tested in the larger open model window $1/5<t<1/3$ by checking all six affine images at each sampled cut. No optimality outside $I$ is presumed. For each pattern the verifier takes $p=4$ and the largest odd $a=a_0+jd$ with $0\le j<16$ and $a/(16d)$ in the window. Such a choice exists because the allowed interval for $j$ has length $32/15>2$ and $d$ is odd. This preserves $S^4t=a_0/d$. It also tests $p=0$ at **every** $a_0/d$ in that window. This is exhaustive for the stated cycles and lifts only. The small moduli are structural tests far below the $67\,108\,864$-bit comparison scale.

On each cut the code builds one full itinerary, checks alignment, the seam, transport and reduced word denominator, and rotates that same word to the cells of the actual sweep tilts. It enumerates every pair of pieces. For each pair it computes both visit weights and the barycenter, checks (4), the corrected residue after division by 5 when applicable and the exact integral-length criterion, evaluates the endpoint drift signs using the cyclic ranks, and tests (6) with **those same** offsets and length. Off row 0 the words are just the transported model words. For integral cell coordinates the right cell is used for algebra only. A placed pair must start strictly in row 0 at both nonintegral coordinates and both rotated endpoints must lie strictly inside their assigned pieces. For such pairs the drift-difference identity is checked as well.

| Model | Cuts | Piece pairs | Integral length | Pass (6) | Placed | Placed and opposite | Also pass (6) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-bit lifts | 2,998 | 382,284 | 82,191 | 2,998 | 87 | 0 | 0 |
| Pure in window | 400 | 28,750 | 4,953 | 400 | 14 | 3 | 0 |

All passes of (6) are the single complete turn per cut, from the first to the last sweep piece. These always pass because $D=Q,b=c$. They give no placed opposite pair. For $Q\le256$ and every hit the verifier compares the integral criterion with (5) by direct summation or, for large full turns, by counting the ones in one word (each one occupies every position once). The three opposite cases all have one intervening cyclic visit. Piece numbering begins at zero.

| Cut | Pieces | $D$ | $b$ | $c$ | (6) |
| --- | --- | ---: | ---: | ---: | --- |
| $109/341$ | 5, 6 | 21 | 5450 | 8860 | fails |
| $187/585$ | 6, 7 | 36 | 4200 | 27600 | fails |
| $262/819$ | 6, 7 | 103 | 39630 | 15060 | fails |

Additional controls accompany the census.

* **Full denominator.** At each $6\le P\le12$ one cut with $d=B$ in the window has all lengths integral. The factorization test is applied with its actual size condition. A full turn is outside that condition.
* **Same piece and mesh.** At $T$ every visit misses $J$. At $5/12$ the two cyclic visits are $1/3,2/3$. The points $9/20,11/20$ cross the mesh $1/2$ within one piece. Replacing the left point by $2/5$ adds the preperiodic $5/12$ alone. In both cases the cyclic rank stays 1. Neither crossing certifies a tie.
* **Real twins.** The GF-645 active pair $2/7,4/7$ at $1/3$ has drifts $2/7,1/14$, both positive. It lies outside $I$.
* **Exact artificial offsets.** At $105/428$ use $P=106,n=53,D=17$, $c=1$ and $b=10 S_{53}(2^{45}-1)+2^{45}$. At $145/556$ use $P=138,n=533,D=24$ and the exchange formulas of §3 with $u=19,v_1=27$. These give genuine integer balances in the two orders and pass (6). Their offsets fail the tilt residue (4). They test the necessity of using both conditions. Neither is an admissible sweep witness.
* The verifier tests (7) for $32\le H\le80$, $1\le m<H$, $1\le P\le2H$, the prime and order calculations for odd $3\le d\le799$, localization at both ends of $I$, and 13 deliberate corruptions. All checks are unconditional in both interpreter modes. These finite ranges supply no extrapolation.

### Replay

From the repository root, copy only [verify.py](verify.py) to an empty scratch directory for each run. In its respective directory run

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Both must exit zero with empty stderr and stdout identical byte for byte to [expected.txt](expected.txt). The program uses only standard-library integers and exact fractions. It checks its own source for LF, floating or complex arithmetic constructors and literals, true division and removable assertions.

## 7. Boundary and editorial impact

**First unsupported implication.** The remaining R2 and R4 conditions do not establish equality with the specific weighted score in (5), or rule that equality out. A pair attaining that equality would still require the comparison with all other sweep scores, then a comparison over all cuts. No rational minimizer is exhibited or ruled out in full. Even exclusion of all rational minimizing cuts would leave uniqueness among irrational cuts and irrationality of the number $M$ separate questions.

**Profile 2.0.** Later update only. No correction to the inherited mathematical statements was found. Keep the cross-piece caveat and the separate questions about $t$, $Z(t)$ and $M$. This verdict concerns the public results cited here and does not assess private edition files.
