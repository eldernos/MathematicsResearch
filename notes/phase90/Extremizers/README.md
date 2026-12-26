# Binary Champernowne extremizers

**Paper proof and finite certificate.** For the ordinary concatenation of the positive binary integers, let $M$ be the lower limit of $(\log_2 N)D_N^*$ for the first $N$ shifts starting at zero. The same constant governs extreme interval discrepancy. We obtain

~~~math
0.3314557452181704 < M < 0.33145574521817042.
~~~

Every minimizing relative cut, if rational, has reduced denominator **greater than $10^8$**. At every minimizing cut (rational or irrational), every rational maximizing endpoint has denominator **greater than $10^{10}$**. The two proposed small rational coordinates fail separately. At $t_0=167809/520192$ every sufficiently small positive increment strictly lowers the profile, even after maximizing over endpoints. No finite list of endpoints represents the whole profile. Uniqueness and an exact evaluation of $M$ remain open.

**Kernel-verified.** The [Lean module](../../../NormalityChecker/Phase90Profile.lean) proves $199/1000<M<1/3$ directly for the series minimax. See the [Hail replay](LeanReplay.md). The asymptotic identification and the sharper enclosure below have separate proofs. Agent review is not independent human peer review.

## Normalization and transfer

Use the signed count in $[0,z)$ minus $Nz$. At width $r$ write $L_r=2^{r-1}$ and $N=(r-2)L_r+1+ra+f$ with $0\le a<L_r$, $0\le f<r$. Put $t=a/L_r$. Define

~~~math
c_t(y)=\min(y,1-y)-\min(t,(2y-1)_+)+ty,\qquad
K(u,z)=\min(u,z)-uz,\qquad Sx=\{2x\}.
~~~

Let $C(t,z)$ and $P(t,z)$ sum $2^{-i}c_t(S^iz)$ and $2^{-i}K(S^it,z)$ respectively, starting at zero. The wrapped and unwrapped conventions agree at 1. Set

~~~math
A=C-P,\quad H(t,z)=A(t,z)/(1+t),\quad
\Psi(t)=\max_{0\le z\le1} H(t,z),\quad M=\min_{0\le t\le1}\Psi(t).
~~~

By substitution $-A$ is exactly $F$ of [GF-639, equation (1)](../../phase89/Persistence/Profile.md). Nonpositivity uses the whole sum. Indeed $B(1/2,3/4)=1/8$. The [sign repair](../../../reviews/phase89/Sharp.md) telescopes $c_t(y)\ge g(y)-g(Sy)/2$ for $g(y)=2y(1-y)$, while $P\le g(z)$. [GF-564, Theorem A](../../phase65/w1-x-wildcard-opus.md) at normalized mantissa $1+t$ bounds the residual plus $L_r A$ in absolute value by $r^2+3r$ uniformly, with zero residual at the endpoint $z=1$. Since $N/L_r=r(1+t)-2+(1+f)/L_r$, the scaled star and extreme discrepancies both differ from $\Psi(t)$ by $o(1)$. Taking $a=\min(\lfloor L_r t\rfloor,L_r-1)$ and $f=0$ realizes every limiting cut. Continuity and the GF-639 completed-width maximum give the common limit set $[M,2/3]$.

Splitting off the first term gives the two recursions

~~~math
C(t,z)=c_t(z)+C(t,Sz)/2,\qquad
P(t,z)=K(t,z)+P(St,z)/2.
~~~

The original parameters in the costs stay fixed. A single diagonal continuation $A(St,Sz)/2$ would, for example, equal $A(0,1/2)/2 = T(1/2)/2 = 1/4$ at $t=1/2,z=1/4$. The actual continuation there is $3/8$.

## Vertices and one-sided slopes

Write $A_n$ for the first $n$ terms. The successive slopes of $c_t$ at breaks $1/2,(1+t)/2$ are $1+t,t-3,t-1$. Its values at $0,1/2,(1+t)/2,1$ are $0,(1+t)/2,(1-t)^2/2,0$. The tent $K$ is nonnegative and bounded by $z(1-z)\le1/4$. Thus

~~~math
-2^{-n-1}\le A-A_n\le 2^{1-n}.
~~~

Uniform convergence and zero values at both wrap edges give continuity, including at dyadic arguments. On a linear piece put $y=\{2^i z\}$, $u=\{2^i t\}$. The contributions to the two partial derivatives of $A_n$ are

