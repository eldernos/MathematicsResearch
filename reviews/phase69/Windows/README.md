# Four-window excess for two ternary quadratics

**Paper proof.** Let $x$ be $\sqrt2$ or $\varphi=(1+\sqrt5)/2$. Write $f_j=\lfloor 3^j x\rfloor$ and $d_j=f_j-3f_{j-1}$ for $j\ge1$. Fix a target $d$ among $0,1,2$. In the first $N$ fractional digits let $C_d$ count that target and $A_h$ count equal pairs at distance $h$. For a word $w$ write $E(w)$ for the number of unordered equal pairs in it. Set

$$
e_i=E(d_i d_{i+1} d_{i+2} d_{i+3})-2,\qquad
H(N)=\sum_{i=1}^{N-3}e_i,\qquad C_*(N)=\min_d C_d(N).
$$

The four possible excesses are $-1,0,1,4$ for multiplicities $211,22,31,4$. The following estimates apply to **both** numbers.

$$
\liminf_{N\to\infty}\frac{H(N)+12 C_*(N)}{N^{1/3}}\ \ge\ 4^{1/3},
\qquad
\liminf_{N\to\infty}\frac{H(N)+8 C_*(N)}{N^{1/3}}\ \ge\ 4^{1/3}/2. \tag{1}
$$

If a trit eventually disappears, $\liminf H(N)/N^{1/3}\ge4^{1/3}$. If in addition $A_2(N)/N\to\rho>0$, then

$$
\liminf_{N\to\infty}\frac{H(N)}{\sqrt N}\ge\sqrt{2\rho},
\qquad
\limsup_{N\to\infty}\frac{H(N)}{\sqrt N}\ge\sqrt{8\rho/\pi}. \tag{2}
$$

In particular the second constant for $\rho=1/3$ is larger than $\sqrt{2/3}$, the constant in the two-letter example below. Section 4 gives a simultaneous quantitative version without assuming omission.

There is also an unconditional square-root alternative for the first three lags. Let $Z(N)=\max_{1\le h\le3}(A_h(N)-(N-h)/3)$. Then

$$
\limsup_{N\to\infty}\frac{6Z(N)+12 C_*(N)}{\sqrt N}\ge\sqrt{8/(3\pi)}. \tag{2a}
$$

**Conditional.** On any unbounded sequence of cuts where $H(N)\le(4^{1/3}-\epsilon)N^{1/3}$ for fixed $\epsilon>0$, all three counts are at least $(\epsilon/12-o(1))N^{1/3}$. This allows growing positive excess. It gives no positive lower density. **Open.** We have no such one-sided estimate on the actual digits and no new prescribed recurrent trit. The statements above concern a signed statistic with a digit-count correction.

The statistic $H$ is the four-window excess. The estimates (2), (2a) and (9) use its sign. The starting point is the Phase 68 four-window residual and its ramified-prime carry argument (B/Lags and C/Inert). The old exponents were $1/6$ for $\sqrt2$ and $1/10$ for $\varphi$. The improvement uses the low two bits of the actual integer prefixes on the two possible kinds of balanced windows. For $\varphi$ it is important to keep the linear term of its polynomial. The proof needs no external arithmetic theorem. No priority or independent human review is claimed.

## 1. Integer prefixes selected by the next three trits

Take $N\ge4$. Call a four-window good if it avoids $d$ and splits $2+2$. Write $F$ for the number of other windows. If $t_i$ is the multiplicity of $d$ in window $i$, then

$$
1_{\text{bad at }i}\le e_i+2t_i,\qquad F\le H+8C_d,\qquad H\ge-4C_d. \tag{3}
$$

Indeed a window with $t_i=0$ has excess zero or at least one. A contaminated window has excess at least $-1$, and each target contaminates at most four windows.

Put $\Delta=2$ if $d=1$ and $\Delta=1$ otherwise. It is the gap between the allowed symbols $\ell$ and $\ell+\Delta$. Define

