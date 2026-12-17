# Phase 62 Wave I · Ternary factors and the carry before a window

**Open.** I did not prove infinite occurrence of trit 1 in any of $\varphi,\sqrt5,\sqrt2,\sqrt8$. This is a limitation of two projections of the arithmetic tests. Neither construction supplies a middle-free expansion of a named root.

**Paper proof.** Two different quantifiers matter.

* For each of the four rows, every finite outer word can occur inside a window with the entire earlier square retained, positive bounded integer carries on the window, and simultaneous two-cut errors as small as prescribed. The incoming bounded carry agrees with the initialized carry modulo an arbitrarily large prescribed integer. The initialization itself is lost. Even the bridge from a genuine cut to the test window can consist entirely of outer trits.
* For the $\varphi$ positive-exit test there is **one infinite word** passing the Phase 61 rotation inequality at **every eligible pair** of sufficiently late positive sources. Every offset $2m-n=d\ge0$ is tested infinitely often. Its factor complexity is $\Theta(\ell\rho^\ell)$, with $15/8<\rho<19/10$. One can also require bounded carries on fixed-radius windows around all those sources, with arbitrarily accurate modular tests at the sources. The windows have separate incoming lifts.

The first result shows why a finite word sieve can lose every exclusion. The second addresses the stronger objection that the rotation test could still exclude all high-complexity infinite paths. The exact discriminant is retained for the formal integer data throughout. I identify where it ceases to be exact for the bounded lifts.

[Exact checker](../../scripts/phase62_w1_a2_ternary_complexity_astra.py) · [Phase 58 carry](../phase58/w2-ex-ternary-ac-sol.md) · [Phase 61 two-cut test](../phase61/w2-ex-phiquad-bdh-astra.md) · [Phase 61 odd-wide cycle](../phase61/w1-b-phi-ternary-astra.md)

## 1. Counting factors at every starting position

Write $x^2+b x=c$, $\Delta=b^2+4c$, $\lambda=\sqrt\Delta=2x+b$. The row data are

| $x$ | $b$ | $c$ | $\Delta$ | primes dividing $6\Delta$ |
|---|---:|---:|---:|---|
| $\varphi$ | −1 | 1 | 5 | 2, 3, 5 |
| $\sqrt5$ | 0 | 5 | 20 | 2, 3, 5 |
| $\sqrt2$ | 0 | 2 | 8 | 2, 3 |
| $\sqrt8$ | 0 | 8 | 32 | 2, 3 |

**Paper proof.** At any cut $i$ of a trial real $y$ with the same integer part, put $Q_i=3^i$, $P_i=\lfloor Q_i y\rfloor$, $u_i=Q_i y-P_i$, $B_i=2P_i+bQ_i$ and $D_i=cQ_i^2-bQ_iP_i-P_i^2$. Fractional trits $a_i=P_i-3P_{i-1}$ start at 1. Then
$$
 B_i^2+4D_i=\Delta Q_i^2,\qquad
 D_{i+1}=9D_i-3B_i a_{i+1}-a_{i+1}^2.
