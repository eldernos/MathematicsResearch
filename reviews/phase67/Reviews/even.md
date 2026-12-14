# Even bases and the memory needed for sharp parity discrepancy

**Paper proof.** For $b=2m\ge4$, let $p$ be even minus odd first-digit probability and let $D$ be the supremum of $|\mu([s,t))-(t-s)|$ over $0\le s<t\le1$. For stationary digit laws of memory at most $r$, let $P_r(b)$ be the supremum of $p\ge0$ with $D=p/b$. Put $P=(m-1)/(2m-1)$.

* **Every even base $b\ge6$ has $P_1(b)=P$.** In fact the one-step attainable set is the entire closed interval $[0,P]$. The examples below are irreducible, aperiodic and atomless. None with $p>0$ is i.i.d.
* **Base four is exceptional.** $P_1(4)<1/3=P_2(4)$. I reproduce and verify the Phase 67 D agent's endpoint example below. Phase 66 identifies $P_1(4)$ more precisely.
* Thus $P_r(b)=P$ for every $r\ge2$ in all these bases, with attainment. Memory means **at most** $r$. The minimum memory at the positive endpoint is two for base four and one thereafter.

For example at $b=6$ take initial weights $(7,3,7,3,7,3)/30$. The next-digit rows after an even digit, after 1 or 3, and after 5 respectively are

$$
(14,2,11,3,7,5)/42,\qquad
(0,4,3,3,8,0)/18,\qquad
(0,4,3,3,5,3)/18.
$$

These give $p=2/5$ and $D=1/15$. The key freedom is that every odd row can avoid digit zero. This permits a large even-to-zero transition without violating any odd-cell prefix bound.

## Universal bound and coding

Use the greedy cells $C_j=[j/b,(j+1)/b)$. For a symbolic stationary law projected modulo one, the event of an eventually constant maximal digit has mass equal to the mass $q$ of the constant maximal path. Indeed its increasing union over starting positions has constant event probabilities by stationarity. The only positive-mass ambiguity can therefore change symbolic contrast $p$ to greedy contrast $p+2q$. The absolute cell errors are at most $D$, so $p+2q\le bD$, giving $q=0$ under equality. All the following upper bounds allow atoms.

Set $a=1+p,\ c=1-p$. Equality forces all even and odd cell masses to be $a/b$ and $c/b$ respectively, since every signed cell error must be maximal. In particular the prefix error $G(x)=\mu([0,x))-x$ alternates between $0,p/b$ at the grid points and must stay in $[0,p/b]$ by subtraction. In every even cell its last piece of length $u/b$ has mass at least $u/b$ by the complementary prefix bound. By stationarity the right tail $M(u)=\mu([1-u,1))$ thus satisfies

$$
 M(u)\ge m u/b + M(u/b).
$$

Iteration gives $M(u)\ge mu/(b-1)$. At $u=1/b$ this yields $c\ge m/(b-1)$, equivalently $p\le P$. This is the zero-excess argument of Phase 65 W §1. At $p=P$ every inequality in this tail iteration starting at $1/b$ is tight. In particular each even-to-last pair has mass $1/b^2$, each nonlast odd-to-last pair has mass zero and the last-to-last pair has mass $c/b^2$.

For i.i.d. digits with $p>0$ the even-to-last mass would be $ac/b^2<1/b^2$, already contradicting the even-cell tail test at $u=1/b$.

## Common verification rule

Write $w_i=a$ for even digits and $w_i=c$ for odd digits. Use initial probabilities $w_i/b$ and transition probabilities $T_{ij}=V_{ij}/(bw_i)$. Thus the row and column sums of $V$ must both be $bw_i$ at index $i$. We group digits with identical rows. All matrices below have at least two positive entries per row. The largest transition is strictly below one, so cylinder masses decay geometrically. Each coded point has at most two expansions, whence the projection is atomless, the code agrees almost surely with greedy digits, and conditional distribution functions are continuous.

Let $F_i(t)$ be the conditional probability that the tail after $i$ is in $[0,t)$. Write $S_i(k)=\sum_{j<k}V_{ij}$. Then
$$
 bw_i F_i((j+t)/b)=S_i(j)+V_{ij}F_j(t).
