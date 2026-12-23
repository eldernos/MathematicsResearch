# Natural order | Circular travel and a two-class test for every period

**Paper proof.** For every integer base $b\ge2$, the narrow tests on consecutive increments admit an exact backward solution. With the sharper bounds below only one interval survives in the multiplied phase. Even the signed equations admit an entire traversal from one freely chosen incoming phase. Restricting to phases on the true denominator grid gives a different test. Two consecutive complete classes suffice for a dichotomy **without evaluating any earlier numerator**. Either the sum is rational and the least denominators in §5 stay bounded, or infinitely many of them exceed the explicit growing threshold there. **Open.** We do not know which happens, even in decimal.

[GF-595, §§1 and 3](../../phase80/Primes/README.md) gives the denominator and initialized phase, and a control changing offsets separately at each slot. [GF-600, §3](../../phase81/Primes/README.md) tests offset marginals and mixed modes. Here even a single coupled starting phase can cancel the future. [GF-615](../../phase84/Primes/README.md) concerns random permutations and prescribed versus averaged seeds. We use increasing primes throughout. No result about a random order, the prime decimal or a truncated concatenation enters the proof.

## 1. Initialization and signed travel

Write $p_i$ for prime number $i$, $k_i$ for its base-$b$ length, $S_i=\sum_{\ell\le i}k_\ell$, $S_0=0$, $A_i=b^{k_i-1}/p_i$ and

$$
V_i=\sum_{\ell\le i}b^{-S_{\ell-1}}A_\ell,\qquad
U=\lim_i V_i,\qquad \Phi_i=\{b^{S_i}V_i\}.
$$

Braces mean fractional part. At the start of any run of $M\ge3$ consecutive primes of length $k$ put $s=S_{i-1}$, $x=\Phi_{i-1}$, $B=b^k>2b$, $a_j=A_{i+j}$ for $0\le j<M$. Require $p_i>b^{k-1}$ throughout the run arguments. This excludes the first two-digit prime when it equals a prime base. For instance in base 5 the tail starting at 5 exceeds $1+1/35$ since the first term is one and the next contributes $1/35$. All sufficiently large classes and the stated finite witnesses meet the restriction. Use zero-based local indices. Then

$$
x=\left\{\sum_{\ell<i}\frac{b^{s-S_{\ell-1}+k_\ell-1}\bmod p_\ell}{p_\ell}\right\}
=\frac{N}{D},\qquad D=\prod_{\ell<i,\ p_\ell\nmid b}p_\ell .
$$

Every exponent is positive. Modulo each off-base prime in $D$ only its own term survives after clearing denominators, so $\gcd(N,D)=1$. In particular at a class start the entire preceding class of length $k-1$ with entries $a'_j$ and size $m$ has sent its own incoming $x'$ to

$$
x=\left\{(B/b)^m x'+\sum_{j<m}(B/b)^{m-j} a'_j\right\}.
$$

Put $x_0=x$, $x_{j+1}=\{B(x_j+a_j)\}$, $\Delta_j=\{x_{j+1}-x_j\}$. For the true normalized tail after the run write $t_M=b^{s+kM}(U-V_{i+M-1})$ and set $t_j=a_j+t_{j+1}/B$. All these tails lie in $(1/b,1)$. Indeed each subsequent prime of length $l\ge k$ exceeds $b^{l-1}$ and its head is at most $1-1/(b^{l-1}+1)<1-b^{-l}$. Telescope the bounds, keeping the strict first deficit. The lower bound uses just the first head. The same interval holds for any substitute $1/b<t_M<1$.

Set $c=1-1/b$, $g_j=a_j-a_{j+1}$ and $d_j=t_j-t_{j+1}$. The actual shifted digits are governed by

$$
\{b^{s+kj}U\}=\{x_j+t_j\},\qquad
\Delta_j=\{d_j+B^j(B-1)(x+t_0)\},\qquad
d_j=g_j+d_{j+1}/B\quad(j<M-1).
$$