$$
For $y=x$, every shift $M$, including an arbitrary alleged last occurrence of 1, gives the monic polynomial $t^2+B_M t=D_M$ for $t=u_M$. The prime set stays exactly as in the table. The genuine bracket is $0<D_i<B_i+1$, by evaluating at the two adjacent integers. It selects the unique true floor. The discriminant equality alone holds on **every** trial prefix. The order discriminant grows, and a fixed prime set alone gives no count of the surviving factors. See the [Phase 50 audit](../phase50/w1-b-quadratics-astra.md) and [Gilson v3, §§1 and 5](https://arxiv.org/pdf/2601.11799v3). No withdrawn exit estimate is used here.

Let $R_i=\sum_{j+k=i}a_j a_k$ over ordered positive indices, $T_0=D_0$, and
$$
 T_i=3T_{i-1}-B_0a_i-R_i,\qquad
 S_i=\sum_{\substack{1\le j,k\le i\\j+k>i}} a_j a_k\,3^{i-j-k}.
$$
Squaring the truncated fractional prefix and separating the columns through $i$ gives
$$
 T_i-S_i=D_i/Q_i,\qquad 0\le S_i\le2i.                     \tag{1}
$$
The bound follows by summing $4i\,3^{-k}$ over $k\ge1$. In a window after cut $M$ one must keep the old terms of $R_i$ or reinitialize **both** coefficients at $M$. For instance the carry at $j$ in the shifted expansion subtracts $B_M a_{M+j}$ and the convolution of the shifted digits, starting at $D_M$. A copy of $T_M$ with the earlier digits deleted gives a different computation. Under avoidance $4\mid R_i$ for $i>2M$, even when an earlier trit was 1, by pairing the two orders and checking the diagonal. All these transports also hold on formal paths.

For $m<n\le2m$ put $L=3^{n-m}$, $A=3^{2m-n}$ and $w=P_n-LP_m$. The two-cut formulas and an exact error variable are
$$
\begin{aligned}
 Lu_m&=w+u_n,&D_n&=L^2D_m-LB_m w-w^2,\\
 \eta_m&=\frac{D_m+u_m^2}{Q_m}-\lambda u_m
       =Q_m(c-by-y^2)+2(y-x)u_m,\\
 L\eta_m&=\frac{D_m+u_m^2}{A}-\lambda(w+u_n),&
 \eta_{m+1}&=3\eta_m-2(y-x)a_{m+1}.                       \tag{2}
\end{aligned}
$$
These follow by substitution. In particular $D_m\equiv-P_m^2\bmod A$. When $y=x$ every error is zero. These identities connect the same old-square mass in (1) to **all** pairs, without an assumption that a first future middle trit exists.

**Conditional.** Suppose the genuine expansion is outer after $M$. Define $p_M(\ell)$ using all starts after cuts $i\ge M$. At each cut use the least nonnegative real representative modulo 8 and set
$$
 Z_i=((T_i\bmod 8)-S_i)\bmod 8,\qquad
 H_\ell=\#\{\lfloor3^\ell Z_i\rfloor:i\ge\max(M,\ell)\}.
$$
The phase $T_i\bmod 8$ is obtainable from the recurrence alone. Since $0<D_i/Q_i=\lambda u_i-u_i^2/Q_i<6$, equation (1) gives $Z_i=D_i/Q_i$. Thus
$$
                   p_M(\ell)-\ell\ \le\ H_\ell\ \le\ 8p_M(\ell).             \tag{3}
$$
Indeed, distinct outer $\ell$-cylinders have distance at least $3^{-\ell}$. The correction terms differ by less than $3^{-\ell}$, so $\lambda>2$ separates distinct cylinders into distinct bins. A single cylinder gives a range of length at most $(\lambda+1)3^{-\ell}<7\cdot3^{-\ell}$ and meets at most eight bins. The discarded starts cost at most $\ell$. This uses all later positions, with no bound on their distance from $M$.

**External input.** [Adamczewski–Bugeaud, Theorem 1, p. 549](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf) gives $\liminf p_M(\ell)/\ell=+\infty$ since $3^M x-P_M$ is algebraic irrational. Thus an $O(\ell)$ bound on $H_\ell$ along any unbounded sequence would suffice. A single successful continuation from a fixed initial floor gives no such estimate.

**Paper proof (prior result).** The [GF-535 pair inequality](../phase61/w1-w-wildcard-neon.md) bounds the sum $2C_1(N;x)+C_1(N-1;2x)$ below by the change count. It leaves each individual omission possible. In fact on outer trits the doubled coordinate has a 1 at every change, by the adjacent-trit midpoint identity. This applies to both pairs because $2\varphi=1+\sqrt5$ and $2\sqrt2=\sqrt8$.

## 2. A finite window with the whole earlier square

**Paper proof.** Fix one row, a word $W$ of $l$ outer trits, any integer modulus $R\ge1$ and an error tolerance $\epsilon>0$. Take a sufficiently long genuine anchor of $H$ fractional trits, or a nearby prefix below $x$ after any specified shorter genuine prefix. At arbitrarily late cuts $N$ one can continue the anchor using only outer trits to $N$ and then through $W$. The following properties hold simultaneously.

1. The formal $B_i,D_i,T_i,S_i$ use that entire prefix. There is a positive multiple $K$ of $R$ such that, for $N\le i\le N+l$, the integers
   $$
    T_i^*=T_i-3^{i-N}K,\qquad D_i^*=D_i-Q_i3^{i-N}K
   $$
   satisfy (1) with the same $S_i$, the unmodified carry recurrence on every internal edge, $0<D_i^*<B_i+1$ and $0<T_i^*\le2i+6$. The two-cut polynomial transport holds exactly on the starred data as well.
2. For a specified outer continuation of $W$ used below, every pair $N\le m\le n\le N+l$ satisfies
   $$
     |3^{n-m}\eta_m-3^{n-N}K|<\epsilon.                       \tag{4}
   $$
   Thus the full test in (2) projected modulo $R$ holds to any specified precision, with a common correction on overlapping pairs. The $\varphi$ rotation inequality below holds at every positive pair in the window for sufficiently small $\epsilon$.
3. The formal discriminant still equals $\Delta Q_i^2$ exactly. The bounded lift has discriminant $\Delta Q_i^2-4Q_i3^{i-N}K$. These agree modulo $4RQ_i3^{i-N}$. The lift need not have the required prime support. Requiring **exact** discriminant with the same $B_i$ would force $K=0$.

Here is a constructive proof. Let $a$ be the anchor integer, with $a/3^H<x$ close to $x$. Write $\theta=([W]_3+1/4)/3^l$, using $1/4=0.\overline{02}_3$. Fix any finite outer suffix $s_0$ for the bridge. Write $R=3^e r$ with $3\nmid r$, and choose $k\ge1$ with $r\mid3^k-1$. Put $U=3^e(3^k-1)$, a multiple of $R$ with only outer trits. For a sufficiently large multiple $t$ of $k$ put $h=8t$, $N=2h$, $Q=3^N$, $d_1=2t$, $d_2=5t$ and
$$
 s=U(3^{d_1}+3^{d_2})+s_0,\quad V_0=a3^{h-H},\quad
 V=V_0+\sum_{j=1}^2 3^{h-d_j-2t}\big(v_j3^t+3^t-1-v_j\big),\quad P=3^h V+s.
$$
Each $v_j$ is any padded $t$-trit outer word. Its complement is outer too. The displayed digit ranges are disjoint once $t>H,e+k$ and the length of $s_0$. The difference $V-V_0$ is divisible by $R$, using the factor $3^t-1$ and at least $t$ trailing zeros.

Write $\Omega(V)=(cQ^2-bQ(P+\theta)-(P+\theta)^2)/Q$. Modulo $R$ the integer differences from $-b3^hV-V^2$ vanish. In the remaining cross term $-2(s+\theta)(V-V_0)/3^h$, write $\beta_j=v_j/3^t+(3^t-1-v_j)/3^{2t}$. The two matching terms are $-2U(\beta_1+\beta_2)$. The cross term $-2U3^{3t}\beta_1$ is an integer multiple of $R$, and the other is bounded by $2U3^{-3t}$. Hence, writing $\|z\|_R$ for distance to $R\mathbb Z$,
$$
 \left\|\Omega(V)-\Omega(V_0)+\frac{2U(v_1+v_2)}{3^t}\right\|_R
 \le 4U3^{-t}+2U3^{-3t}+4(s_0+1)3^{-2t}.
$$
Every even integer $2j$ from $0$ to $2(3^t-1)$ is a possible sum $v_1+v_2$. Split each trit of $j$ into two bits and double them. Choose $j=\lfloor(\Omega(V_0)\bmod R)3^t/(4U)\rfloor$. Since $R\le U$, this is in range. For some $K\in R\mathbb Z$,
$$
             |\Omega(V)-K|\le20(U+s_0+1)3^{-t}.
$$
In particular even $e=t-C$ works with $r$ fixed and a sufficiently large fixed $C$ for a given tolerance. As $t$ grows, $Y=(P+\theta)/Q\to a/3^H<x$, so $K>0$ eventually and the formal floor bracket fails.

Replace $c$ temporarily by $c-K/Q$. The larger root $x^*$ of this perturbed polynomial satisfies $Q|x^*-Y|\le 2|\Omega(V)-K|$ for large $t$, by the derivative bound near the anchor. This can be made smaller than $3^{-l}/4$. Its floors therefore agree through the window and the starred bracket and transports follow by expansion. Its derivative at the root is smaller than $\lambda$, giving the stated carry bound. For the trial phases of $Y$,
$$
 3^{n-m}\eta_m-3^{n-N}K
 =3^{n-N}(\Omega(V)-K)+2(Y-x)3^{n-m}u_m .
$$
Choose the anchor sufficiently close first and then $t$ large. This proves (4). The bounded-window bracket alone works even for a fixed shorter genuine anchor near $x$ as $l$ varies. For (4) the required closeness depends on $l$.

**Controls 1 and 3.** There is no deletion of old columns in this argument. The bridge may start after an arbitrarily long genuine prefix, with an optional unrestricted part ending in 1. It also works with no unrestricted part after the chosen genuine anchor. If tests only ask whether each finite window has such a witness, their language is the full outer language. Concatenating the lists of all outer words of increasing length gives one word with $p(\ell)=2^\ell$ in that language. Witnesses for different windows may disagree on their prehistories. The next construction keeps a common prehistory and tests unbounded separations.

## 3. Positive exits and a single path with exponential complexity

**Paper proof.** Now $x=\varphi$ and $\lambda=\sqrt5$. As in [Phase 61, §2](../phase61/w2-ex-phiquad-bdh-astra.md), call cut $i\ge4$ positive in the phase model if
$$
                   1/6<\lambda u_i-u_i^2/Q_i<5/24 .
$$
For genuine floors these are the positive branch-1 exits from the odd-wide `0022` cycle. The distinction between the phase test and the normalized formal norm $D_i/Q_i$ matters off the root. On an outer tail a cut is positive precisely when the following trits start with one of
$$
                        00202,\qquad 002002,\qquad 0020002 .                 \tag{5}
$$
Indeed the first four trits must be `0020`. The alternatives are bounded above by $1/27$ or below by $8/81$ for $u_i$. Within `0020`, if the next 2 is later than position 7 then $u_i\le163/2187$, with $5(163/2187)^2<(1/6)^2$. Otherwise $164/2187\le u_i\le7/81$. Substitution at these endpoints with $Q_i\ge81$ leaves more than $1/3000$ clearance at both ends of the positive interval.

For two such cuts $m<n\le2m$, the Phase 61 test is
$$
 \frac{19}{24}<\left\{\lambda w+\frac{P_m^2\bmod A}{A}\right\}
                  <\frac56+\frac{1}{100A}.                                  \tag{6}
$$
In fact $\|L\eta_m\|_1<1/4000$ suffices on outer paths. By (2) the argument modulo 1 is $-\lambda u_n+u_m^2/A-L\eta_m$. Here $u_m<1/10$, and $u_n^2/Q_n\le u_m^2/A$ since $w\ge0$. Use the clearance just proved. At $n=2m$ the true additional equality is $D_m=\lfloor\lambda w\rfloor+1$. A small error modulo an integer $R$ gives only the corresponding congruence for $D_m$.

**Control 2.** The Phase 61 blocks `02002` and `00202` have values 56 and 20. In a concatenation each supplies exactly one source of (5), with gaps 3, 5 or 7. Listing all binary block words in successively longer groups gives one infinite word with at least $2^{\lfloor\ell/5\rfloor}$ factors at every length $\ell$, by extending the aligned factors. The formal carry and discriminant identities hold on this word. These free choices do not automatically satisfy (6). With $m=40,n=80$ and `00202` prescribed at both sources, just 7 of the 128 choices for the other seven blocks pass. The construction below changes the spacing of tested sources to address this extra condition.

### The infinite construction

**Paper proof.** Fix any radius $h_0\ge0$ and any modulus $R\ge1$, enlarging it to a multiple of 8 if needed. After an arbitrarily long genuine prefix there is an irrational trial real $y<\varphi$ with an outer tail and the following properties.

* Its late positive cuts occur exactly in pairs $m_j,n_j=2m_j-d_j$ with $n_j\ge3m_j/2$ and $m_{j+1}>2n_j$. Every nonnegative integer occurs infinitely often among the $d_j$.
* At stage $j$ let $R_j=R\,3^{h_0}j!$ and prescribe any $\epsilon_j>0$ tending to zero, reduced further as needed below. With $m=m_j,n=n_j$,
  $$
   \|\eta_m\|_{R_j},\quad \|\eta_n\|_{R_j},\quad
             \|3^{n-m}\eta_m\|_{R_j}<\epsilon_j .                             \tag{7}
  $$
  Thus (6) holds at every eligible late pair, and the rounding at exact doubling holds modulo $R_j$. All late positive cuts admit bounded integer carry windows of radius $h_0$ with the actual earlier columns and the actual initialized residues modulo $R$.
* Counting factors at all starts gives $p_y(\ell)=\Theta(\ell\rho^\ell)$, with $\rho$ specified below. Exact initialization of the bounded lifts is excluded since $D_i/Q_i^2\to1+y-y^2>0$.

Here are the details of the simultaneous approximation used to choose the digits. For any vector $v$ of dimension one or two with every nonzero integral scalar product irrational, the sums
$$
                \sum_{k=0}^{K-1} e_k\,243^k v,\qquad e_k\in\{0,1\},
$$
form a net modulo 1 of arbitrarily small mesh for $K$ large, uniformly under translation. To see this, average over the independent bits. Each nonconstant Fourier coefficient has absolute value $\prod_{k<K}|\cos(\pi\,243^k z)|$ for irrational $z$. A positive limiting product would imply $\|243^k z\|_1\to0$. Eventually the signed remainders then multiply exactly by 243, impossible for irrational $z$. For a box of any fixed small radius use the product over coordinates of $((1+\cos(2\pi t))/2)^J$, translated to its centre. Its mean is at least $(2J+1)^{-\dim v}$ by the central binomial coefficient. Its supremum outside the box is exponentially small in $J$. Fix a sufficiently large $J$ and use the finitely many Fourier coefficients, uniformly in the centre. The average eventually exceeds that outside supremum, proving the net claim.

Call a finite word safe if it contains none of (5). Between any two safe words one can insert `000022`. The four zeros protect any unfinished occurrence, and a new `002` in this separator is followed by 2. Let $Z$ be `22` followed by $h_0+2$ copies of `02` and then `22`. For stage $j$ prescribe safe words $U,V$ and place
$$
                   U\ 000022\ 00202\ Z\ V\ 000022
$$
with cut $m$ immediately before the displayed `00202`. Place `00202` followed by $Z$ at $n$ as well. All other stretches can be filled with 2s or the two safe blocks `02022` and `02222` (values 62 and 80). These blocks end in `22`, and no unintended marker is created at a join. Enumerate all triples $(d,U,V)$ in the stages. This is a countable prescription, and offsets repeat without bound. Choose the initial prefix below $\varphi$ sufficiently close to it for the fixed radius, and begin the controlled part after a separator. A finite preliminary bridge can preserve any given finite genuine anchor.

At each stage first extend the prefix by safe blocks towards some $y_0$ with $1,\lambda,y_0$ rationally independent. There are uncountably many safe continuations and only countably many excluded values. The continuation at this step serves to fix a sufficiently long finite prefix. Keep every subsequent choice close to $y_0$ by retaining that prefix.

At cut $m$ leave $K$ blocks free just before the prescribed suffix $U\,000022$. Relative to using only blocks of value 62 this changes $P_m$ by
$$
            s=18\cdot3^{|U|+6}\sum_{k<K} e_k\,243^k .
$$
At $n$ use another $K'$ free blocks immediately before its marker, now with no suffix multiplier. If the baseline prefix is $P$ at cut $i$, the exact change in $D_i/Q_i$ is
$$
                    -(2P/Q_i-1)s-s^2/Q_i .                                  \tag{8}
$$
At $m$ we want to tune $\eta_m$. At $n$ we want to tune the two coordinates $\eta_n$ and $3^{n-m}\eta_m$ together. The second coordinate at $n$ is evaluated using the right side of (2). The respective linear directions from (8) and (2) are
$$
                 -(2y_0-1),\qquad (-(2y_0-1),-\lambda).
$$
Multiply by the relevant block differences and divide by $R_j$. Rational independence gives exactly the net hypotheses. The second direction includes the change $-\lambda s$ of the long-word term. Omitting it would leave the separated-return test unchecked.

For clarity, choose both net lengths first with mesh below $\epsilon_j/(10R_j)$. Their largest displacements $S$ are now finite. Freeze a prefix close enough to $y_0$ that replacing $2P/Q_i-1$ by $2y_0-1$ costs less than $\epsilon_j/10$ for every displacement, taking the cuts sufficiently late. Choose $m$ arbitrarily large, $n=2m-d$, so that all prescribed pieces fit with long pads of 2s, $S^2/Q_m<\epsilon_j/10$, and $S/3^{n-m}<\epsilon_j/100$. For the provisional phases, continue the fixed padding after the pieces with alternating outer trits. Choose the first net to tune $\eta_m$, then the second to tune the two coordinates at $n$. The perturbation of $u_m$ by the second net is at most $S/3^{n-m}$. In the amplified formula it affects the quadratic term by at most $2S/(A3^{n-m})$ beyond the already included linear change $-\lambda s$. Leave enough fixed padding after the second marker to keep any future change in $u_n$ below $\epsilon_j/100$. Its effect in each coordinate is bounded by $(\lambda+2)$ times this change or less. These choices prove (7) with room to spare, preserving all earlier stages. Taking $\epsilon_j<1/4000$ proves (6). The spacing rules leave no other eligible pairs among the late sources.

At either marker $i$ choose $K_i\in R_j\mathbb Z$ within $\epsilon_j$ of $\eta_i$. Then
$$
 Q_i(1-K_i/Q_i+y-y^2)=\eta_i-K_i-2(y-\varphi)u_i .
$$
The real root of the modified equation near $y$ differs from $y$ by at most $2(\epsilon_j+2|y-\varphi|)/Q_i$ by monotonicity near $\varphi$. At cut $i+h_0$ the prescribed marker and $Z$ ensure that both outer trits occur within the next six positions, so the phase is at distance at least $3^{-6}$ from either endpoint. Choose the initial closeness and all tolerances so $2\cdot3^{h_0}(\epsilon_j+2|y-\varphi|)<3^{-6}$. The modified root has the same floors through $i+h_0$. For each $k$ within the radius subtract $K_i3^{k-i}$ from $T_k$ and $Q_k K_i3^{k-i}$ from $D_k$. These are integral corrections by the factor $3^{h_0}$, and the carry correction is a multiple of $R$. This gives the claimed bounded windows by (1). Here $K_i>0$ at sufficiently late markers since $1+y-y^2>0$. The integer chosen for the third coordinate in (7) need not be $3^{n-m}K_m$. Exact transport of a common bounded lift across the intervening gap has not been imposed.

### Counting at all positions

**Paper proof.** The safe-word graph stores the longest suffix which is a proper prefix of (5). A dash rejects the edge.

| State | 0 | 2 |
|---|---|---|
| empty | 0 | empty |
| 0 | 00 | empty |
| 00 | 00 | 002 |
| 002 | 0020 | empty |
| 0020 | 00200 | — |
| 00200 | 002000 | — |
| 002000 | 00 | — |

Let $s_l$ count safe words of length $l$. For the root $\rho$ in $(15/8,19/10)$ of
$$
             (\rho^4(\rho-1)-1)(\rho^2-\rho-1)=\rho^3,
$$
put $a=\rho^2-\rho-1$. The two sides cross by the endpoint signs, and dividing by $\rho^3$ makes the left side strictly increasing there. A positive right eigenvector in table order is
$$
             (1,\rho-1,a,(\rho-1)a,a/\rho^3,a/\rho^2,a/\rho).
$$
Comparing the vector of ones with positive multiples of this vector gives $s_l=\Theta(\rho^l)$.

For the lower bound use the prescribed words $U\,000022\,00202\,Z\,V$ with $|U|+|V|=\ell-11-|Z|$. Each contains a unique marker, so different splits and choices give distinct factors in the **same** sequence. Summing $s_i s_{\ell-11-|Z|-i}$ over the splits gives $\gg\ell\rho^\ell$. For the upper bound, grouping the $O(1)$ starts before the controlled outer tail together with any factor containing two complete markers shows that all such factors start within the first $2\ell+O(1)$ cuts, since successive late sources are separated by at least half the first index. The remaining factors lie inside the controlled outer tail and are either outer safe words or contain one complete marker. Removing the first trit of that occurrence leaves two safe pieces, giving at most $s_\ell+\sum_{i=0}^{\ell-1}s_i s_{\ell-1-i}$ possibilities. This proves the claimed order and irrationality. In particular this model satisfies the superlinear complexity requirement even along every subsequence.

## 4. Wave II handoff

**Open.** The first missing implication is a bound on the number of occupied old-square bins $H_\ell$ in (3) for **one initialized genuine orbit**, uniformly over all $i\ge\max(M,\ell)$, under eventual avoidance. It suffices to show $H_{\ell_j}\le C\ell_j$ on any unbounded sequence. In a paired-return approach one must keep the integer transported across the gap, including the equality of the long-gap correction with $3^{n-m}$ times the incoming correction. Even that equality at selected returns would still require an argument covering the remaining starts. The Phase 61 probability-zero argument for independent choices does not give a deterministic complexity bound.

**Paper proof.** There is a short diagnostic for which projection is being used. If a trial word in the same integer cell passes $\|\eta_i\|_8,\|\eta_{i+1}\|_8\to0$ along infinitely many edges with $a_{i+1}=2$, then (2) implies $4(y-x)\in8\mathbb Z$, hence $y=x$. In particular the sparse construction cannot meet that strengthened condition. Also $T_i/Q_i\to c-by-y^2$ by (1), since $S_i=O(i)$. Bounded growth $T_i=O(i)$ of the **initialized** carry even on a cofinal subsequence already identifies the root. These tests separate the projections from the arithmetic problem. The required linear upper bound in (3) remains open.

## 5. Finite certificate and receipt

**Finite certificate.** Base revision `6663f54f8de77da456fd3286c0196fef18a9fc7b`. The [standalone checker](../../scripts/phase62_w1_a2_ternary_complexity_astra.py) uses integer and rational arithmetic, integer square roots and explicit failures that remain active under optimization.

* Across the four rows it checks 484 genuine cuts, 5,232 edges after reinitializing both shifted coefficients, 14,400 two-cut identities by comparing both radical coefficients, and 875 outer factor/bin observations. All 128 depth-seven cells certify the marker classification. The graph matches direct enumeration through length 14. Its counts at lengths 5, 10, 20 and 30 are 31, 743, 415,880 and 232,544,134. There are 9,359 distinct marked words in the split test with total free length 10 and separator `22` after the marker.
* It checks 256 aligned length-40 factors in a single concatenation and reproduces the Phase 61 tally of 7 passes. The 8 window fixtures start at $N=2048$, have length 74 and include every outer four-trit word. Each row uses a genuine depth-96 anchor and a second anchor ending in 1 that retains the first 24 genuine trits. The modulus is $40\cdot3^{16}=1,721,868,840$. Removing the earlier digits changes the ordered column in **592 of 592** window steps. The full earlier square, transported lift, formal discriminant and amplified phase errors are checked at every step. All 30 positive pairs in the two $\varphi$ windows pass (6).
* A separate 3,174-trit fixture has exactly four positive cuts after the eight-trit anchor, at 360, 720, 1580 and 3157. Both eligible pairs pass (6), with offsets 0 and 3. The residuals at the four sources and the two amplified residuals are within $1/128$ modulo 24 for the finite rational continuation. The radius-one windows have bounded lifts modulo 8. All four formal floor brackets fail. The finite checks illustrate the two constructions. The infinite conclusions use the proofs.

~~~sh
python -I -B scripts/phase62_w1_a2_ternary_complexity_astra.py
python -I -B -O scripts/phase62_w1_a2_ternary_complexity_astra.py
~~~

Windows AMD64 CPython 3.13.13 ran both commands with exit 0, empty stderr and byte-identical stdout. The script and note use LF line endings.

| Stream or file | Bytes | SHA-256 |
|---|---:|---|
| Script | 14,141 | `28c6fa2527345adf18b4be0db3149ad937401002bcda40d56056e02fc08f8027` |
| Each stdout | 401 | `f7d037673e940d85d9f145a7a38d22dc5832916cbd6e4d6706870b3a517b66e8` |
| Each stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

No new Kernel-verified or Lean-supported paper proof claim is made. No benchmark status changes. Cross-model review is not independent human peer review.

Note SHA-256 through the LF ending the preceding paragraph, excluding the blank line and this receipt, is `49f8e2f2704fc069996f45fbb776d01c65a3787b841ba48e4d38e2a241b621eb`.