~~~math
2^{-i}(y-{\bf1}_{t<(2y-1)_+})+z-{\bf1}_{u<z},
\qquad c'_t(y)+2^{-i}(u-{\bf1}_{z<u}).
~~~

For directional limits use the indicators, branch and wrap value from that side. In particular the Lipschitz constants are at most $n+2$ and $3n+2$. For $H_n=A_n/(1+t)$ the $t$ derivative is $(\partial_t A_n-H_n)/(1+t)$. We compare numerators against the affine target throughout.

On a closed depth-$k$ dyadic cell all wraps of the first $k$ terms lie outside its interior. In the $z$ direction the half breaks also lie outside. The remaining breaks are at $(m+(1+t)/2)/2^i$ and $z=u$ for integral $m$. Both slope jumps are upwards. Therefore $A_k$ is convex there and an upper test needs only the two endpoints. In the $t$ direction the breaks are

~~~math
t=(2y-1)_+,\qquad t=(m+z)/2^i.
~~~

Again both jumps are upwards. To lower-bound $A_k-l(1+t)$ we test both ends **and every interior break**. Values at the ends agree with the respective interior limits. Separate convexity also gives an upper bound from the four corners of a rectangle with each depth at least $k$.

## Independent finite certificate

[vertices.py](vertices.py) reconstructs and replays [tree.json](tree.json) using only integers and rational numbers. It reads no other evaluator. At $t=p/q,z=a/b$ Horner accumulation gives $2^kqb A_k$. The break numerators on the $j$th $t$ cell use denominator $2^k b$. A row records $j,j+1,k$ and a witness index (or $-1$ for a $z$ leaf). Sorted adjacent closed leaves encode a full dyadic tree. Replay checks the pinned metadata, index, width, adjacency, initial and final ends and all inequalities. The two target decimals at the top are denoted by $l,h$.

* On each of 432 $t$ leaves one listed $z$ gives $A_k-2^{-k-1}>l(1+t)$ at every vertex of the partition just described.
* At $t_0=167809/520192$ all 502 $z$ leaves give $A_k+2^{1-k}<h(1+t_0)$ at both ends.

Both trees reach depth 57. Compactness gives strict extrema with these quantifiers. The computed interval is strictly inside both the requested 15-place enclosure and the rational interval of [A1](../Profile/README.md) at `cf7834be0c15d6a81e318becea884012c10a438c`. Only the two reported rationals enter the post hoc comparison. The alternative proof uses convex vertices throughout, with no midpoint tolerances.

### Localization

Starting with the unit interval, bisect and discard $t$ cells by the same lower test with target **$h$**. This retains every minimizing cut and also $t_0$, by the strict upper certificate. At depth 50 ten cells survive. Next bisect in $z$, discarding a depth-$k$ cell when its upper test with target **$l$** succeeds at both ends of every surviving $t$ cell. Here $k\le50$, so separate convexity applies to $A_k-l(1+t)$. Every maximizing endpoint for every retained cut has value above $l$. Fourteen cells survive. With $d=2^{50}$ the hulls are

~~~math
363204619577674 \le dt \le 363204619577687,\qquad
640229913544984 \le dz \le 640229913545000.
~~~

These are simultaneous bounds at the minimum. They also cover all maximizers at the independently certified cut $t_0$. Neither cell counts nor widths prove uniqueness.

## What excludes the rational coordinates

For rational parameters the pair of running residues has a finite preperiod and period. If the preperiod sum is $E$ and the first already weighted period of length $s$ sums to $B$, the total is $E+B/(1-2^{-s})$. Here one can advance both residues together because the original parameters are stored separately. At $z_0=1019/1792$ this gives

~~~math
H(t_0,z_0)=3707048869/11184144256.
~~~

The [exact replay](expected.txt) compares $z_0-2^{-80}$ against $z_0$ through 128 terms. For new minus old the two signed tails together cost at most $5/2^{129}$ in either direction. Even after subtracting this error the increase in $A$ exceeds $11\cdot 2^{-80}/1000$. The replay checks the geometric sums too, and repeats at exponents 160 and 320. This refutes maximality of $z_0$ at $t_0$ and hence that saddle. By itself it says nothing against minimality of $t_0$.

### The cost orbit excludes the endpoint

