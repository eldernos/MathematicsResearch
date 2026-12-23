# CC-76 · Independent reconstruction of the finite wait

**Paper proof, conditional on the stated approximation inequality for general x.**
Base checked at `fb8d7fbefbe091c517bdfbc01f02783171a3085d`. The mathematical sources for this reconstruction are CC-76 in the [registry](../../docs/registry/CC.toml), [Literal](../../notes/phase86/Logarithm/Literal.md) and [Moving](../../notes/phase86/Logarithm/Moving.md) at that base. This is a model review. Cross-model review does not constitute independent human peer review.

## Result

Let $x$ be real, $\nu>2$ fixed, and $Q_0\ge1$. Suppose that for **every** integer $Q\ge Q_0$ and every integer $P$,

~~~math
|x-P/Q|>Q^{-\nu}.
~~~

Write $y_n=\|2^nx\|$ for distance to the nearest integer. Put $F_b(w)=b\min(w,1-w)$, $f_b=b/(b+1)$, $d_b=(b-1)/(b+1)$ and

~~~math
H_b(z)=f_b+\frac{d_b}{b}z,\qquad
h_b(0)=f_b,\qquad h_b(k+1)=H_b(h_{b^2}(k)),\qquad
c_r=h_2(r)/2.
~~~

These are Literal's levels, by expansion. Use $u_i=2^i$, $b_i=2^{u_i}$, $D_i=\prod_{j<i} d_{b_j}$, including $D_0=1$. All logarithms in charges are binary. Define

~~~math
C_i=\nu\log_2(2+2/b_i)-1+\log_2 D_{i+1},\qquad
M_0=\nu p-1,\qquad M_{i+1}=\nu M_i+C_i.
~~~

For all integers $p\ge2$ with $2^p\ge Q_0$, all integers $r\ge0$ and $t\ge p$, one has

~~~math
\left(\forall n\in[p,t]\cap\mathbb Z,\ y_n<c_r\right)
\quad\Longrightarrow\quad
t+1<M_r+1
=\nu^r(\nu p-1)+\sum_{i<r}\nu^{r-1-i}C_i+1.
~~~

In particular a hit occurs at some $p\le n\le\lceil M_r\rceil$. The onset is independent of depth. The constants $C_i$ decrease, with $C_0=(\nu-1)\log_2 3-1$. Thus the sum is at most $C_0(\nu^r-1)/(\nu-1)$, and $t+1<\nu^{r+1}(p+1)$ suffices. At $\nu=6$ one has the simpler **strict** $t+1<6^{r+1}p$, with integer improvements below. The growth factor per further depth is $\nu$.

## Finite descent and the two time indices

Start with $2y_n$, whose next value is $F_2(2y_n)$ by folding modulo one. At depth $i$ the available samples run from $a_i$ through $t$ in steps $u_i$, starting with $a_0=p$. They follow $F_b$ and lie in $[0,h_b(k))$, where $b=b_i$ and $k=r-i$. Write $h=h_b(k)$. All levels are at least $f_b$ and below one since $H_b(1)=1-1/(b(b+1))$. Left means strictly below $1/2$.

At the root discard the initial left run, if any, and call the first right index $v_0$. If none exists then $y_p=2^{-(t-p)}y_t<2^{-(t-p)}/4$, so approximation by the nearest integer divided by $2^p$ gives $t+1<\nu p-1$. Otherwise $y_p=2^{-(v_0-p)}y_{v_0}<2^{-(v_0-p)-1}$, giving $v_0<\nu p-1$ even for an empty left run.

At every reached level let $v_i$ start the right run. For $k=0$ its next sample, if present, would exceed $f_b$ since $F_b$ decreases on the right and fixes $f_b$. For $k>0$ put

~~~math
g_b(z)=f_b-d_bz,\qquad
\ell=b(1-h)=g_b(h_{b^2}(k-1))>1/(b+1).
~~~