$$
The desired root bounds are
$$
 t\le a F_i(t)\le t+p\quad(i\text{ even}),\qquad
 t-p\le c F_i(t)\le t\quad(i\text{ odd}).
$$
Indeed at $(i+t)/b$ the error is $(w_iF_i(t)-t+p\,{\bf1}_{i\ {\rm odd}})/b$. Hence these bounds give $0\le G\le p/b$, and subtraction at arbitrary real endpoints gives **all** half-open interval bounds with equality on cells.

For affine walls $\ell_i\le F_i\le u_i$ define the lower and upper margins at node $k$ by
$$
 S_i(k)-bw_i\ell_i(k/b),\qquad bw_i u_i(k/b)-S_i(k).
$$
Check both are nonnegative. At $k=j$ the margins must also cover respectively $-V_{ij}\ell_j(0)$ and $V_{ij}u_j(0)$. At $k=j+1$ they must cover $V_{ij}(1-\ell_j(1))$ and $V_{ij}(u_j(1)-1)$. The tests for different adjacent branches are separate, so take the maximum, never their sum. The two endpoint tests imply the branch inequalities for every $t$ by affinity. The walls below enclose the diagonal. Starting at $F_i(0)=0$, induction yields the bounds at every finite radix fraction, then continuity gives every real argument.

## Large contrasts, including the ceiling

Let $1/3\le p\le P$ and $m\ge3$. Group the digits as $E$ (all even), $O$ (odd except the last), $L$ (last). Superscript repetition in this display means concatenation of $m-2$ copies of the indicated pair. Set $d=2c-c/m$.
$$
\begin{aligned}
 V_E&=(2a,p),\ (1+3p,c)^{m-2},\ (3p+c/m,d),\\
 V_O&=(0,2c-p),\ (c,c)^{m-2},\ (1+c,0),\\
 V_L&=(0,2c-p),\ (c,c)^{m-2},\ (1,c).
\end{aligned}
$$
Here $1\le d\le4/3$ and $3p+c/m=1+a-d\le a$. All entries are nonnegative. Every state reaches 2, which reaches all digits and has a self-loop. Directly $mV_E+(m-1)V_O+V_L=b(a,c,\ldots,a,c)$, and the row sums are $ba,bc,bc$. For clarity the internal prefix sums are

| Node $k$ | $E$ | $O$ | $L$ |
|---|---|---|---|
| $1$ | $2a$ | $0$ | $0$ |
| $2\le k\le b-2$ | $ak+(1+{\bf1}_{k\ {\rm odd}})p$ | $ck-p$ | $ck-p$ |
| $b-1$ | $ba-d$ | $bc$ | $(b-1)c$ |

Use walls
$$
 E:[t/a,(t+p)/a],\qquad O:[(t-p)/c,6t/5],\qquad L:[(t-p)/c,t].
$$
They imply the root bounds since $6c/5\le1$. Only even nodes need extra upper margin and only odd nodes need extra lower margin. Here is the full check.

* At 0 the required upper margin on row $E$ is $2p\le bp$, and on the other rows zero. At $b$ there is no extra test since $u_L(1)=1$. At internal even $k$ the two upper costs are $V_{ik}p/a$ and $V_{i,k-1}/5$. The second is at most $p$ on all rows since the preceding odd weight is at most $2c-p\le1$. On row $E$ the margin is $(b-k-1)p$. The first cost is at most $2p$ for $k\le b-4$ and at most $p$ for $k=b-2$. On row $L$ the margin is $p$ and $V_{Lk}\le1$. On row $O$ the margin is $p+ck/5$, enough even for $V_{O,b-2}=1+c$, since $p(1+c)/a\le p+pc/a\le p+ck/5$ for $k\ge2$.
* At odd $k$ the lower costs are $V_{i,k-1}p/a$ and $V_{ik}p/c$. At $k=1$ each costs at most $2p$, while the margins are $2a-1$ and $bp-1$ on the even and odd rows, both at least $2p$. For $3\le k\le b-3$ each costs at most $2p$, and the margins are $(k+2)p$ and $(b-k-1)p$. At $b-1$ the even row has margin $bp+1-d\ge2p$ and costs at most $2p$ since $d\le2c$. Row $O$ has margin 1 and costs at most $(1+c)p/a\le1$. Row $L$ has margin $p$ and costs at most $p$.
* For the opposite margins, lower at internal even nodes is $(k+1)p$ on $E$ and $(b-k-1)p$ on both odd rows. Upper at odd nodes on $E$ is $(b-2)p-1$ at 1, $(b-k-2)p$ in the interior and $d-1$ at $b-1$, all nonnegative. On both odd rows the prefixes through $b-2$ are at most $ck$. At $b-1$ the last row meets its upper bound and $bc\le6c(b-1)/5$ covers $O$. Both outside nodes satisfy the basic margins by normalization.