For any retained $t$, we have $1/7<t<1/3$. From index 8 the residues of $z_0$ repeat $4/7,1/7,2/7$, so the mean $c_t$ slope is $t-1/3<0$. For each fixed such $t$ take a small negative increment $\delta$ and $n=\lfloor\log_2(\eta/|\delta|)\rfloor$, where $\eta>0$ is smaller than the distances of the three residues to all cost breaks and wraps. The periodic terms before $n$ stay in their pieces. The first eight terms are Lipschitz, the entire sweep changes by at most $2|\delta|$, and the cost tails differ by at most $2^{1-n}=O_\eta(|\delta|)$. Hence

~~~math
A(t,z_0+\delta)-A(t,z_0)
=\delta\big(n(t-1/3)+O_t(1)\big)>0
~~~

for all sufficiently small negative increments. More generally, for a nondyadic rational endpoint of eventual period $s$ the two one-sided periodic mean slopes must both vanish at a local maximum. The same calculation applies on each side, choosing the appropriate branch at a collision. The left mean must be nonnegative and the right nonpositive. The only possible periodic collision is the upward jump at $(1+t)/2$, so the means are ordered in the opposite weak sense and must be equal to zero. In particular $st$ must be integral. An interior dyadic endpoint has an eventually zero orbit and positive right mean $1+t$, which also precludes a maximum.

### The sweep orbit excludes the cut

Put $J=[9/16,57/100]$. Its interior contains the entire endpoint hull, and $57/100<4/7$. Starting at index 12, the residues of $t_0$ cycle through

~~~math
(42,84,41,82,37,74,21)/127.
~~~

Four lie strictly below $J$, three strictly above it. Choose $\eta>0$ less than their distances from $J$ and from 0 and 1. With $\delta>0$ and $n$ chosen as before, the derivative of each periodic weighted negative sweep term before $n$ is $z-{\bf1}_{u<z}$. The first twelve terms change by $O(\delta)$ uniformly, the entire cost changes by at most $2\delta$, and the remaining sweep tail is $O_\eta(\delta)$. Thus uniformly for $z\in J$,

~~~math
H(t_0+\delta,z)-H(t_0,z)
=\frac{\delta}{1+t_0+\delta}\big(n(z-4/7)+O(1)\big).
~~~

The denominator correction inside the parentheses is $-H(t_0,z)$, which is bounded. The expression is uniformly negative for all sufficiently small $\delta>0$. Outside the interior of $J$ there is a strict compactness gap below $\Psi(t_0)$ at $t_0$ since all maximizers are localized. Uniform continuity preserves half that gap for small $\delta$. Consequently $\Psi(t_0+\delta)<\Psi(t_0)$ for every sufficiently small positive increment. This step handles changes of maximizing endpoint.

Finally both reference rationals are in their respective hulls. A distinct rational of denominator $q$ is separated from a reduced $p/b$ by at least $1/(bq)$. Since $13\cdot520192\cdot10^8<d$ and $16\cdot1792\cdot10^{10}<d$, excluding the reference rationals proves the stated denominator bounds.

## No finite set of active endpoints suffices

Every strict lower target below $M$ has a finite witness list by compactness, since a strict inequality at a fixed endpoint persists on a neighborhood of the cut. Representing the full function $\Psi$ is different. In fact any sequence of positive cuts tending to zero needs infinitely many distinct maximizing endpoints.

Otherwise one fixed endpoint $z$ maximizes on a subsequence and, by continuity, also at zero. At zero $H$ is the Takagi function. The bound

~~~math
\|x\|+\|2x\|/2\le1/2
~~~

is an equality precisely when $\{x\}\in[1/4,3/4]$. Attaining $2/3$ requires equality in every consecutive pair, so $z$ is nondyadic and its binary digits in aligned pairs are always 01 or 10. Every even residue therefore lies in $[1/3,5/12]\cup[7/12,2/3]$ by appending a tail in $[1/3,2/3]$ to the first pair. Every odd residue lies in $[1/6,1/3]\cup[2/3,5/6]$ by doubling. For $0<t<1/12$ the residues are uniformly separated from the breaks and wraps, and the two slopes per pair are $1+t$ and $t-1$ in some order. The earlier small-increment estimate, now to the right, gives a gain $\delta(nt+O(1))$ in $A$ for every fixed such $t$ and sufficiently small $\delta>0$. This contradicts maximality on the subsequence. Whether a finite list can attain the exact minimax value after minimizing its envelope is a separate question.

## Nested enclosures and figure data

For a guaranteed procedure take $d_n=2^n$ and compute $G_n=\min_j\max_a H_n(j/d_n,a/d_n)$ for $0\le j,a\le d_n$. The inner maximum is exact for $H_n$ by convexity between adjacent endpoints. At a minimizing grid cut the infinite profile is at most $G_n+2/d_n$. In the other direction round any cut down to the grid and keep its grid witness. Since $|A_n|\le2$, the time Lipschitz constant of $H_n$ is at most $n+4$. Including the negative tail gives