If the run has $m\ge1$ samples followed by a left sample, that return is at $e=v_i+mu_i$, strictly between $\ell$ and $1/2$ in value. From it take every second sample. Each selected value $w$ lies in $(\ell,f_b]$. Indeed the intervening value, whenever present, is at least $f_b$ since $\min(w,1-w)\ge1/(b+1)$, and below $h$. Its image, when available, lies in $(\ell,f_b]$. Substitution of $w=g_b(z)$ gives $0\le z<h_{b^2}(k-1)$ and $F_b^2(g_b(z))=g_b(F_{b^2}(z))$ on such pairs. The first $z$ is **strictly right** since $g_b(1/2)=1/2$ and the return is left. Consequently

~~~math
a_{i+1}=v_{i+1}=e.
~~~

There is only one possible initial left run in the whole proof. The child starts one **old** spacing beyond the last right sample. Neither a complete pair at the end nor a further sample at the child is required.

Two identities hold for any sample $z$ at index $n$ of depth $i$ (including samples after the first). Define $L_i=H_{b_0}\circ\cdots\circ H_{b_{i-1}}$, with empty composition the identity. Then

~~~math
2y_n=\tfrac12+(-1)^iD_i(z-\tfrac12),\qquad
2y_{n-u_i+1}=L_i(z).
~~~

The first follows by composing the $g_b$, all fixing $1/2$. For the second, each selected parent sample has a right predecessor one parent spacing earlier. For the first selection it is the end of the right run, and thereafter it is the intervening sample just proved right. Its value is $1-g_b(z)/b=H_b(z)$. Applying the parent's second identity there subtracts another $u_i-1$ positions when descending from $i$ to $i+1$, giving total displacement $2u_i-1$. This induction proves also that the earlier index stays at least $p$. It explains why the earlier index serves for the denominator while $v_i$ serves for the next run.

## Denominator and charge

The slope of $L_i$ is $2D_i/b_i$, and $L_i(f_{b_i})=h_2(i)$. For clarity put $T_i=\prod_{j<i}(b_j-1)$. Since $\prod_{j<i}(b_j+1)=b_i-1$, we have $D_i=T_i/(b_i-1)$.
The identity $1-h_2(i)=D_{i+1}=T_i/(b_i+1)$ holds at $i=0$ and propagates because

~~~math
h_2(i+1)-h_2(i)
=L_i(H_b(f_{b^2}))-L_i(f_b)
=\frac{2D_{i+1}}{b^2+1}.
~~~

Thus $c_i=(b_i+1-T_i)/(2(b_i+1))$ has denominator dividing $b_i+1$ by oddness. Put $q=v_i-u_i+1\ge p$. Replace the distance $y_q$ by $c_i$ using the same nearest integer and sign for $2^qx$. The resulting rational $P/Q$ satisfies, with $z$ the sample at $v_i$,

~~~math
Q=2^q(b+1)=2^{v_i}(2+2/b),\qquad
|x-P/Q|=2^{-v_i-1}D_i|z-f_b|.
~~~

