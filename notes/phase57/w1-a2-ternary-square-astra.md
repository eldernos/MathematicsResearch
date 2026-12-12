# Ternary square columns of √5 and the cost of omitting 1

**Target quantifiers.** For every $K$, find $n>K$ with $a_n(\sqrt5)=1$. The corresponding targets for $\varphi,\sqrt2,\sqrt8$ each concern their own subsequence. **Open.**

**Previous best.** Phase 56 forces $a_{m+2}=1$ for $\sqrt5$ at a cut $m\ge4$ with $a_{m+1}=0$ and square residue in $[1/20,9/20]$. Under eventual omission of 1, Phase 51 gives square-root lower counts for each of 0 and 2. [Phase 56 residue test, §1](../phase56/w2-ex-ternary-norm-carry-sol.md) · [Phase 51 endpoint estimates](../phase51/w1-a2-quadratics-words-deg-astra.md#radix-and-degree-specializations)

**First missing implication.** This route needs the genuine square residues to enter a forbidden interval at arbitrarily large cuts. Lower bounds for the number of available positions or pairs do not upper-bound the compensating pairs at those cuts.

**New input.** For $\sqrt5$ at $m\ge4$, at least one of the next two digits is 1 whenever $4/81\le r_m\le1/2$. At $m\ge12$, the interval $0\le r_m\le1/20000$ forces a 1 within the next six digits. Thus every sufficiently late cut of an avoider has positive truncated pair mass bounded away from zero. On square-root-sparse scales, both digit supports obey local lower bounds for ordered pair sums in residue classes, with the carry determined modulo eight by the actual early prefix.

**Surviving control.** An aperiodic outer-only word containing a full progression of each outer digit satisfies the unwrapped mass and pair-count bounds in both orientations (§6). The fractional part still has to satisfy the signed norm at every cut.

**Smallest worthwhile theorem.** Every sufficiently late pair of 2s at positions $i,j\ge4$ gives a cut $m=i+j-4$ with more than $1/2$ unit of weighted square mass if 1 is eventually absent. Removing that unordered pair, including both orders when $i\ne j$, leaves more than $65/162$. A stronger interval consequence excludes an outer digit supported eventually on one class modulo three with ordered pair count $\pi N+o(N)$ on square-root-sparse scales (§5).

## 1. What is retained when the prefix is squared

**Paper proof.** Write $x=a_0+\sum_{i\ge1}a_i3^{-i}$ for the larger root of $X^2+BX+C$ with $B,C\in\mathbb Z$, $D=2x+B>0$, $h=3^m$, $P_m=\lfloor hx\rfloor$ and $v_m=hx-P_m$. For $\sqrt5$ the data are $(a_0,B,C,D)=(2,0,-5,2\sqrt5)$. Let $C_e(N)$ count positions $1\le i\le N$ with digit $e$ in the original root. All four roots here are irrational, so the fractional tails lie strictly between 0 and 1. Define the ordered columns and their **unreduced** mass by

$$
 W_k(m)=\sum_{\substack{i+j=k\\1\le i,j\le m}}a_i a_j,\qquad
 S_m=\sum_{k=m+1}^{2m} W_k(m)3^{m-k}.
$$

Expanding $P_m^2/h$ gives $a_0^2h+2a_0\sum_{j=1}^m a_j3^{m-j}+\sum_{k=2}^{2m}W_k(m)3^{m-k}$. The first two terms and all columns through $k=m$ are integers. Euclidean remainder therefore gives

$$
 r_m=(P_m^2\bmod h)/h=\{S_m\},\qquad
 Q_m=P_m^2+BhP_m+Ch^2=-h D v_m+v_m^2.
$$

Put $w_m=Dv_m-v_m^2/h$. Then $r_m=\{-w_m\}$ and

$$
 T_m=S_m-Q_m/h=S_m+w_m=\lfloor S_m\rfloor+\lceil w_m\rceil .
 \tag{1}
$$

This integer includes wrap-around even when $w_m$ is integral. It also has a column recurrence. With $c_n=(2a_0+B)a_n+\sum_{i+j=n,\ i,j\ge1}a_i a_j$, one has $T_0=-(a_0^2+Ba_0+C)$ and $T_n=3T_{n-1}-c_n$. Indeed $(1)$ cancels exactly the columns after $m$ in the squared prefix, leaving the negative weighted sum of the constant and all $c_n$ through $m$. Equivalently $T_m=\sum_{n>m}c_n3^{m-n}$ by absolute convergence and the polynomial identity. The full coefficient at a late column $n$ includes $2a_0a_n=4a_n$ for $\sqrt5$.

An avoidance threshold $L$ means $a_n\in\{0,2\}$ for $n>L$. At $m\ge2L$, the part of $W_k(m)$ involving early fractional positions, for $k>m$, is exactly

$$
 2\sum_{\substack{1\le j\le L\\L<k-j\le m}} a_j a_{k-j}.
$$

For smaller $m$, the defining ordered sum also retains early–early pairs. One early 1 at position 2 and a late 2 at position 5 already contribute 4 to column 7 at $m=5$. In particular **every** $W_k(m)$ with $k>m\ge2L$ is a multiple of four under avoidance. An off-diagonal late pair contributes eight, a late diagonal contributes four, and an early–late pair contributes $4a_j$. Thus individual column values 1, 2 and 3 cannot supply an unbounded family of exceptions after the threshold. Treating $a_0$ as a fractional endpoint in $S_m$ would add a spurious residue. Dropping it from $c_n$ would change the integral carry.

**Audit verdict for the coordinator deduction — proved as written.** Take $i\ge3$, $a_i=2$ and $m=2i-2$. Then $i\le m$ and its diagonal contributes 4 to $W_{m+2}(m)$. Under the three stated column hypotheses,

$$
 S_m=\frac{0}{3}+\frac49+E,\qquad
 0\le E=\sum_{k=m+3}^{2m}W_k(m)3^{m-k}\le\frac1{180}.
$$

The identity $9/20-4/9=1/180$ gives $4/9\le S_m\le9/20<1$, so the reduction has zero carry and $r_m=S_m$. If $a_{m+1}=0$, then $0<v_m<1/3$, $0<w_m<D/3$, and the residue puts $w_m$ in an integral translate of $[11/20,19/20]$. The inequalities $D/3<1+11/20$, $D/9<11/20$ and $19/20<2D/9-1/729$ select the unshifted interval and imply $1/9<v_m<2/9$, using $v_m^2/h<1/729$ for $h\ge81$. Thus $a_{m+2}=a_{2i}=1$. All inclusions allow equality in the hypothesis. The $1/180$ is the exact slack up to the stated old arc endpoint.

## 2. Two forbidden residue intervals at arbitrary cuts

**Paper proof.** For $\sqrt5$, if the next two digits are outer, then $j/9<v_m<(j+1)/9$ with $j\in\{0,2,6,8\}$. The function $v\mapsto Dv-v^2/h$ is increasing. Since $D<9/2$, subtracting the integer $j/2$ from $w_m$ gives

$$
 8D/9-4-64/(81h)<w_m-j/2<D/9-1/(81h).
$$

The left endpoint is attained as a bound from $j=8$, the right from $j=0$. Reflecting modulo 1 leaves the closed gap between $4-8D/9+64/(81h)$ and $1-D/9+1/(81h)$. For $m\ge4$ the first endpoint is below $4/81$ and the second is above $1/2$, by $447/100<D<9/2$. Consequently

$$
 4/81\le r_m\le1/2\quad\Longrightarrow\quad
 1\in\{a_{m+1},a_{m+2}\}.
 \tag{2}
$$

This covers a following 2 as well as a following 0. At $m=2i-2$, outer digits at both positions force $S_m>1/2$ because $S_m\ge4/9$. The excess over the diagonal exceeds $1/18$. At $m=i+j-4\ge4$, endpoints $i,j\ge4$ with digit 2 both fit the prefix. Their contribution is $4/81$ for a diagonal and $8/81$ for a distinct pair. Again $S_m>1/2$, even if $S_m$ wraps. The respective excesses exceed $73/162$ and $65/162$. For distinct pairs sharing a sum, this is a single cut.

**Paper proof.** If $m\ge12$ and $r_m\le1/20000$ then there is a 1 in positions $m+1,\ldots,m+6$. In fact $0<w_m<D$ and $r_m=\lceil w_m\rceil-w_m$. A residue this small gives $j-1/20000\le w_m\le j$ with $j\in\{1,2,3,4\}$ (the translate $j=5$ exceeds $D+1/20000$). Hence

$$
 (j-1/20000)/D\le v_m<(j+3^{-12})/D.
$$

Multiplying by 729 puts this interval strictly between $163j$ and $163j+1$ for $j=1,2,3,4$. Square the positive endpoints against $D^2=20$ to check. The four six-place ternary words for $163j$ are $020001,110002,200010,220011$. Each contains 1. This proof treats $r_m=0$ and needs no assumption on the previous digit.

There is a precise exception on reflecting $\sqrt5$ to $y=3-\sqrt5$. If $r_m(y)\le1/20000$, then **either a 1 occurs in the next six places or the next ten digits of $\sqrt5$ are all 2**. Indeed $r_m(y)=\{Dv+v^2/h\}$ for $v=v_m(y)$. Write $Dv+v^2/h=j+r_m(y)$, where $0\le j\le4$. For $j\ge1$ the larger interval $729[j-1/20000,j+1/20000]/D$ is already contained in $(163j,163j+1)$, by the same four square comparisons. Reflection preserves a middle digit. For $j=0$ one has $0<v<1/(20000D)<3^{-10}$, giving ten consecutive reflected zeros. In particular, under six-digit avoidance, $S_m(y)\le1/20000$ implies $T_m(y)=0$ by (1). Section 4 rules this out at $m\ge2L$ whenever $P_L(\sqrt5)$ is odd, because the reflected carry is then odd.

**Paper proof with Finite certificate.** The same calculation for $\varphi,\sqrt2,\sqrt8$ gives a forbidden initial interval $[0,\delta]$ whenever the next $\ell$ digits are outer, uniformly at $m\ge12$. In order $\sqrt5,\varphi,\sqrt2,\sqrt8$, the pairs $(\ell,\delta)$ are

$$
 (6,1/20000),\quad(5,3/1000),\quad(3,9/1000),\quad(3,19/1000).
 \tag{3}
$$

For a second family of cut tests, reflect the digits using $y=\lceil x\rceil-x$. Its fractional digits are $2-a_i$, its integer part is zero, and its polynomial has derivative $-D$ at $y$. Equations (1) hold with this signed derivative, its own coefficients, and $v_m(y)=1-v_m(x)$. For each orientation, **eight** following outer digits exclude the entire closed interval $[4/9,4/9+\gamma]$. The forward and reflected values of $\gamma$, in the same root order, are

$$
 (1/18,1/800),\quad(1/3000,1/25),\quad
 (1/160,1/15),\quad(1/27,1/2000).
 \tag{4}
$$

Here is the finite reduction for (3) and (4). The squared derivatives are $20,5,8,32$. Put $d_-=\lfloor10^8D\rfloor/10^8$, $d_+=d_-+10^{-8}$, and $[a,b]=[z/3^\ell,(z+1)/3^\ell]$ for every outer word $z$ of the required length. Monotonicity bounds the unwrapped residues in the forward and reflected cases respectively by

$$
 [-d_+b,-d_-a+a^2/3^{12}],\qquad [d_-a,d_+b+b^2/3^{12}].
$$

For (3) the true forward value is strictly negative, so only positive integer translates can give the forbidden interval. For (4) the translates $-7,\ldots,7$ suffice since $D<6$. A closed interval passes the exclusion only if its endpoint comparison with the forbidden interval is strict. The verifier checks the $2^\ell$ words in each row of (3), and all $2^8$ words in each of the eight orientations of (4). Thus if 1 is eventually omitted, **each late occurrence of either outer digit** produces at $m=2i-2$ a weighted excess greater than the corresponding $\gamma$ after its own diagonal is removed.

## 3. Distinct positions, localized pair sums, and endpoint errors

**Paper proof.** Write $A(v)=\sum_{1\le i\le v}a_i$ and $E(v)=\{1\le i\le v:a_i>0\}$. For $0\le u<v$ and an integer $H\ge1$, let $J$ be the number of **distinct** occupied columns of $E(v)+E(v)$ in $(u,v-1+H]$. At most $HJ$ cuts in $[u,v)$ have such a column in their next $H$ positions. For all remaining cuts the terms in $S_m$ come from $k>m+H$. Each ordered pair contributes at most $\sum_{j>H}3^{-j}=1/(2\cdot3^H)$ times its product over those cuts. From (3), for $u\ge12$,

$$
 v-u\le HJ+\ell\,\#\{u<i\le v-1+\ell:a_i=1\}
       +\frac{A(v)^2}{2\delta\,3^H}.
 \tag{5}
$$

A single digit 1 can account for at most $\ell$ distinct cuts. At an individual avoiding cut with no occupied column in the next $H$ places, $S_m\le2m/3^H$ by $W_k(m)\le4m$. Thus an actual avoiding prefix has an ordered pair of indices at most $m$ in $(m,m+H]$ whenever $2m/3^H\le\delta$.

There is a stronger density bound when the total number of nonzero digits is small. For every forward root $w_m>0$, hence $T_m\ge1$. Sum $1\le S_m+Dv_m$ over cuts missing a nearby column and use $3v_m=a_{m+1}+v_{m+1}$. This yields the unconditional finite inequality

$$
 v-u\le HJ+\frac{A(v)^2}{2\cdot3^H}
 +\frac D2\big(A(v)-A(u)+v_v-v_u\big).
 \tag{6}
$$

The boundary difference lies strictly between $-1$ and $1$. For example, along any sequence with $|E(N)|\le(K+o(1))\sqrt N$, the lower limit of $|(E(N)+E(N))\cap[1,N]|/N$ is at least $(1-2K^2/3^H)/H$ for every fixed $H$. Only $H-1$ terminal positions can be lost when replacing $N-1+H$ by $N$ (when $H=1$ there are none). With $K=2,H=3$ this gives $19/81$. Under eventual omission of 1, removing every pair with an index at most $L$ loses at most $2L|E(N)|$ distinct columns. This is $o(N)$ on the stated scales, even with an arbitrary genuine prefix.

For the individual diagonal constraints (4), take any finite set $I$ of eligible positions of one color, write $S_m$ in that orientation and set $v=\max_{i\in I}(2i-2)$. Summing the excess gives more than $\gamma |I|$ for nonempty $I$. Since the cuts are distinct and even, one fixed ordered pair of positions $\le v$ has total geometric weight at most $(1/3)/(1-1/9)=3/8$. In particular the total product mass of ordered pairs occurring as competitors in this sum exceeds $8\gamma |I|/3$. This permits another diagonal as a competitor. It counts occurrences of each ordered pair once in the total product mass. The Phase 51 bounds cited above give $\gg\sqrt X$ distinct cuts of **each** color through $2X$ under eventual avoidance. The $O_L(|E(v)|)$ early–late columns can be of that same order in this diagonal-only count. Equations (5) and (6) gain from using all cuts.

## 4. The exact carry modulo eight for either outer digit

**Conditional · Paper proof.** Suppose $x=\sqrt d$, $d\in\{5,2,8\}$, and $a_i(x)\ne1$ for $i>L$. Fix $e=2$ or $0$. Use $t=x$ for $e=2$, $t=K-x$ for $e=0$, $K=\lceil x\rceil$. Write $b_j$ for the digits of $t$ including its actual integer part $b_0$. Thus $b_j=2$ at the late positions of color $e$. The polynomial coefficients $(B_t,C_t)$ are $(0,-d)$ and $(-2K,K^2-d)$, respectively. Put

$$
 Z(t')=\#\{L<i\le t': b_i=2\},\quad Q_L=P_L(t)^2+B_t3^L P_L(t)+C_t3^{2L}.
$$

In terms of the **original** prefix $P=P_L(x)$, this $Q_L$ is $U^2-d3^{2L}$, where $U=P$ forward and $U=P+1$ reflected. This follows from $P_L(K-x)=K3^L-P-1$. At every $m\ge2L$, let $\lambda_m$ be the representative in $\{1,\ldots,8\}$ of

$$
 -3^{m-2L}Q_L
 -4\left[Z(\lfloor m/2\rfloor)+(B_t/2)Z(m)
                  +\sum_{j=0}^{L}b_j Z(m-j)\right]\pmod8 .
 \tag{7}
$$

Then $T_m(t)\equiv\lambda_m\pmod8$. To see this, expand the negative polynomial head in (1). The prefix through $L$, squared in its entirety, contributes $-3^{m-2L}Q_L$. Every distinct late–late pair contributes a multiple of eight. A late diagonal contributes four. Each early–late pair with early index $j$ contributes $4b_j$ and the late linear coefficient contributes $2B_t$. The powers of three on the latter terms are odd. This proves (7), including early ones, $j=0$, and the shift of the count by each early position.

For $t=x$ the carry is positive at every cut. The following positivity estimate treats the reflected polynomial.

**Paper proof with External input.** Along any sequence $N\to\infty$ with $Z(N)=O(\sqrt N)$, all but $o(N)$ of the reflected carries $T_m(t)$ for $0\le m<N$ are positive. Here is a direct specialization of the Phase 51 gap argument. Consecutive nonzero positions $p<R$ of the reflected digits have $R/p\to1$. Indeed $\|3^pt\|\le3^{1+p-R}$, whereas Ridout gives $\|3^pt\|>c_\epsilon 3^{-\epsilon p}$ for every $\epsilon>0$. It applies to the fixed real quadratic irrational $t$ and the prime 3. [Bennett and Bugeaud, equation (1.2), p. 259](https://personal.math.ubc.ca/~bennett/BeBu-Acta-2012.pdf#page=1) · [Phase 51 interval proof](../phase51/w1-a2-quadratics-words-deg-astra.md#an-interval-theorem-for-ordered-position-sums)

In a gap $p\le m<R$ the entire negative linear contribution to the full series for $T_m$ has magnitude at most $3|2b_0+B_t|3^{m-R}$. Choose an integer $g$ with $3^g>3|2b_0+B_t|$. If $R-p-g$ is large, take the largest nonzero position $s\le R-p-g$. The pair $p,s$ gives a positive term at $p+s$. At every $p\le m<p+s$ it dominates the negative bound, since $3^{m-(p+s)}\ge3^g3^{m-R}$. All remaining square terms are nonnegative. The ratio estimate on successive positions gives $s\ge(1-\epsilon)(R-p-g)$ for all sufficiently large gaps. Including short gaps, at most $\epsilon(R-p)+O_\epsilon(1+g)$ cuts per gap remain. There are $O_L(1+Z(N))$ gaps through $N$ and the last incomplete gap has length $o(N)$. Sum, divide by $N$ and let $\epsilon$ decrease to zero. On positive cuts $T_m\ge\lambda_m$, including when the residue vanishes and $\lambda_m=8$.

## 5. A residue-class inequality for the triangular convolution

**Conditional · Paper proof.** Keep the hypotheses of §4 and any sequence of scales with $Z(N)=O(\sqrt N)$ for the **chosen** color. Fix $q\ge1$ and $r$ modulo $q$. Write $d_r(k)$ for the representative in $\{1,\ldots,q\}$ of $k-r$ modulo $q$. Uniformly in integers $0\le u<v\le N$,

$$
 4\!\!\sum_{\substack{i,j>L,\ b_i=b_j=2\\u<i+j\le v}}
       3^{\,q-d_r(i+j)}
 \ \ge\ (3^q-1)
 \!\!\sum_{\substack{u\le m<v,\ m\ge2L\\m\equiv r\pmod q}}\lambda_m-o(N).
 \tag{8}
$$

All sums on the left count ordered pairs, including repeats. The error may depend on the fixed word, $L,q$ and the sparsity bound. The forward proof is elementary. The reflected proof uses the spacing input from §4.

For the proof delete the final $J=\lceil3\log_3(N+2)\rceil$ cuts of the interval (or the whole interval if shorter), and any nonpositive carries. The lost right-hand sum before multiplication by $3^q-1$ is $O(J)+o(N)$, uniformly. In the forward orientation, $S_m\ge\lambda_m-Dv_m$ on the retained cuts. The total loss from the $Dv_m$ is $O_L(1+Z(N))$ by the telescoping identity in (6). In the reflected orientation $S_m=T_m+Dv_m+v_m^2/3^m\ge\lambda_m$. Sum over the retained cuts congruent to $r$.

For each $k=i+j$ the sum of its geometric weights over even the entire one-sided progression $m<k,\ m\equiv r\bmod q$ is $3^{q-d_r(k)}/(3^q-1)$. Restricting to $\max(i,j)\le m$ or to an interval only decreases it. Columns at most $u$ are absent. For $k>v$ the deleted buffer bounds their total by $A_t(N)^2/(2\cdot3^J)=o(1)$, where $A_t$ is the fractional digit sum in this orientation. The total contribution of ordered pairs with an early fractional endpoint is $O_L(1+Z(N))$ by the geometric sum, because $A_t(N)=O_L(1+Z(N))$. All remaining products are 4. This gives (8). The exact finite weight for a given ordered pair is the sum of $3^{m-i-j}$ over $u\le m<v$, $m\equiv r\bmod q$ and $\max(i,j)\le m<i+j$. This formula works without any buffer or sparsity assumption.

**Consequences for $\sqrt5$.** For $U$ odd, (7) is zero modulo four, so $\lambda_m\ge4$. For $U$ even it is $3^m\bmod4$, with least positive representatives 1 and 3 on even and odd $m$. Thus the two colors have respective lower mean weights 4 and 2 in an order fixed by the parity of the true prefix $P$. If $q$ is odd the same means apply on **each** class $r$ up to an $O(1)$ boundary discrepancy for the mod-four lower weights. The modulo-eight formula retains any further excess above these means.

* Taking $q=1$ gives the uniform lower interval pair mass $\kappa_e(v-u)-o(N)$ with $\kappa_e=2$ for the color with $U$ odd and 1 for the other. Along a finite liminf subsequence, the empirical support measure $N^{-1/2}\sum_{i\le N,\ i>L,\ b_i=2}\delta_{i/N}$ has subsequential compact limits. Equation (8) makes its convolution square dominate $\kappa_e\,dt$ on $[0,1]$ by testing interior intervals and using that the endpoints have zero Lebesgue mass. Hence $\liminf C_e(N)/\sqrt N\ge\sqrt{\kappa_e\beta_2}$, where $\beta_2$ is the infimum of squared mass for a nonnegative measure on $[0,1]$ with square dominating $dt$ there. If the liminf is infinite the claim is immediate. The usual quadrant disk count also gives $\limsup C_e(N)/\sqrt N\ge2\sqrt{\kappa_e/\pi}$. An eventual envelope $C_e(t)\le c\sqrt t$ bounds the ordered triangle count by $(\pi c^2/4+o(1))N$ by counting lattice points, whereas (8) supplies $\kappa_e N-o(N)$. A finite initial segment costs $O(\sqrt N)$ on these scales. [Phase 51 moment deductions](../phase51/w1-a2-quadratics-words-deg-astra.md#from-interval-mass-to-digit-counts) · [Phase 55 finite lower certificate for $\beta_2$](../phase55/w2-hail-engine-sol.md#quadratic-convolution)
* If all sufficiently late positions of color $e$ belong to a single class $a\bmod q$ with $q$ odd, take $r=2a$. The weight on every late column is 1. The finitely many exceptions cost $O_L(\sqrt N)$ with the constant enlarged for their positions. The ordered count with $u<i+j\le v$ is at least $\kappa_e(3^q-1)(v-u)/(2q)-o(N)$. At $q=3$ this is $13(v-u)/3-o(N)$ for either color and $26(v-u)/3-o(N)$ for the color with odd $U$. More generally, at a fixed sparse scale, the same asymptotic conclusion holds if only $o(\sqrt N)$ positions through $N$ are outside the class along the chosen sequence, since the pair loss is $o(N)$.
* The same formula (8) applies to $\sqrt2$ and $\sqrt8$. For $\sqrt8$, even $U$ gives the weight lower bound 4, odd $U$ gives alternating mod-four lower weights 3 and 1. For $\sqrt2$, odd $U$ gives alternating lower weights 1 and 3. With even $U$ one has $-Q_L\equiv2\bmod4$. On an odd-step progression the first term of (7) then alternates between 2 and 6 modulo eight. The bracket in (7) changes on only $O_{L,q}(1+Z(N))$ steps, by charging each jump of the finitely many shifted counting functions. Between changes its multiple of four preserves or interchanges 2 and 6. Complete two-step runs therefore have mean 4, with $o(N)$ total boundary loss. This gives the same two choices of $\kappa_e$ and the same odd-modulus corollary. The even linear coefficient used in (7) is specific to the radical rows. The residue intervals and (5)–(6) also apply to $\varphi$.

For fixed $q$, (8) can retain all $q$ linear inequalities on the nonnegative vector of ordered pair counts classified by their sums modulo $q$. It allows many competing representations in a single column but discounts them exponentially according to their distance from the charged class of cuts.

**An explicit bound on positions outside a class.** Suppose $C_e(N)\le(2+o(1))\sqrt N$ along a sequence, and fix any class $a\bmod3$. At least $(1/96-o(1))\sqrt N$ occurrences of $e$ through $N$ lie outside $a$. For the color with odd $U$ in $\sqrt5$ the coefficient improves to $7/48$. Indeed, put $M=Z(N)$, let $B$ count late occurrences outside $a$, and take $r=2a$ in (8). A pair within the class has weight 1. Every other pair has weight at most 9 and there are at most $2BM$ such ordered pairs. The left sum before its factor 4 is consequently at most $M^2+16BM$. Its lower bound is $13\kappa_e N/3-o(N)$. Substituting $M\le(2+o(1))\sqrt N$ gives both constants. This counts distinct digit positions even when many pairs share a sum. If a global count envelope also gives an upper triangular pair bound $V(N)$, one may replace $M^2$ by $V(N)$ in the same inequality.

For $\sqrt5$, the lower bound $19/81$ for the density of distinct columns in §3 also holds for the reflected color on such scales. Discard its $o(N)$ nonpositive cuts and use $S_m\ge1$ at the others in the geometric proof of (6). In the color with $U$ odd one may instead use the positive carry lower bound 4 on all retained cuts. In its forward orientation the total linear loss is $O(\sqrt N)$, and in the reflected orientation there is no linear loss. The density bound becomes $(1-2K^2/(4\cdot3^H))/H$ at $M\le(K+o(1))\sqrt N$. At $K=2,H=2$ this is $7/18$. Removing the fixed early endpoints costs $o(N)$ distinct columns in both orientations.

## 6. Controls and what the counting theorem distinguishes

**Paper proof.** For the Phase 56 control with 2s at $i=28\cdot2^k$ and zeros elsewhere, take $m=2i-2$ or $2i-4$. The largest available position is $i$, and any sum other than $i+i$ is at most $3i/2\le m$. Thus $S_m=4/9$ or $4/81$, respectively. The next two digits are outer at every one of these cuts. This violates (2) for each $k$, including cuts with no preceding 2. The earlier control passed the earlier tests at its designated $20$ cuts. [Phase 56 control](../phase56/w2-ex-ternary-norm-carry-sol.md#4-control-and-first-missing-implication)

An irrational control meeting the previous square-root counts and the scalar interval bounds takes 2s at the distinct positions

$$
 E=\{3\lceil k^2/12\rceil:k\ge1\}
$$

and zeros elsewhere, with any fixed initial prefix replaced by a genuine prefix if desired. The positions are $k^2/4+O(1)$ and eventually distinct, so $C_2(N)=2\sqrt N+O(1)$ and $C_0(N)=N-O(\sqrt N)$. The growing gaps have relative size tending to zero. The ordered triangle has $\pi N+O(\sqrt N)$ pairs. Before rounding, the index pairs lie in a quarter disk of radius $2\sqrt N$ in the positive lattice, with $O(\sqrt N)$ boundary cells. Bounded perturbations of squared radii and finitely many deletions have the same error. Subtracting at two endpoints gives the corresponding uniform interval estimate. Thus even the scalar pair-mass coefficient 2 is accommodated. But $\pi<13/3$, so (8) excludes this control on every large scale. This example permits arbitrary early ones and has enough distinct positions of both outer digits.

An alternative with zero-density sumset rounds $k^2/4$ upward to the next multiple of $q_k=2^{1+\lfloor\log_4 k\rfloor}$. The rounding error is $O(\sqrt k)$ and the positions are eventually distinct, still giving $C_2(N)=2\sqrt N+O(1)$. For every fixed power of two $q$, all but finitely many positions are multiples of $q$. The exceptional positions produce only $O_q(\sqrt N)$ sums through $N$, so the upper density of the sumset is at most $1/q$ for every such $q$. This contradicts the explicit $19/81$ from (6). [Binary construction motivating this rounding](../phase56/w2-ex-quad-rescaling-astra.md#3-a-sharp-loss-of-information-in-the-rescaled-measures)

For a control surviving the *unwrapped* lower bounds, put 2 at positions $0\bmod4$ and 0 at positions $2\bmod4$. At odd positions put 2 precisely at $2^{k+1}+1$, $k\ge0$. These odd-index marks have unbounded gaps and are infinite, so the odd subsequence, and hence the full word, is aperiodic. In either orientation, the first positive multiple of four after $m$ has $\gg m$ ordered representations within $[1,m]$ using the fixed progression of the chosen color. Thus each $S_m\gg m$ even after removing one pair. Both colors have positive density and supply linearly many distinct sum columns, and neither has a square-root-sparse subsequence. This explains how every diagonal can have competitors. No congruence to the actual quadratic norm at all cuts is asserted for this control.

## 7. Wave II exchange and replay

**Paper proof.** At arbitrary $m$ pass the true prefix $P_m$, signed derivative in the chosen orientation, $W_k(m)$, $S_m$, its integer part and $r_m$. Equation (1) gives the exact signed endpoint correction. A word of length $\ell$ following the cut restricts $v_m$ to its open ternary interval, and §2 gives rational enclosing intervals including the $v_m^2/3^m$ error. To update by one digit $a$, each old $a_j$ contributes $2aa_j$ at $k=m+1+j$ and the new diagonal contributes $a^2$ at $2m+2$. In a finite truncation after column $m+H$, the discarded mass is nonnegative and at most $2m\,3^{-H}$. Intersect the resulting interval with integer translates of the test arc before deciding a cut, since fractional parts are discontinuous at integers. For classwise counting pass $L,P_L$, the orientation, (7), the pair counts by residue on $(u,v]$, and the exact geometric weight following (8). The two signs use different square residues.

**Kernel-verified.** The Phase 56 doubling theorem identifies recurrence of 1 in $2x$ with recurrence of both outer digits in $x$. Integer translation and $2\varphi=1+\sqrt5$ transport the first target to $\varphi$, and $2\sqrt2=\sqrt8$ transports the other pair. It suffices to find arbitrarily large genuine cuts satisfying (2) or (3) in the appropriate forward root. The finite exclusions, the strengthened counts and failure of the controls do not establish that recurrence. **Open.** A quantitative route would upper-bound the attainable compensating column mass or violate one inequality (8) along a genuine sparse subsequence. Dense avoidance is also unresolved. [Lean doubling theorem and specializations](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L213)

**Finite certificate.** At base receipt 4b81542ecccd4a93427e3f1e45fbecca6b431c0b, the standalone verifier uses exact integers and fractions. It checks 1,092 ternary words of lengths 1–6, 384 genuine cuts for each of four roots and both orientations, the finite cylinder enclosures, 8,320 interval bounds, and 41,472 congruences (7) on arbitrary three-trit prefixes followed by six outer digits. The synthetic prefixes test the polynomial head modulo eight. The genuine root checks use integer square roots and independently compare the unreduced convolution with the recurrence for the carry. The verifier also exercises eight rejected AST mutations and the dyadic and rounded controls. The rounded control has 509 occupied positions and 11,725 distinct sums through 65,536. All infinite conclusions above have separate proofs. [Verifier](../../scripts/phase57_w1_a2_ternary_astra.py)

The small-residue test fires exactly once for $\sqrt5$ over $12\le m\le32768$, at $m=32415$. The next six digits are $110002$. For this exhaustive scan put $E_m=5h^2-P_m^2$ and take the largest $a\in\{0,1,2\}$ with $6aP_m+a^2\le9E_m$. Then $E_{m+1}=9E_m-6aP_m-a^2$ and $r_m=((-E_m)\bmod h)/h$. The hit and its six digits were checked again using direct integer square roots. Over $4\le m\le384$, (2) fires at 136 cuts, with 29, 65 and 42 hits respectively when the next digit is 0, 1 and 2. These counts establish finite instances.

~~~sh
python -I -B scripts/phase57_w1_a2_ternary_astra.py
python -I -B -O scripts/phase57_w1_a2_ternary_astra.py
~~~

Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 ran both modes. All four exits were 0 with empty stderr and identical 660-byte LF stdout. Hail used the same source bytes in an anonymous memory-backed file.

* Script SHA-256 is 0fa0d2e97b1db6203de2653b2b1249f605480f322b5aba38fd0a27e63f76ad5f.
* Stdout SHA-256 is b9bd5e424536c1b25ad3c07bc8b961b7c46d6144f7d1f7edbc73ee2854905e48.

The new proofs received author self-review. Cross-model review is not independent human peer review. No benchmark status change follows.