$$
R_j=\sum_{k=0}^3 f_{j+k}+3-d,\qquad B_j=\lfloor R_j/\Delta\rfloor,\qquad M=40/\Delta .
$$

For $i\ge1$ we have $r_i=R_i-3R_{i-1}=\sum_{k=0}^3 d_{i+k}-2(3-d)$. Telescoping gives $\sum_{i\ge1}r_i3^{-i}=40x-R_0$. With $Y_0=B_0$ and $Y_i=B_i-3B_{i-1}$, the integer series $Y(z)=\sum_{i\ge0}Y_i z^i$ satisfies $Y(1/3)=Mx$ because $B_j=3^j Mx+O(1)$. The rounding is made at **every prefix**, including prefixes near a target.

If the next three digits after $j$ are $a,b,c$, then
$R_j=40 f_j+13a+4b+c+3-d$. On a good window starting at $j+1$, write its two symbols as bits $0,1$ in increasing order. Since $3-d=2\ell+\Delta$, the last four terms are $20\ell+\Delta k$ with the following values.

| Bit pattern | 0011 | 0110 | 1100 | 1001 | 0101 | 1010 |
|---|---:|---:|---:|---:|---:|---:|
| $k$ | 2 | 6 | 18 | 14 | 5 | 15 |

Here $20\ell/\Delta$ and $M$ are multiples of four. Hence $R_j$ is divisible by $\Delta$, $B_j$ is nonzero modulo four, and $B_j$ is odd precisely on alternating windows. Also $r_{j+1}=0$, so $Y_{j+1}=0$ even if the next window is bad.

Put $n=N-3$ and $L=\sum_{j=0}^n|Y_j|$. We will use

$$
|Y_i|\le e_i+3t_i\quad(i\ge1),\qquad L\le79+H+12C_d. \tag{4}
$$

For $t_i=0$, the residual divided by $\Delta$ equals the number of upper symbols minus two, whose square is $e_i$. There is no rounding error, since at $d=1$ the next three digits used for $R_{i-1}$ are even and $r_i$ is even. For an outer target, reflect if necessary to take $d=0$. With a single zero the other three trits have $k=0,1,2,3$ twos. Then $|r_i|=3-k$ and $e_i=1,-1,-1,1$ respectively. With two zeros $|r_i|\le4$ and with at least three $|r_i|\le6$. For the middle target, $|r_i|\le4-t_i$ and rounding adds at most $3/2$ to $|r_i|/2$. With one target and $e_i=-1$ we have $|r_i|=1$. These cases prove (4), using $B_0\le79$. In particular $|Y_i|\le6$ for $i\ge1$. We also have $H+12C_d\le2(H+8C_d)$ by (3).

## 2. Carry cost with the triangular cutoff

Write $x^2=ax+b$, with $(a,b)=(0,2)$ or $(1,1)$. Reusing $a,b$ here for polynomial coefficients, put

$$
U=\frac{Y^2-aMY-bM^2}{1-3z},\qquad u=\#\{0\le i\le n: U_i\ne0\},\qquad
Q_n=\sum_{i+j\le n}|Y_iY_j|.
$$

All coefficients are integers. The numerator vanishes at $1/3$, so $U_n$ is the negative of the future numerator columns discounted by $3^{-k}$ at distance $k\ge1$. In column $n+k$, the first index of a product is either at most $n$ or has $k$ further choices. Thus

$$
|U_n|\le(79 L+40\cdot79)/2+3\cdot79^2/4 \le40L+6300.
$$

Summing $3|U_{j-1}|\le |U_j|+|[z^j]Y^2|+40|Y_j|$ from $1$ to $n$, including the last carry in the total, gives

$$
2u\le2\sum_{j=0}^n|U_j|\le Q_n+40L+3|U_n|
\le Q_n+160L+18900,\qquad Q_n\le L^2. \tag{5}
$$

