# Initialized discrepancy bounds for Champernowne concatenation

The [signed calculation](Profile.md) sharpens the binary application. The [initialization review](../../../reviews/phase89/CG.md) shows that the coarse 1/9 cap below follows without the histogram. Complete widths have no incomplete cycles, so the term Q for those widths can be set to zero in (1). The positive contribution from a better initial bound in (3) decays like 1/M. For a history that is arbitrary before the given succession rule starts, the seed supplies essential additional information. For the original number the seed is itself computed from the rule. See also [Schiffer](https://doi.org/10.4064/aa-47-2-175-186).

**Paper proof.** Fix an integer $b\ge2$. The generating rule concatenates the ordinary base-$b$ expansions of the positive integers in increasing order with no zero padding, starting at 1. Let $x_b$ have this fractional expansion. It is the canonical expansion since there are infinitely many zeros. Let $T_0=0$ and let $T_r=\sum_{i=1}^r i(b-1)b^{i-1}$, the number of digits through the end of all width-$r$ integers. Write $r(n)$ for the unique width with $T_{r(n)-1}\le n<T_{r(n)}$. The arithmetic identity used below is succession of consecutive integers in each width, including their *actual* residues and the next width at a carry. All bounds apply to the same expansion and use no normality assumption.

## Centered counts in arbitrary start ranges

For a start range $[s,t)$ of positive length, let $A_r$ be the number of whole width-$r$ integers in that range, and let $F$ be the number of digits in its one or two fragments of integers. If both endpoints lie within one integer there is just one fragment. Sum over widths touched by whole integers, or include extra widths when using a weaker upper bound. Put

```math
\lambda_b=1+\frac{2}{b-1},\qquad Q_r=\sum_{d=1}^{r-1}(b^d-1),\qquad
B(s,t)=F+\sum_{r:A_r>0}(\lambda_b A_r+Q_r).
```

For every half-open interval $I\subseteq[0,1)$ the signed sum from [the common conventions](README.md#c1-what-a-finite-prefix-alone-guarantees) satisfies

```math
|H_{s,t-s}(I)|\le \min(t-s,B(s,t)). \tag{1}
```

Each partial digit and each leading column of a whole integer costs at most one in absolute centered count. At a nonleading column with $d$ digits left in the integer, $1\le d\le r-1$, the next $d$ digits are the base-$b$ residue of the integer modulo $q=b^d$ padded to length $d$. The actual orbit point lies in the corresponding half-open cell of length $1/q$ regardless of the subsequent digits. This treats words that cross to the next integer, including carries, without guessing a continuation. As the $A_r$ consecutive integers run through a full cycle modulo $q$, there is one point per cell. For any $I$, complete cells inside $I$ and cells intersecting $I$ bracket both signs of the centered count with absolute error at most two per cycle. At most $q-1$ points remain in an incomplete cycle, each costing at most one. Thus the absolute error in the column is at most $2A_r/q+(q-1)$. Sum over the nonleading columns and use $\sum_{d\ge1}b^{-d}=1/(b-1)$. Whole integers, leading positions, ranges crossing a carry, and partial final integers are all included in (1). For a $k$-word, columns with $d\ge k$ lie entirely within their integer and membership is exactly a residue-interval test. Columns with $d<k$ use the cell bracket for the infinite bound and explicit successor digits for the finite certificate below.

For $n\ge T_1$, put $r=r(n)\ge2$. The relation $T_{r+1}=bT_r+b^{r+1}-1$ implies that the width at the end of $[n,2n)$ is at most $r+1$. There are at most $n/r$ whole integers and at most $2(r+1)$ fragment digits. Hence

```math
h_b(n)=\frac{\lambda_b}{r}+\frac{Q_r+Q_{r+1}+2(r+1)}{n},\qquad
D_{2n}\le\frac12D_n+\frac12 h_b(n). \tag{2}
```

The estimate holds at **every** integer $n\ge T_1$, with zero exceptions. For an explicit decreasing majorant in the width, $Q_r\le b^r/(b-1)$ and $n\ge(r-1)(b-1)b^{r-2}$. Also $2(r+1)/b^{r-2}\le6$ for $r\ge2$. Therefore $h_b(n)\le\lambda_b/r+K_b/(r-1)$ with $K_b=b^2(1+b)/(b-1)^2+6/(b-1)$. In the [contraction modulus](README.md#c2-three-propagation-criteria), take $\rho=1/2$, $L=1$, and $H=T_{r-1}$ for any $r\ge2$ satisfying

```math
\frac{\lambda_b}{2r}+\frac{K_b}{2(r-1)}+\frac{1}{2T_{r-1}+1}\le\varepsilon/4.
```

Use $M\ge 2^K H$ where $2^{-K}\le\varepsilon/2$ and $K\ge1$. This proves extreme discrepancy convergence and base-$b$ normality. Equation (1) also gives the direct uninitialized bound $D_M\le B(0,M)/M$. For $R=r(M-1)\ge2$, the total number of whole integers is below $b^R$, the sum of the residual costs is at most $b^{R+1}/(b-1)^2$, and the partial cost is at most $R$. Since $M\ge(R-1)(b-1)b^{R-2}$ and $M\le Rb^R$, this bound is $O_b(1/\log M)$.

## Initialization with a finite certificate

Let $N_0=T_u$ for any $u\ge1$. A valid seed is an upper bound $e_0$ on $D_{N_0}$. Given this seed, signed additivity and (1) give the following initialized bound at **every** $M>N_0$:

```math
D_M\le\frac{N_0 e_0+\min(M-N_0,B(N_0,M))}{M}. \tag{3}
```

Use $D_{N_0}\le e_0$ at equality. This interpolation uses the exact start $N_0$, covers odd cutoffs and costs only the actual remaining width blocks. Replacing $e_0$ by $U_0=B(0,N_0)/N_0$ yields a proof with the same arithmetic budget and no measured prefix. The initialized upper estimate improves that estimate by exactly $N_0(U_0-e_0)/M$. It can also be intersected with the direct uninitialized bound $B(0,M)/M$ and with 1. In particular, the seed changes the bound on later cutoffs, even though (2) proves convergence independently.

**Exact binary input.** Take $b=2$, $u=64$, $N_0=63\cdot2^{64}+1$, and grid depth $k=8$. The required precision is the first $N_0+7$ digits in the canonical binary expansion. The last seven are given by the first seven digits of the integer $2^{64}$. For $w\in\{0,1\}^8$ let $c_w=C_w(0,N_0)$ and put

```math
S_j=\sum_{w<j}(256c_w-N_0),\qquad 0\le j\le256,
\qquad e_0=\frac{\max_jS_j-\min_jS_j}{256N_0}+\frac{2}{256}.
```

Here $w<j$ compares the encoded integers, and the range of $S_j$ is the exact largest absolute excess on the finite interval grid, scaled by $256N_0$. Bracketing arbitrary intervals by inner and outer grid intervals adds at most $2/256$ for either sign. The frozen replay verifies $e_0<3/65<U_0$ from integer counts. It computes a bound rather than a finite estimate of unknown discrepancy on intervals with nongrid endpoints.

One convenient uniform corollary of (3) is $D_M<1/9$ for all $M\ge N_0$. For $M>N_0$, let $R=r(M-1)\ge65$. The whole integers counted in $[N_0,M)$ have width at least 65, and there is at most one partial final integer. In binary, $\lambda_b=3$ and $Q_r=2^r-r-1$. Consequently $\sum_{r=65}^R Q_r<2^{R+1}$ and $M\ge T_{R-1}=(R-2)2^{R-1}+1$. The partial cost is at most $R/M\le65/T_{64}$ because $R/T_{R-1}$ is decreasing for $R\ge65$. Bound the initial and whole-integer terms together by $3/65$, and the residual by $4/63+65/T_{64}$. The sum is strictly below $1/9$. The more precise initialized curve (3) gives the strict pointwise improvement over the seed-free version even when this coarser cap loses it. At $M=N_0+1$ the cost of the new start is at most 1, and the replay additionally checks that the initialized bound there is smaller than the direct uninitialized bound.

### Exact seed count in two ways

In a complete binary width-$r$ stage for $r\ge k$, the internal leading column gives $2^{r-k}$ occurrences of $w$ if its first bit is 1, and zero otherwise. Each of the $r-k$ remaining internal columns is exactly uniform across $w$, with $2^{r-k-1}$ occurrences when there is such a column. For a crossing with $a$ digits remaining, $1\le a<k$, put $p=k-a$. The low $a$ bits of the current integer and the high $p$ bits of its successor specify $w$. In the successor range $[2^{r-1}+1,2^r]$, temporarily move its upper endpoint $2^r$ to $2^{r-1}$. For this substitute the predecessor residue is still all ones and the successor high bits are still a leading 1 followed by zeros. The modified successor range is $[2^{r-1},2^r)$. Each allowed high prefix describes an aligned block of $2^{r-p}$ successors, with all predecessor residues equally represented because $r-p\ge a$. Thus the crossing contributes $2^{r-k}$ occurrences if bit $a+1$ of $w$ is 1, and zero otherwise. This replacement is a counting identity, not a modification of the generator. The sum of all internal and crossing counts is

```math
c_w^{(r)}=2^{r-k}\left(\#\{\text{ones in }w\}+\frac{r-k}{2}\right).
```

For $r=k$ the second term is zero. For $r<k$, generate the first $T_{k-1}+k-1$ digits and count those $T_{k-1}$ starts directly. The second implementation sums internal residue intervals over consecutive integers, then counts crossing residues on the intersection of the actual predecessor range with the high-prefix interval for its successor. It separately adds the carry to the next width. The checker compares all 256 aggregate bins from these two calculations, and checks both calculations against explicitly generated digits at small widths. Small partial start ranges are checked by direct word enumeration, with endpoint lengths charged separately. These three checks exercise different constructions of the counts.

## Interface and evidence boundaries

- Inputs are the exact generator identity and start convention, integer radix and seed cutoff, exact histogram or authenticated lower and upper counts with grid depth, and the arithmetic tail budget (1). For any $M\ge N_0$, evaluate (3) using integer widths, counts and rational operations. For a rational interval grid with per-cell count intervals, maximize both signed discrepancies over contiguous unions using their count bounds, then add $2b^{-k}$. A finite claim about all starts needs the lookahead even if its counts are compressed by arithmetic.
- The checker accepts the fixed arithmetic seed. Its rejection cases deliberately drop carry starts, reuse an incorrect histogram or omit required lookahead. The zero continuation has the same finite input and already violates (2) at $n=N_0$. At least $N_0-7$ of its first $2N_0$ orbit points equal zero, so intervals $[0,\delta)$ as $\delta\downarrow0$ certify $D_{2N_0}\ge(N_0-7)/(2N_0)>e_0/2+h_2(N_0)/2$. The two implementations and the frozen output supply finite evidence. Equations (1)–(3) are paper deductions from actual succession and exact counting, so replay at a finite range carries no independent guarantee for future integers.
- The analogous repository example [GF-590](../../../docs/results.md#gf-590) concerns reciprocal-prime blocks with different arithmetic premises. Champernowne normality and the asymptotic discrepancy order are established in the literature. Becher and Graus give upper and lower bounds of order $1/\log N$ in the defining radix, via an elementary count for the decimal case and its radix variants. The contribution here is the explicit local contraction and the certified, cutoff-dependent initialization curve. [Becher and Graus, *The Discrepancy of the Champernowne Constant*, Theorems 9–10 and Remark 12](https://doi.org/10.1080/00029890.2025.2583887)
- For another fixed expansion the missing input for (2) is an independently proved, effective bound $|H_{n,n}(I)|\le n h(n)$ with $h(n)\to0$, uniform in $I$ and at every sufficiently large integer $n$, or a different arithmetic inequality implying the contraction. The proof above supplies that input in the defining base of the specified generator. It provides no input at multiplicatively independent bases or for the classical constants in the dispatch.