~~~math
G_n-(n+5)/d_n < M < G_n+3/d_n .
~~~

Intersect these rational intervals successively. Stop at the first $n$ with $(n+8)2^{-n}$ below the requested width. This terminates, and the total work through level $n$ is $O(n4^n)$ operations on $O(n)$-bit integers by direct accumulation and cross multiplication, or $O(n^3 4^n)$ bit operations with schoolbook arithmetic. Streaming the running extrema avoids storing a grid. This general fallback does not require a lucky choice of witnesses.

[figure.json](figure.json) stores the panels **full** and **inset**. For each panel let $d$ be its denominator. Rows give the left numerator $j$, the line sample at $j/d$, and two certified bounds on the **entire closed cell** $[j/d,(j+1)/d]$. The last right sample appears separately. Values are rational strings. Draw the samples as a polyline, the bounds as adjoining rectangles, and the separate minimax interval as a horizontal strip or annotated level.

The samples maximize $H_n$ at the grid cut with $d=2^n$. Both orbits terminate at the grid vertices. The search skips a coarser cell only when its vertex upper estimate with tail cannot beat the best actual grid value. The band top uses the larger neighboring sample plus $2/d$, by separate convexity after clearing the denominator. The bottom uses the best of three cell lower bounds, one for each neighboring sample witness and one for $z_0$. Each uses the minimum of the tail-corrected ratio over all time vertices, valid since an affine ratio with positive denominator is monotone or constant between breaks. The connecting line is only a visual aid.

## Base three changes sign

Use [GF-564, §2](../../phase65/w1-x-wildcard-opus.md) with $t=y-1$ (range $[0,2]$), $S_3x=\{3x\}$ and $g_3(s)=(3s-1)_+/2-s$. Write $F_3(t,z)$ for the **signed** profile $\Phi_{3,1+t}(z)$ before division by $1+t$. The term of weight $3^{-i}$ is

~~~math
g_3(s)+\min(t,(3s-1)_+)-ts+K(u,z),
\qquad s=S_3^iz,\quad u=S_3^it.
~~~

At $t=z=1/2$ both residues are fixed. The first three contributions inside the term cancel and the tent contributes $1/4$, giving $F_3=3/8$. At the same cut with $z=1/3$ the endpoint orbit goes to zero. The nonsweep sum is $-1/2$ and the sweep sum is $1/4$, so $F_3=-1/4$. Even three terms certify both signs. The absolute term before weighting is bounded by $1/3+1/2+1/4=13/12$ at this cut, making the omitted tail at most $13/216$.

Let $p=\max_z F_3(1/2,z)$ and $q=-\min_z F_3(1/2,z)$. The scaled extreme profile is $(p+q)/(3/2)$ and the star profile is $\max(p,q)/(3/2)$. Their difference is at least $1/6$ at this cut. This does not compare the two global lower limits.

## Replay

From this directory run

~~~sh
python3 -I -B vertices.py > normal
python3 -I -B -O vertices.py > optimized
cmp expected.txt normal
cmp expected.txt optimized
python3 -I -B vertices.py --write > regenerated
cmp expected.txt regenerated
git diff --exit-code -- tree.json figure.json
~~~

The ordinary replay checks the serialized partition without running the tree search. Regeneration also builds both figure panels. Negative controls corrupt an endpoint, remove a leaf, reverse the order, truncate a tail and supply a false root bound. Further checks cover wrapping, endpoints, the old sign error, exact periodic values, localization and orbit separations. Hail reproduced the LF fixture and both JSON files byte for byte.

The [Lean proof](LeanReplay.md) uses separate integer bounds. On the cell $j\le dz\le j+1$, $d=2^k$, the wrapped argument at $r=2^i$ for $i<k$ can be represented between $(jr\bmod d)/d$ and $((jr\bmod d)+r)/d$ with the same cost. At a wrap the representative can be 1. For $t=165/512$ the functions `pos` and `neg` bound the scaled cost difference from above by bounding each signed component on this interval. The kernel computes a closed binary tree with a depth cap of 16 and common upper margin $999/3000$. Its single lower leaf uses $z=1/2$ and two terms, with common lower margin $1/5$. The generic cover theorems retain a strict gap from the desired target, so taking infima and suprema cannot lose strictness.