The triangular cutoff, retained in the first inequality, will strengthen the signed test at the square-root scale.

## 3. Two binary lifts

Work in rationals with odd denominator, where reduction modulo powers of two is defined. Write $A=Y(z/3)$, $V=U(z/3)$ and $D=1-z$. We have $A^2-aMA-bM^2=DV$. Lift the coefficients of $A/D$ modulo two to bits to obtain a series $I$. Its coefficient $I_j$ is the parity of $3^{-j}B_j$. In characteristic two,

$$
V\equiv A(z^2)/(1-z)\equiv (1+z)I(z^2).
$$

Put $m=\lfloor(n+1)/2\rfloor$, $q=\lfloor m/2\rfloor$, $h=\sum_{j<m} I_j$. Each such one costs two nonzero entries of $V$, so $2h\le u$. Since good starts $j+1$ alternate exactly when $d_{j+1}=d_{j+3}$,

$$
\left|h-A_2(m+2)\right|\le F. \tag{6}
$$

For the next lift put
$$
A'=(A-DI)/2,\qquad K=2A-DI-aM,\qquad V'=(V-KI)/4.
$$

Exact expansion gives $A'^2-a(M/2)A'-b(M/2)^2=DV'$. The coefficients of $A'$ have odd denominators by construction, hence so do those of $V'$ because $D$ is a unit. Since $M/2$ is even for both choices of $\Delta$, a second reduction works. Let $J$ be the bit lift of $A'/D$ modulo two. Then $V'\equiv(1+z)J(z^2)$, and $I_j=J_j=0$ exactly when $4\mid B_j$, by $A'/D=(A/D-I)/2$. The good-window table gives

$$
q\le F+h+\sum_{j<q} J_j. \tag{7}
$$

For the cost of the second lift, $K_i=0$ whenever $Y_i=0$. Indeed a zero increment makes the lifted partial bit unchanged, and $Y_0=B_0>0$. Also $K_i\equiv A_i\bmod 2$. At a position $k<m$ with $V_k=0$ and $V'_k$ odd, $(KI)_k$ is nonzero and even. It must cost at least two in the sum $\sum_{i=0}^k |Y_i| I_{k-i}$. Cost zero is impossible and cost one would leave a single odd product. Charging the positions $V_k\ne0$ separately gives

$$
2\sum_{j<q}J_j\le u+Lh/2.
$$

Since $N\le4q+5$, equations (5)–(7) imply the finite bounds
$$
N\le4F+4u+Lu/2+5,\qquad
4(A_2(m+2)-F)\le Q_n+160L+18900. \tag{8}
$$

Set $S=H+12C_d$. We have $0\le F\le S$ and $L\le79+S$, so the first bound gives $N\le S^3/4+O((1+S)^2)$ with absolute constants. This forces $S\to\infty$ and proves (1), uniformly in the target. The second bound uses only the first lift.

## 4. A one-sided test at the lag-two threshold

Assume $A_2(N)/N\to\rho>0$. For any fixed target put $S(N)=H(N)+12C_d(N)$. The second inequality in (8) and $m\sim N/2$ give $\liminf S(N)/\sqrt N\ge\sqrt{2\rho}$, uniformly over the three targets. Indeed on any subsequence with bounded ratio the terms linear in $F,L$ are $o(N)$.

Now suppose $\limsup S(N)/\sqrt N<c$ for some $c>0$. Then the cumulative mass $L(t)=\sum_{0\le i\le t}|Y_i|$ satisfies $L(t)\le c\sqrt t+B$ for a fixed $B$ and all $t\ge0$, by (4) with the three-place shift. Consequently

$$
Q_n=\sum_{i\le n}|Y_i|L(n-i)\le c\sum_{i\le n}|Y_i|\sqrt{n-i}+O(\sqrt n).
$$