The first identity uses the true tail. The second follows by subtraction and holds also for substitute tails and free $x$. In particular the two tail terms in the second identity cancel **with opposite signs** when the terminal tail is varied. After a preperiod $L\le s$, a period $h\mid k$ forces $(B-1)(x+t_0)$ integral, including for terminating digits. Conversely, choosing $x=\{u/(B-1)-t_0\}$ for any integer $u$ forces *every* shifted phase in the run to equal $\{u/(B-1)\}$. One can take zero, or any prescribed period dividing $k$ by choosing the repeated word. This is a coupled control, with the genuine heads and even the genuine tail. It need not have the prescribed past.

For $n=M-2$ and $0\le j<n$,

$$
g_j-B^{-2}<d_j<g_j+c/B,\qquad 0<d_j<c .
$$

Indeed $d_{j+1}>-c/B$ by the recurrence, $d_{j+1}<c$ and $g_j>1/(bB)$ by the integer prime gap. Thus under periodicity $\Delta_j=d_j$. Every group $[u,v)$ inside $[0,n)$ has

$$
\sum_{j=u}^{v-1}\Delta_j=t_u-t_v
=a_u-a_v+(t_{u+1}-t_{v+1})/B\in(0,c).
$$

The group error has absolute value below $c/B$ independently of the group size. Moreover $\Delta_{j+1}-\Delta_j=g_{j+1}-g_j+(d_{j+2}-d_{j+1})/B$ when both increments are tested. The accumulated variation error is at most $2c(n-1)/B$ by the triangle inequality. The last pair $d_n=g_n+(t_{n+1}-t_M)/B$ can lose positivity. The last step $d_{M-1}=a_{M-1}-(1-1/B)t_M$ can be negative too. Use signed lifts there. Counting wraps as positive errors would destroy the telescoping identity. Every inequality here holds for the cancelling control, so none contradicts the recurrence alone.

## 2. How restrictive is one turn?

Let $x$ range uniformly over the circle for this calculation only. Then $\Delta_0=\{(B-1)x+B a_0\}$ is uniform and

$$
\Delta_{j+1}=\{B(\Delta_j-g_j)\}.
$$

The digits $u_j=\lfloor B\Delta_j\rfloor$, $0\le j<n$, are independent uniform integers in $[0,B)$. At each step every such digit interval maps bijectively modulo endpoints onto the whole circle with slope $B$, even with the translation. For $P=\Pr(\sum_{j<n}\Delta_j<1)$ we have

$$
B^{-n}\binom{B}{n}\le P\le
B^{-n}\binom{B+n-1}{n},\qquad
\log P=-\log(n!)+O(n^2/B)\quad(n\le B/2).
$$

Indeed $\sum u_j\le B-n$ suffices and $\sum u_j\le B-1$ is necessary. Count by stars and bars and expand the products. Thus even the coarse sign test is rare on average for long runs. The all-cancelling phase survives, and the initialized $x$ is a single specified point.

## 3. Exact inverse intersection

Assume $B\ge4b$ here. Write $G=\sum_{j<n}B^{-j}g_j$. Require the open tests $\ell<B(\Delta_j-g_j)<r$ for all $j<n$. The following are **equalities of sets**. Each row gives the permitted real values of $\Delta_0$.

| Bounds $(\ell,r)$ | Allowed set |
| --- | --- |
| Original $(-2/B,2)$ | $G+\sum_{j=0}^{n-2}e_j/B^{j+1}+B^{-n}(\ell,r)$, independently $e_j\in\{0,1\}$ |
| Refined $(-1/B,c)$ | $G+B^{-n}(\ell,r)$ |