Here the earlier sample identity and the slope of $L_i$ give the exact error. No reduction or fixed prime support is needed. The error is nonzero by hypothesis. After $m$ right steps to a return $w=g_b(z')$, expansion gives $|z-f_b|=b^{-m}d_b z'$ with $1/2<z'<1$. Consequently

~~~math
v_{i+1}<\nu v_i+C_i+\log_2 z'<\nu v_i+C_i.
~~~

One may replace $z'$ in the upper bound by $h_{b^2}(k-1)$. This is a single approximation charge for the entire depth.

## Terminal sample and induction

Suppose the right run ends the sample list at $l=v_i+(m-1)u_i$, with value $w$. Then $l\le t<l+u_i$. For right $w$ the first sample identity and folding give

~~~math
2y_{l+1}=1-2D_i(w-1/2)=L_i(F_b(w)).
~~~

The affine expressions agree at $f_b$ by $1-h_2(i)=D_{i+1}$ and have slope $-2D_i$. This identity uses just **one original step**. If $l<t$ then $F_b(w)<h$ by strict increase of $L_i$ and $L_i(h)=h_2(r)$. In particular at $k=0$ this is impossible. Thus at depth $r$ the initial right singleton forces $t=v_r$.

For $k>0$, $h-f_b=d_b h_{b^2}(k-1)/b<d_b/b$. If $l=t$, then $|w-f_b|\le d_b/2$ by $1/2\le w<h$. If $l<t$, both $w<h$ and $F_b(w)<h$ hold. The former bounds the positive deviation by $d_b/b$, the latter bounds the negative deviation by $d_b/b^2$ on this branch. Thus in either case

~~~math
|w-f_b|\le d_b\,2^{-(t+1-l)}.
~~~

Expanding through the first $m-1$ right steps gives $|z-f_b|=b^{-(m-1)}|w-f_b|$, so the same rational comparison gives $t+1<\nu v_i+C_i$. This covers $m=1$ and every incomplete final block.

For padding we have $D_i>1/8$ for all $i$. Indeed $D_3=3/17$ and the remaining product is bounded below by $1-2\sum_{n\ge8}2^{-n}=63/64$, by multiplying out the elementary product loss bound. Hence $C_i>\nu-4>-2$. Starting from $M_0>3$, the $M_i$ strictly increase. The root bound starts $v_0<M_0$, each return gives $v_{i+1}<M_{i+1}$, early termination gives $t+1<M_{i+1}$, and full descent gives $t+1=v_r+1<M_r+1$. This proves the result including $r=0$. If there is no hit through $\lceil M_r\rceil$, the result contradicts that choice of $t$.

### Integer check for six

Set $B_0=6p-2$, $B_{i+1}=6B_i+A_i$ with $(A_0,A_1,A_2,A_3,\ldots)=(6,4,3,2,2,\ldots)$. The values of $2^{C_i}$ at the first four indices are

~~~math
243/2,\quad 3125/128,\quad 4259571/524288,\quad
50451970187565/8796093022208.
~~~

These are $(2+2/b_i)^6D_{i+1}/2$. In particular $C_2$ is **above** three. Monotonicity thereafter gives $C_i<3$ for $i\ge3$. In particular $C_i<A_i+1$ for each $i$, so a strict charge above $6v_i$ of less than $C_i$ costs at most the integer $A_i$. At $i=2$ use $C_2<4$ and $u_2=4$ to round down to an increment at most three before using the congruence. The strict comparison $C_i<3$ is used only from $i=3$.  Integrality now gives $v_i\le B_i$ and $t+1\le B_r+1$ by the same induction, with an early stop bounded by $B_{i+1}$. Even replacing every $A_i$ by six gives

~~~math
t+1\le B_r+1\le 6^r(6p-4/5)-1/5<6^{r+1}p.
~~~

In fact the return congruences remove all further additive charges from this integer envelope. For $i\ge2$ put $E_i=6^{i-2}(216p-32)$. We have $v_2\le B_2=E_2$, and $2u_i$ divides $E_i$ since $8$ divides $216p-32$. If $v_i\le E_i-1$ then $v_{i+1}\le6E_i-6+3<6E_i$. If $v_i=E_i$ then $v_{i+1}\equiv v_i\equiv0\pmod{u_i}$ and $v_{i+1}\le6E_i+3$. Since $u_i\ge4$, again $v_{i+1}\le6E_i=E_{i+1}$. At an early stop at $2\le i<r$, the bound $t+1\le E_{i+1}+3$ alone would leave a gap when $i+1=r$. For this case, if $t=l$ the endpoint is $1$ modulo $u_i$ when $v_i=E_i$, so $t+1\le E_{i+1}+1$. If $t>l$, the bound $|w-f_b|<d_b/b$ gives $l+u_i<6v_i+C_i$ by the same expansion, and $l+u_i$ is divisible by $u_i$ when $v_i=E_i$. Hence $t+1\le l+u_i\le E_{i+1}$. When $v_i<E_i$ the slack of six already suffices. Earlier stops at zero or one are covered by $B_1,B_2$. Therefore

~~~math
r\ge2\quad\Longrightarrow\quad
t+1\le6^{r-2}(216p-32)+1.
~~~

Only the last singleton costs an extra one. Charging two full runs at every level gave $36^{r+1}(p+4)$ in Moving. At $r=0$ the new integer bound reads $6p-1$, and at $r=1$ it reads $36p-5$.

## Shrinking margins

Let $P_i=\prod_{j<i}(1-1/b_j)$ and $\theta=1/2-P_\infty/4$. This product converges to a positive number by the finite sum of losses and the product loss bound on a sufficiently late tail. With $s=2^r$ and $a=2^{-s}$, $P_r=2T_r/b_r$ gives $c_r=1/2-P_r/(4(1+a))$. Subtract the infinite product. Its remaining factors after $1-a$ lose at most $\sum_{m\ge1}a^{2^m}\le\sum_{m\ge1}a^{2m}=a^2/(1-a^2)$. Thus

~~~math
0<\theta-c_r
\le\frac{P_r}{4}\left(\frac{a^2}{1+a}
 +(1-a)\frac{a^2}{1-a^2}\right)
=\frac{P_r}{2(1+a)}2^{-2s}<\tfrac12\,2^{-2s}.
~~~

Strict positivity uses $1-a<1/(1+a)$. Choose the least dyadic power $s\ge L/2$ for $L>2$. Then $s<L$ and the loss is below $2^{-L}/2$. Write $\alpha=\log_2\nu$, $\beta=1/\alpha=\log_\nu 2$. A no-hit interval would satisfy

~~~math
t+1<\nu(p+1)s^\alpha<\nu(p+1)L^\alpha.
~~~

In particular for **every** fixed $0<\delta<\beta$ and every sufficiently large integer $N$, taking $L=N^\delta$ gives a common hit in $[p,N)$ for any admissible $p$ with $\nu(p+1)N^{\alpha\delta}\le N$. The same conclusion holds at $L=\kappa N^\beta$ for fixed admissible $p$ and $0<\kappa\le[\nu(p+1)]^{-\beta}$. At six one can use any $0<\kappa<[6p-8/9]^{-\beta}$ since $t+1\le(6p-8/9)s^\alpha+1$ eventually. For $r\ge1$ we have $c_r>1/3$, so at that start

~~~math
y_n\ge\theta-2^{-L},\qquad
\|3\cdot2^nx\|=3y_n-1\ge3\theta-1-3\cdot2^{-L}.
~~~

For $x=\ln 2$, the two literal heads at $N=M=3^j$ obey the same simultaneous conclusions using the error estimate stated in Literal §2 as an input. Indeed $3(2/3)^N/R_{\rm cut}=o(2^{-L})$ for $R_{\rm cut}\ge1$ and $L=o(N)$, and distance is 1-Lipschitz. The unused half margin absorbs both errors. This transfer assumes that estimate without auditing its sources.

At six this replaces $\delta<\log_{36}2$ by $\delta<\log_6 2$. For $L=A\log_2 N$ with fixed $A>0$, take a fixed admissible $p_0$, $K=\lceil 2\nu L^\alpha\rceil$ and use disjoint intervals $[p_0K^j,p_0K^{j+1})$ contained in $[0,N)$. Each contains a hit by the last wait bound. The count is at least $\lfloor\log(N/p_0)/\log K\rfloor$, giving lower limit at least $1/\alpha$ after division by $\log N/\log\log N$ with natural logs. Fixed depth gives order at least $\log N$ by the same argument with $K=\lceil2\nu^{r+1}\rceil$. For fixed-level transfers use one higher depth and the fixed positive level gap.
## What the integral with the prime number theorem adds for ln 2

This separate specialization uses the prime number theorem in the form $\log\operatorname{lcm}(1,\ldots,m)=m+o(m)$ already used in Literal (natural logs here). In particular it justifies six and allows some room beyond its endpoint. Put $\lambda=\log(3+2\sqrt2)$ and $\mu=2\lambda/(\lambda-1)$. Every fixed $\nu>\mu$ works for $x=\ln 2$.

Indeed write $K(z)=3-z-2/z$, $L=\operatorname{lcm}(1,\ldots,m)$, and

~~~math
I_m=\int_1^2 K(z)^m\,\frac{dz}{z}
=A_m\ln 2+B_m/L.
~~~

Here $A_m$ is the integral constant Laurent coefficient. For each $j>0$, the coefficient at $-j$ is divisible by $2^j$, so integration of both nonconstant signs gives $B_m\in\mathbb Z$. Bounding the constant coefficient by the sum of absolute term weights at $z=\sqrt2$ gives $|A_m|\le(3+2\sqrt2)^m$. The nonnegative kernel has maximum $3-2\sqrt2=e^{-\lambda}$ at $\sqrt2$, so $\log I_m=-\lambda m+o(m)$ by integration on a fixed neighborhood where $K\ge e^{-\lambda-\epsilon}$ for each fixed $\epsilon>0$, followed by $\epsilon\downarrow0$.

Take $1/(\lambda-1)<d<\nu/(2\lambda)$ and $m=\lceil d\log Q\rceil$. Then $0<QLI_m<1/2$ eventually. Its distance to the integer $LA_mP+QB_m$ is at least $QLI_m$, hence $A_m\ne0$ and $|\ln 2-P/Q|\ge I_m/|A_m|\ge Q^{-2\lambda d+o(1)}>Q^{-\nu}$. This uses arbitrary denominators. Thus for ln 2 this prime number theorem argument gives every $0<\delta<\log_\mu 2$ (about $0.4528$ for the upper endpoint), by choosing $\mu<\nu<2^{1/\delta}$. It includes $\delta=\log_6 2$ through a **stronger input**. No claim is made at $\log_\mu 2$. No outside improvement of the irrationality measure is needed or audited here.

## Controls, failures and first gap

* At $x=3/17$ the distances cycle through $3,6,5,7$ over 17. Replacing $<$ by $\le$ allows indefinite survival at $c_2$. This rational tests the geometry only. At $x=51/125$, $r=2$, the distances through index four have numerators $51,23,46,33,59$ over 125. Starting at zero the first return is at one, the next at three, and index four already hits. The spacings at those returns are one and two. The last sample cannot be discarded.
* **Finite check.** Exact fractions for $x=a/d$ with odd $3\le d\le55$, $1\le a\le(d-1)/2$, depths zero through four and all strictly surviving prefixes $[0,t]$ with $0\le t\le20$ gave 5,610 cases (including unreduced repetitions). Remove only the root's initial left run, then repeatedly descend from the first left after the right run by applying $(f_b-w)/d_b$ to every other remaining sample. The earlier-index and one-step identities held, as did the terminal inequalities. There were 616 early right terminations with $l<t$ and 205 full descents ending on a right singleton, including depth zero. These checks supply no approximation hypothesis.
* The long right runs cannot just be omitted. Any prescribed positive lengths at levels $0,\ldots,r-1$ are possible for a finite trajectory. Start with a single value strictly between $1/2$ and $f_{b_r}$ and reverse the descent. Given the child list, apply $g_b$ to each sample and insert between consecutive images the $F_b$-image of the former. These inserted values are right and below $h$ because the following selected value exceeds $\ell$ and equals their $F_b$-image by the two-step identity (the intermediate value is at least $f_b$). Prepend any positive number of right preimages using $w\mapsto1-w/b$. The first selected value is left and above $\ell$, and each preimage stays right and below $h$. At the root prepend any number of left preimages by halving, then take half the first folded value as $x$. This also checks the finite boundaries independently.
* Even the scalar upper bounds allow multiplication by nearly $\nu$ at each depth. For fixed $r$ and arbitrarily large $p$, take $v_0=\lfloor\nu p\rfloor-4$ and each $v_{i+1}$ the greatest integer congruent to $v_i$ modulo $u_i$ strictly below $\nu v_i+C_i-1$. The increments are positive for large $p$ and the branch inequalities hold even with the actual $\log_2 z'>-1$. At the root $2y_{v_0}\ge1/2$ leaves ample slack. This gives $v_r=\nu^{r+1}p+O_{r,\nu}(1)$ in the separate run estimates. This is sharpness for those inequalities only. The reverse construction does not establish the all-denominator hypothesis with a common onset for such examples.
* The first gap at $\delta=\log_\nu 2$ with unit coefficient is that $s^\alpha$ can approach $N$ in relative size just after dyadic rounding jumps. The prefactor depending on the admissible start no longer disappears. A stronger measure or additional joint control of successive runs could change that conclusion. The proof gives no failure theorem at this endpoint, no exact limiting hit, no positive density and no specified ternary recurrence. Fixed prime support alone supplies no uniform onset for the factors $b_i+1$.