This proves the endpoint theorem directly, independently of the next family.

## Small contrasts

Let $0\le p\le1/3$. Separate digit 0 into type $Z$ and let $E$ now denote the other even digits. Keep $O,L$ as before. Put $h=2/(m-1)\le1$. Specify $S_i(k)=w_i k+p\,s_i(k)$ and take successive differences to obtain $V$. Set $s_i(0)=s_i(b)=0$.

| Row | $k=1$ | internal even $k$ | odd $k\ge3$ |
|---|---|---|---|
| $Z,L$ | $0$ | $-4/3$ | $0$ |
| $E$ | $1+h$ | $h/3$ | $1$ |
| $O$ | $1$ | $h$ | $1+h$ |

The sum of $s_i(k)$ over all digits is zero at even nodes and $b$ at odd nodes. This gives both required margins of the matrix by differencing and normalization. The entries are positive except possibly $V_{O,b-1}=c-(1+h)p\ge0$. Indeed the $Z,L$ rows lose at most $4p/3$, $E$ loses at most $2p$, and earlier $O$ drops are at most $p$. Again every state communicates via 2 and the chain is aperiodic.

Use walls
$$
 Z:[t/a,t],\quad E:[t/a,(t+p)/a],\quad O:[t,t/c],\quad L:[(t-p)/c,t].
$$
For $p=0$ the matrix is uniform. Otherwise measure margins in units of $p$. At internal even nodes the upper costs are $V_{ik}/a$ and $V_{i,k-1}/c$.

* For $Z,L$ the margin is $4/3$. The costs are at most $1+4p/(3a)$ and $(a-4p/3)/c$, both at most $4/3$.
* For $E$ the margin is $b-k-h/3\ge5/3$. The costs are at most $1+p/a$ and $(1+hp/3)/c\le5/3$.
* For $O$ the margin is $k-h\ge1$. The weights on the current and preceding branches are 1 and at most $c$, respectively.

At odd nodes the lower costs are $V_{i,k-1}/a$ and, only for $k=b-1$, $V_{i,b-1}/c$.

* For $Z$ the margin is $k$, the first cost is 1 at $k=1$ and at most $4/3$ thereafter. The final cost is $a/c\le2$.
* For $L$ the margin is $b-k$. Both costs are at most 1 since $c+4p/3\le a$ and $V_{L,b-1}=c$.
* For $E$ the margin is $k+s_E(k)\ge2$. The first cost is at most $1+2p/a$ and the final cost is $1/c\le3/2$.
* For $O$ the margin is $s_O(k)\ge1$. The preceding weight is 1 and the last weight is at most $c$.

No other extra costs occur since $u_Z(0)=0$ and $u_L(1)=1$. Lower margins at internal even nodes in row order $Z,E,O,L$ are $k-4/3,k+h/3,h,b-k-4/3$. Upper margins at odd nodes are $0,b-k-s_E(k),k-s_O(k),0$, all nonnegative. The outer basic margins follow by normalization. This finishes the one-step construction for every $p$.

## Base four

**Short independent obstruction.** Suppose a one-step law has $p=1/3$ and equality. With $B_{ij}=w_iT_{ij}$ the margins are $w_i$. The tail equalities above force $B_{03}=B_{23}=1/4$, $T_{33}=1/4$, $B_{13}=0$. The even-cell tail bound for lengths $u/16$ now gives $1-F_3(1-u)\ge u$ by conditioning on the next digit 3. Thus $F_3(t)\le t$. Also $F_1(t)\le t/c$ by the odd-cell bound.

Both $B_{00},B_{20}\le1/4+p$ by the even-cell prefix test, so $B_{10}+B_{30}\ge a-2(1/4+p)>0$. The odd prefixes in branch zero give $B_{i0}F_0(t)\le t/4$ for $i=1,3$, while $aF_0(t)\ge t$. Thus $F_0(4^{-n})=T_{00}^n$ is bounded above and below by fixed positive multiples of $4^{-n}$, forcing $T_{00}=1/4$. Consequently
$$
 B_{10}+B_{30}\ge a-a/4-(1/4+p)=5/12.