To see this, the original tests put every $\Delta_j$ strictly between zero and $1-2/B$, by the bounds on $g_j$. In the backward equation $B(\Delta_j-g_j)=e_j+\Delta_{j+1}$ precisely $e_j=0,1$ work for every permitted successor. For the refined tests all successors lie below $c$ since $a_j\le (B/b)/(B/b+1)$ gives $g_j<c-1/B$ and hence that strict bound. Since $c\le1-1/B$, precisely $e_j=0$ works. Iterate from the last test. Different itineraries are disjoint since the forward orbit determines each integer. For $n=1$ the sum over bits is empty.

For each interval translate by $-B a_0$, add $u=0,\ldots,B-2$, divide by $B-1$ and project to the circle to obtain the exact incoming arcs. Their respective counts are $(B-1)2^{n-1}$ and $B-1$, each of width $(r-\ell)B^{-n}/(B-1)$. The refined intersection already forces total travel below $c+c n/B$, by summing the upper bounds. The signed terminal calculation below is sharper still.

To intersect any open multiplied-phase interval $(l,r)$ of width below one with the past grid after the translation, put $e=\gcd(D,B-1)$ and $D'=D/e$. There are exactly

$$
e\big(\lceil D'r\rceil-\lfloor D'l\rfloor-1\big)
$$