Writing $\sqrt{n-i}=\int_i^n dt/(2\sqrt{n-t})$ and summing, the last weighted sum is at most
$$
\int_0^n\frac{c\sqrt t+B}{2\sqrt{n-t}}\,dt=\frac{\pi c}{4}n+B\sqrt n .
$$

The substitution $t=n\sin^2\theta$ gives the integral. Thus $2\rho\le\pi c^2/4$, proving the limsup claim for $S$. Under eventual omission the correction is bounded, which proves (2).

For $0<\rho<1$ the limsup bound also holds with $C_*$ in place of $C_d$. If the ratio has finite limsup, (3) implies $C_*=O(\sqrt N)$. The minimizing target must eventually be fixed. Arbitrarily late changes of minimizer would put two counts at $O(\sqrt N)$ on the same cuts, forcing $A_2(N)=N-O(\sqrt N)$ there. Thus for $\rho=1/3$ a sufficient one-sided hypothesis for simultaneous counts $\gg\sqrt N$ on unbounded common cuts is

$$
\limsup H(N)/\sqrt N<\sqrt{8/(3\pi)} .
$$

This last implication assumes the stated lag-two limit. To deduce (2a) without any frequency assumption, suppose its left side is finite or $-\infty$. Write $z_h=A_h-(N-h)/3$. Counting pairs in the sliding four-windows gives $H=3z_1+2z_2+z_3+O(1)$, since only a bounded number of boundary pairs lose weight. Thus $8C_*\le H+12C_*\le6Z+12C_*+O(1)=O(\sqrt N)$ by (3). Each $z_h$ is bounded above by $O(\sqrt N)$ and the weighted sum is bounded below by $-O(\sqrt N)$, so each is $O(\sqrt N)$ in absolute value. In particular $A_2(N)/N\to1/3$. The preceding limsup estimate for the minimizing target proves (2a). Consequently a strict upper bound below $\sqrt{8/(3\pi)}/6$ for $\limsup Z(N)/\sqrt N$ would force simultaneous counts of order at least $\sqrt N$ along unbounded cuts.

For any irrational, boundedness above of $H$ along unbounded cuts alone also suffices for recurrence. After a last target every later excess is a nonnegative integer. Boundedness forces eventual zero excess. Consecutive balanced windows then force $d_{i+4}=d_i$ eventually, contradicting irrationality.

## 5. Exact signed gap and sharp finite tests

Put $D_4=N-4-A_4$ for $N\ge5$. In addition to $R_j$, form $T_j=f_{j+4}-f_j$. Then
$$
T_j=2R_j+r_{j+1},\qquad
T_i-3T_{i-1}=d_{i+4}-d_i=r_{i+1}-r_i .
$$
These are integer approximants built from the actual prefixes of $x$ for $40x$ and $80x$, with $3^{-j}T_j\to80x$. They are fully coupled. Each disagreement requires a nonzero residual on at least one adjacent window, proving $D_4\le2(H+8C_d)$. For an exact gap formula set $g_i=T_i-3T_{i-1}$, $l=N-3$. Expanding the square of the difference gives

$$
D_4-2H=
-\frac{r_1^2+r_l^2+2\sum_{i<l}r_i r_{i+1}}{\Delta^2}
+\sum_{i<l}\left(1_{g_i\ne0}-\frac{g_i^2}{\Delta^2}\right)
+2\sum_{i\le l}\left(\frac{r_i^2}{\Delta^2}-e_i\right),
$$

where indices start at one. On a two-letter stretch the two correction sums vanish locally. Neighboring residuals differ by at most $\Delta$ and are multiples of it, so their product is nonnegative. Thus positivity of the gap cannot come from such a stretch.