$$
But $F_0(3/4)=1-1/(4a)=13/16$. At $3/16$ in rows 1 and 3 the bounds above give $B_{10}\le3/13$ and $B_{30}\le3c/13$, summing to at most $5/13$. This is impossible.

For strictness of the **supremum**, take any sequence approaching $1/3$ under equality and a converging subsequence of its transition matrices. For each finite radix fraction the conditional prefix values are finite sums of cylinder products, hence converge. The limiting matrix retains both margins, the recursion on this grid and all root bounds there. The preceding argument uses only grid tests. In particular the last-column identities in the limit follow by iterating the same right-tail inequality on the grid with symbolic suffix probabilities, starting at $1/4$. Equality of the infinite lower sum forces equality of the first step. This gives the same contradiction without any continuity assumption for the limiting projection.

Phase 66 D gives the sharper maximum as the unique positive root of
$$
 23265p^4+59734p^3+41985p^2-2496p-5096=0.
$$
Its standalone Lean theorem quartic_of_outer_branches assumes the scalar margin and prefix inequalities, function recursions, normalization and two-sided bounds in the specified contrast range. The passage from the law to those hypotheses is on paper, as is attainment with a finite certificate. The short obstruction here uses none of that algebra.

**Verification of the Phase 67 D endpoint.** Take stationary pair weights
$$
 96\,\pi_{ij}=\begin{pmatrix}
 10&5&11&6\\5&4&7&0\\14&4&8&6\\3&3&6&4
 \end{pmatrix}.
$$
Append a digit and drop the oldest. After 1, 2, 3 use the corresponding normalized row. After 20 use $B=(11,4,10,3)/28$. After every other pair ending in zero use $A=(3,2,4,3)/12$. Row and column sums are $(32,16,32,16)$ before division by 96 and $18A+14B=(10,5,11,6)$ gives the only nontrivial pair balance. Pair 13 is null, has no incoming stationary flow and its choice of continuation is immaterial. The initial conditional row after zero is $G_0=(10,5,11,6)/32$. All rows have largest entry below $1/2$. The resulting path projection is atomless.

Use walls
$$
 A:[4t/5,t],\quad B:[t,(3t+4)/7],\quad G_0:[3t/4,(3t+1)/4],
$$
$$
 1:[t,3t/2],\quad 2:[t,(3t+1)/4],\quad 3:[(4t-1)/3,t].
$$
In the common verification rule use normalized rows, replacing the multiplier $bw_i$ by 1 and $V$ by the row probabilities. The successor on zero is $B$ from row 2 alone and $A$ otherwise. Nonzero digits use the digit's own row. The accompanying exact check verifies all $6\cdot4\cdot2\cdot2=96$ inequalities. The four initial walls imply the root bounds. The same induction and subtraction therefore prove $D=1/12$ for all intervals. Pair 20 and pair 00 have positive weight and distinct next rows, so the order is exactly two.

## Provenance and replay

The reference checkout is 5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd. The baseline is [Phase 65 W §§0–1](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w1-w-sharp-parity-opus.md), with the earlier [one-step range through 1/5 in Phase 63 §3](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase63/w1-w-wildcard-neon.md). I verified the Phase 66 archive SHA-256 970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244 and manifest SHA-256 6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d against the brief and checked all 65 loose entries. The relevant files are Parity.md, D-proof.md and D-Markov.lean. The base-four pair example and walls come from [Phase 67 D](../D/proof.md).

**Finite certificate.** Run [even.py](even.py) with Python 3 in normal and optimized mode. Both Hail runs with isolated Python and bytecode writing disabled exited successfully with the same output

~~~text
Base 4 endpoint inequalities: 96
Bases 6 through 100: 384 examples, 284928 endpoint inequalities
~~~

The larger-base runs sample rational parameters. The universal claim follows from the inequalities proved above. No new kernel verification or independent human peer review is claimed. These statements concern stationary probability laws. They supply no Markov hypothesis, contrast or discrepancy for any named arithmetic orbit and change no benchmark.