possible numerators modulo $D$ before imposing coprimality. Each interior integer $m$ gives $(B-1)N/e\equiv m\pmod{D'}$. The true test uses the actual $N$ from §1. In particular translating an interval across zero does not allow either endpoint.

## 4. One terminal interval, with the signs retained

Put $F=\sum_{j<M}B^{-j}a_j$, $W=B^M$. The joint solutions with a single terminal tail $z\in(1/b,1)$ to **all** the signed congruences $\Delta_j\equiv d_j\pmod 1$ are exactly

$$
x\in \frac{u}{B-1}-F-W^{-1}(1/b,1)\pmod1,\qquad 0\le u<B-1.
$$

This follows from the $j=0$ equation in §1 and suffices by propagation. The $B-1$ open arcs have width $c/W$ each. The terminal interval is sharp for the relaxed problem with $z$ free. Knowing further heads shrinks it. For the true terminal value one has points instead. For $h\mid k$ retaining the specific period replaces $B-1$ by $q=b^h-1$ in the formula for the centers and the count. More generally a period $h$ after $L\le s$ forces

$$
q(x+F+z/W)\in\mathbb Z,\qquad q=b^h-1,
$$

**for every length**, with no divisibility requirement. This is just $q b^s U$ integral. The exact congruence applies to arbitrary strings of slots with $W$ the product of their radices and $F$ their normalized partial sum. The relaxed interval is a necessary test only when the actual omitted normalized tail lies in $(1/b,1)$. This holds in particular beyond the prime $b$ when the base itself is prime. For $cq<W$ the relaxed arcs are disjoint. For larger $q$ use their union. At the true $z$ the equation is equivalent to period dividing $h$ after $s$, not necessarily after an earlier specified $L$. In digit terms it requires the entire suffix to repeat one $h$-digit word, with the usual terminating choice at ambiguous expansions. A free $z$ meeting the interval test gives only a compatible completion.

For example on a full class and $q=B-1$ the original intersection in §3 has total length $2^{n-1}(2+2/B)B^{-n}$, the refined one $(c+1/B)B^{-n}$ and the signed one $(B-1)cB^{-n-2}$. The improvement from many tests is precision in the **same** shifted multiple. The last expression is exactly what direct substitution of the terminal bounds would give. Indeed a signed survivor with substitute $z$ satisfies

$$
q b^s U-m=q(t_M-z)/W,\qquad m\in\mathbb Z.
$$

Thus the distance to the nearest integer is below $qc/W$. The converse with this symmetric bound can fail because the right side has unequal positive and negative allowances when $t_M$ is off center.

For an arithmetic test let $E=D/\gcd(D,q)$. Some incoming numerator on the $D$-grid works exactly when

$$
q E\big(F+W^{-1}(1/b,1)\big)\ \text{contains an integer}.
$$

Indeed $qN/D$ runs through $E^{-1}\mathbb Z/\mathbb Z$. If $cq E<W$ at most one residue modulo $E$ works. Its location is explicit, by the same congruence as in §3 with multiplier $q$ and translated interval $-q(F+W^{-1}(1/b,1))$. A period $h$ after the cut forces $D(F+z/W)$ to have denominator dividing $q$. This last relaxation drops the common factor saving. It leads to a criterion using no past residues.

## 5. An all-period dichotomy from two consecutive classes

Index complete length classes by $k$. Use $s_k$ for the number of earlier digits, $D_k$ for the product of earlier off-base primes, $B_k=b^k$, $m_k$ for the number of primes in the class, $W_k=B_k^{m_k}$, and $F_k$ for the normalized sum in this class. Consider all sufficiently large $k$. Write $P_k=D_{k+1}/D_k$ and $C_k=D_k b^{s_k}$. Then $C_{k+1}=R_k C_k$ with $R_k=P_k W_k$. Define the **finite** open interval and least denominator

$$
J_k=D_k\left(F_k+\frac{F_{k+1}}{W_k}
+\frac{(1/b,1)}{W_k W_{k+1}}\right),\qquad
Q_k=\min\{v\in\mathbb Z_{\ge1}:\ vJ_k\cap\mathbb Z\ne\varnothing\}.
$$

No earlier ordering enters $J_k$. Put $w_k=cD_k/W_k$. Then

* If $U$ has preperiod $L$ and period $h$, every such $k$ with $s_k\ge L$ satisfies $Q_k\le b^h-1$.
* If $U$ is irrational, **infinitely many** $k$ satisfy $Q_k Q_{k+1}>1/w_{k+1}$. In particular for infinitely many $j$,

$$
Q_j>\max(w_j,w_{j+1})^{-1/2}.
$$

The threshold tends to infinity in every base. Thus unboundedness of these finite minima is necessary and sufficient for irrationality. The product conclusion is stronger than unboundedness. In the rational case the minima even stabilize. For $U$ in lowest terms let $d$ be the part of its denominator coprime to $b$ and $\mathrm{rad}(d)$ the product of its distinct prime divisors, including $\mathrm{rad}(1)=1$. Then eventually $Q_k=d/\mathrm{rad}(d)$.

**Proof.** The number $I_k=D_k b^{s_k} V_{\pi(b^{k-1}-1)}$ is integral by §1, where $\pi$ counts primes. Hence $C_k U\in I_k+J_k$, proving the first assertion. Choose a least-denominator fraction $r_k\in J_k$ and put $y_k=I_k+r_k$. After multiplying by $R_k$, the first class contributes the exact integer $R_kD_k F_k$, absorbed into $I_{k+1}$. Consequently both $R_k y_k$ and $y_{k+1}$ lie in

$$
I_{k+1}+D_{k+1}\left(F_{k+1}+W_{k+1}^{-1}(1/b,1)\right).
$$

Indeed the next two-class interval is contained in this one-class interval by the tail bounds. Their difference has absolute value **strictly below** $w_{k+1}$, with no factor two. Both errors use the same overlap. If distinct, separation of fractions gives at least $1/(Q_k Q_{k+1})$ (or the stronger $\gcd(R_k,Q_k)/(Q_k Q_{k+1})$). Thus an eventual product bound forces $y_k/C_k$ to be a single rational eventually. Its distance to $U$ is below $c b^{-s_{k+2}}$, proving equality in the limit. The individual threshold follows since applying its reverse at $k,k+1$ would bound the product by $1/w_{k+1}$. This proof does not assume any advance bound on the preperiod.

For stabilization, $b^{s_k}$ clears the base-supported part and $D_k$ removes each other prime factor exactly once for all sufficiently large $k$. Thus $C_k U-I_k$ has reduced denominator $f=d/\mathrm{rad}(d)$. Since $|J_k|=w_k/W_{k+1}\to0$ by the scale estimate below, eventually it is below $1/f^2$. No different fraction of denominator at most $f$ can coexist with that point.

**Scale.** For fixed $b$, write $B=b^k$ and use natural logarithms. The classical prime number theorem with error $\vartheta(x)=x+O(x/\log^3 x)$ suffices (for example [Johnston and Yang, Corollary 1.2, first row of Table 1](https://arxiv.org/pdf/2204.01980#page=2)). We have $\log D_k=B/b+O_b(B/\log^3 B)$ and

$$
\log W_k=\log B\int_{B/b}^B\frac{dt}{\log t}+O_b(B/\log^3 B)
=cB+\frac{1-(1+\log b)/b}{\log B}B+O_b(B/\log^2 B).
$$

For the first equality integrate $\log B/\log t$ against $d\vartheta(t)$ by parts. The endpoints are composite for large $k$. For the second, expand at $t=Bu$ uniformly for $1/b\le u\le1$. Thus

$$
\log(1/w_k)=(1-2/b)B+
\big(1-(1+\log b)/b\big) B/\log B+O_b(B/\log^2 B).
$$

The second coefficient is positive even in binary, where the first vanishes. In particular $cqD_k<W_k$ eventually even for $q=B-1$. Full-class signed tests then allow at most one incoming residue modulo $D_k/\gcd(D_k,q)$. This uniqueness does not determine whether it is present or correct.

### How much overlap is needed?

One may keep just the first $r_{k+1}$ slots of the next class, $0\le r_{k+1}\le m_{k+1}$. Use the corresponding partial sum and replace $W_{k+1}$ in $J_k$ by $B_{k+1}^{r_{k+1}}$. The same proof works with overlap width $cD_{k+1}/B_{k+1}^{r_{k+1}}$. For a common denominator cap $H$ it suffices that $B_{k+1}^{r_{k+1}}\ge cD_{k+1}H^2$. For fixed $H$ the least nonnegative such $r_{k+1}$ divided by $m_{k+1}$ tends to $1/(b-1)$ by the estimates above.

The unit threshold for integer candidates is sharp **for just a bound on the shifted real errors**. If $\{C_k X\}<1/R_k$ eventually then $\{C_{k+1}X\}=R_k\{C_k X\}$ eventually, forcing all these fractional parts to vanish. Conversely take tolerances $\epsilon_k\ge 1/R_k$ with $R_k\epsilon_k>1$ at infinitely many indices. There exists an irrational real $X$ with $0<\{C_k X\}<\epsilon_k$ at all sufficiently large indices.

Select increasingly sparse good indices $j$ and sum $1/C_{j+1}$ over them. When a new $j$ is selected after $i$, the first nonintegral contribution for $i<k\le j$ is $C_k/C_{j+1}$ since all earlier denominators divide $C_k$. At $j$ it is $1/R_j$, strictly below $\min(1,\epsilon_j,2/R_j)$. At intermediate cuts it is strictly below $\min(1,\epsilon_k,2/R_k)$ since $R_k>1$ eventually. For each covered cut reserve half the initial slack below this minimum permanently. At each subsequent selection take the new index so large that its contribution consumes less than half the remaining unreserved slack at each of the finitely many covered cuts. Thus all the bounds persist. Positive fractional parts tending to zero are impossible for a rational. This example concerns the clock and error bounds alone. It does not prescribe prime heads or the actual interval placements.

## 6. Exact finite controls

[arcs.py](arcs.py) and [expected stdout](arcs_expected.txt) use only integers and rational arithmetic. **Finite certificate.** In the table each bound $H$ excludes **every** pair $0\le L\le s$, $1\le h\le H$, including periods with no relation to the class lengths. The grid column allows every $N/D$ at the incoming cut. The initialized column uses the actual $x$.

| Base | Complete classes | $s$ | Grid $H$ | Initialized $H$ |
| --- | --- | ---: | ---: | ---: |
| 2 | 5–6 | 18 | 27 | 34 |
| 2 | 9–10 | 360 | 401 | 568 |
| 10 | 2 | 4 | 20 | 21 |
| 10 | 2–3 | 4 | 234 | 235 |
| 10 | 3 | 46 | 197 | 214 |
| 10 | 3–4 | 46 | 2319 | 2336 |
| 10 | 4 | 475 | 1915 | 2121 |

For each row the program builds the exact interval $K=F+W^{-1}(1/b,1)$ of §4. It finds the least denominator $v$ inside $DK$ and separately inside $x+K$, then verifies $b^H\le v<b^{H+1}$. The grid calculation uses the necessary relaxation at the end of §4. Periodicity implies a denominator at most $b^h-1$ in the corresponding interval. These bounds need not be maximal. The initialized check scales the true prefix by $b^s$ and also recomputes it by the one-slot recurrence. Trial division generates the primes from scratch.

For minimality the program descends between adjacent fractions $a/b'<c'/d'$ starting at $0/1,1/0$ (infinity). It skips consecutive mediants on one side by integer division, accepting equality with an open endpoint as outside. Each move has positive step count, preserves determinant $b'c'-ad'=1$ and retains the target inside the closed bracket. Every strictly intermediate reduced fraction has positive integer coordinates in this unimodular basis, so its denominator is at least $b'+d'$. These sums strictly increase on each unsuccessful move after leaving the infinite endpoint. While that endpoint remains, the finite endpoint advances by at least one per move and stays bounded. Thus any fixed rational in the target forces termination. The returned mediant is strictly inside, and the program checks the determinant and both bracketing inequalities directly.

The arc controls use the genuine primes and the full recurrence. For binary length five exactly one grid point passes the refined tests and for length six exactly 42 do, while both initialized phases fail. In decimal lengths two and three even the grid is empty for those tests. The script also probes both endpoints and a midpoint for every bit itinerary through three increments in each case. With substitute terminal tail $1/b+0.99c$ and one cancelling phase, the decimal length-three last pair has negative signed difference. The positive tested increments still telescope. This is a boundary control with a substitute tail, not a measurement of the unknown infinite suffix.

Replay in this directory on Hail with

~~~sh
python3 -I -B arcs.py > normal.out
python3 -I -B -O arcs.py > optimized.out
cmp normal.out arcs_expected.txt
cmp optimized.out arcs_expected.txt
~~~

## 7. First missing estimate

For the original circular test a violation arbitrarily late on multiples of **each** $h$ suffices. Infinitely many violating factorial lengths suffice because every fixed $h$ eventually divides them. Infinitely many unspecified bad lengths might miss a whole progression. A finite violation only addresses preperiods already over at its cut.

The two-class test instead asks for unbounded $Q_k$ on **any** subsequence. Concretely, for arbitrarily large integers $H$ one would need a class pair for which, with $Y=D_k(F_k+F_{k+1}/W_k)$ and $\rho=D_k/(W_k W_{k+1})$, every $1\le v\le H$ satisfies

$$
(vY+v\rho/b,\ vY+v\rho)\cap\mathbb Z=\varnothing.
$$

This keeps the signed displacement of the target. Replacing it by a symmetric distance to the nearest integer can discard valid exclusions. In particular, knowing only the exact reduced denominator of $Y$ gives no adequate spacing. For large classes the off-base part is exactly $P_kP_{k+1}$ by reduction modulo each new prime, and the base part is $W_k B_{k+1}^{m_{k+1}-1}/b^{k}$ since the last head has numerator $b^k$ and all earlier terms are divisible by $b^{k+1}$ after clearing slot powers and off-base primes. Its reciprocal is much smaller than $\rho$ by the scale estimates. Neither this spacing, the counting result for a uniform phase nor the finite exclusions control the location of $vY$ for unbounded $H$. This leaves irrationality and all stronger digit laws open. Cross-model review is not independent human peer review.