There is a sharp universal inequality
$$
D_4-2H\le13 C_d. \tag{9}
$$
View each five-word as an edge between its four-letter prefix and suffix. Its score is $1_{g_i\ne0}-e_i-e_{i+1}$. Charge occurrences of the target at its five slots the weights $2,3,3,3,2$. On an uncontaminated edge the score is $-2r_i r_{i+1}/\Delta^2\le0$. One target at an endpoint leaves one window uncontaminated, so the score is at most two. Otherwise any contaminated edge has available weight at least three and score at most three. The full gap subtracts the two endpoint excesses once more. Each negative endpoint excess can be paid by one target in that end window using unused weights from the missing edge on that side. The two missing edges are distinct even when the end windows overlap. This proves (9) including boundaries.

For $W=\sum_{h=1}^4(5-h)A_h$ we have
$$
4N-10-10C_d\le W\le(10N-20)\max_{1\le h\le4}\frac{A_h}{N-h}. \tag{10}
$$
Count every length-five window, including those clipped by each endpoint. Each pair is counted $5-h$ times. Full windows contribute at least four less twice their target count. The clipped lengths $2,3,4$ contribute at least $0,1,2$ respectively less twice their target counts, since two letters give those minima and three letters can save at most two pairs. Length one contributes zero. Each target appears at most five times. This proves the lower bound. The upper bound sums the four denominators with weights. In particular four rates at most $39/100$ imply $C_*\ge N/100-11/50$.

For $d=1$, repetitions of $10202$ have per period $H=-4$, $D_4=5$ and total five-window pair count ten, up to bounded endpoint terms. They attain both leading coefficients 13 and 10. Alternating $02$ attains $W=4N-10$ exactly. Permutation covers other targets.

## 6. Countermodels and the remaining arithmetic question

**Three lags.** In stage $t=1,2,\ldots$ write $(0022)^{2t}(02)^{2t}$. The two periodic parts have lag profiles $(1/2,0,1/2)$ and $(0,1,0)$, with length ratio $2:1$. Junctions cost $O(t)$ in the first $t$ stages of total length $6t(t+1)$, as does a partial last stage. Thus all three rates tend to $1/3$. Each junction has a single excess-one four-window and all others are balanced, by inspecting the last and first three trits of the two parts. Therefore $H=2t-1$ at stage ends and $H/\sqrt N\to\sqrt{2/3}$. The word omits 1. It passes the first constant of (2) with equality, but fails the second. The triangular carry estimate genuinely excludes this example.

**Four lags.** At equality $2/5$ there is even a family with arbitrary choices and bounded cumulative lag errors. Put weight $1/20$ on each binary five-word with two or three twos over $\{0,2\}$. Incoming and outgoing weights agree at each four-word by cyclic rotation. Each lag has agreement probability $2/5$ by symmetry of positions. Starting with suffix $0022$, either appended string below returns to that suffix and traverses all twenty edges exactly once.

~~~text
20022020200202200022
00022200202022020022
~~~

Concatenate the tours in any order. All four counts are $(2/5)N+O(1)$ and 1 is absent. A non-eventually-periodic sequence of tour choices gives a non-eventually-periodic digit stream, since equal-length aligned blocks decode the choices. Prepending an arbitrary finite prefix changes only bounded errors. This construction also permits synchronized residues of the ordinary prefix at tour boundaries. For any fixed modulus $m$ coprime to three, each tour acts on the prefix integer by an affine permutation $v\mapsto3^{20}v+c$ modulo $m$. Repeat each tour a common multiple of the two permutation orders to restore every entering residue, enlarging the multiple to restore $3^j\bmod m$ as well. For a factor $3^k$, append a common fixed string of whole tours of length at least $k$ after each such block, also restoring the coprime component. The resulting ends share the same last $k$ digits. No assertion is made that every intermediate state is prescribed.

For any such continuation, the local $40/80$ identities, the formal carry recurrences, and both modular lifts still hold with the original polynomial and initialized integer part. Their derivation is purely formal through any finite precision. For target 1 the tours even pass the coarse support budget $2u\le Q_n+160L+18900$ eventually. Indeed all late digits are even, so $Y_i=r_i/2$. Every five-word inside the tours has two or three twos, whence each four-window is balanced or splits $3+1$. Thus $|Y_i|=e_i$ there. Since $H(N)=3A_1+2A_2+A_3-2N+O(1)=2N/5+O(1)$, the triangular cost $Q_n\ge L(\lfloor n/2\rfloor)^2$ grows quadratically, whereas $u\le n+1$. The same budget covers the sum of absolute least residues at every fixed modulus, even at moduli $o(n)$.

The real estimate on $\sum_{j=0}^n |U_j|$ used to prove (5) is a separate arithmetic input. For a continuation representing $y$ with $y^2-ay-b\ne0$, one has $3^{-j}U_j\to M^2(y^2-ay-b)$ by the convergent series, so the absolute-mass estimate fails. There are uncountably many tour choices, and at most two represented numbers can satisfy the quadratic. This delineates the limitation of lag and local congruence tests. It does not exclude an argument using global carry sizes and signs. Stationary zero share alone cannot certify eventual absence, since changing digits at infinitely many positions of density zero leaves all fixed lag rates unchanged.

**One next lemma.** For either genuine orbit, prove that $D_4(N)-2H(N)$ is unbounded above. By (9) this suffices for every target, even for arbitrarily sparse hits. Any proposed derivation should fail on the two explicit tours with arbitrary fixed prefix and synchronized residues. A proof using only the two coupled prefix recurrences or their formal modular reductions cannot pass this test. No independence assumption between the multipliers is justified.

## 7. A separate entropy threshold

For any base $b\ge2$ and fixed $m\ge1$, choose a sliding length-$m$ word uniformly among the $N-m+1$ starts in a digit prefix. Let $\mathcal H_m$ be its base-two Shannon entropy, $p$ the probability it contains a specified target, $K=(b-1)^m$ and $J=b^m-K$. By grouping words according to whether they contain that target,

$$
\mathcal H_m\le H_2(p)+(1-p)\log_2 K+p\log_2 J,
\qquad p\le\frac{mC_d}{N-m+1}.
$$

Here $H_2(p)$ denotes binary entropy with zero endpoint terms. The right side of the entropy bound increases from $\log_2 K$ to $m\log_2 b$ on $0\le p\le J/b^m$, by differentiation. For $0<\eta\le\log_2(b/(b-1))$, let $p_\eta$ be the unique point of this interval where the right side equals $\log_2 K+m\eta$. On each cut with $\mathcal H_m/m\ge\log_2(b-1)+\eta$, all targets therefore have $C_d\ge p_\eta(N-m+1)/m$. A strict limsup gap yields common unbounded cuts. In ternary, a best constant guess succeeding at most $1/2-\epsilon$ gives each count at least $2\epsilon N$ by bounding the other two. The equality case $\epsilon=0$ allows a fair distribution on two letters. In ternary, at any fixed word length the entropy threshold is attained in the limit by a binary sequence with uniform block frequencies, for example by concatenating increasingly many tours through all binary $m$-words with uniform edge counts. For completeness, these words are the edges joining their prefix and suffix of length $m-1$. Each vertex has two incoming and two outgoing edges and appending a desired suffix connects any two vertices. Following unused edges until returning to the start and splicing in further closed trails yields one tour using every edge. Repeating it gives the claimed limiting distribution. No such strict entropy gap has been established here for the quadratics.

## Reproduction and scope

[check.py](check.py) uses only the Python standard library. Run `python3 -B check.py` and `python3 -B -O check.py` and compare the outputs with [expected.txt](expected.txt). All checks are explicit exceptions and survive optimization. The program checks local charges, endpoint counts, the two tours, the mixture, exact quadratic prefixes and the two modular lifts. It includes deliberate negative controls. These are **finite checks** of examples and local inequalities. The asymptotic statements above are **paper proofs**. There is no Lean claim and no benchmark status change.
