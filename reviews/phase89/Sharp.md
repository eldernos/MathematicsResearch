# Review of the signed binary Champernowne profile

**The proof is incomplete as written.** The pointwise claim $B(t,y)\le0$ is false. In fact $B(1/2,3/4)=1/8$. The replacement estimate below proves the required inequality $F(t,z)\le0$ and preserves all theorem conclusions, including the sharp constant $2/3$ and the strict every-cutoff bound $1/94$. The signed count formula and its stated error bound check independently of the false pointwise claim.

Reviewed commit `00a9c73e39c53ef5140bc5e3c7f2de2a494bccdf`, tree `a2a9cd8e68498b85484f427c39d0add6e63d0c78`, profile blob `d5941b9c2d2bda76479ccb1482a461d2ac7fcdab`. Scope is the [signed profile](../../notes/phase89/Persistence/Profile.md), the complete-width count in [Champernowne](../../notes/phase89/Persistence/Champernowne.md), and the positive control in [dispatch C](../../docs/phase89-dispatch.md#c--persistence-as-a-theorem-about-all-later-prefixes). This agent review does not constitute independent human peer review. The inequalities and limits are paper deductions. The checker supplies finite evidence for the specified ranges.

## Signed counting from the expansion

Use canonical binary digits and count the first $N$ shifts at starts $0,\ldots,N-1$. The count below $z$ is $C_N(z)$ and $H_N(z)=C_N(z)-Nz$. In particular, $H_N(0)=H_N(1)=0$. Let $T_s=(s-1)2^s+1$ be the sum of the complete width lengths, including $T_0=0$. Write $\mathcal T$ for the Takagi function. For depth $k\ge1$, the grid has denominator $Q=2^k$. A seed cutoff $T_u$ with $u\ge k-1$ needs $k-1$ actual lookahead digits. The centered residual on the grid is $\Delta(z)=H_{T_u}(z)+2^u\mathcal T(z)$.

**Complete widths.** At width $s\ge k$, classify the starts by the number $d$ of digits left in their integer. At $d=s$, the leading bit contributes $2^{s-k}$ occurrences to a given word precisely when its first bit is 1. For $k\le d<s$, the $k$ bits run uniformly, with $2^{s-k-1}$ occurrences per word per column. When $1\le d<k$, classify by the successor instead. The actual successor range includes $2^s$ and excludes $2^{s-1}$. These two endpoints have the same high $k-d$ bits, and both predecessor residues modulo $2^d$ are $2^d-1$. Substituting the endpoint in the count gives aligned prefix blocks of length $2^{s-(k-d)}$, each divisible by $2^d$. A crossing column contributes $2^{s-k}$ precisely when word bit $d+1$ is 1. This proves the bin count $2^{s-k}(\#1(w)+(s-k)/2)$, also when $s=k$. The substitution preserves the carry count at the width boundary. Widths below $k$ may cross more than one integer and belong to the literal seed.

After centering, the bin function is $2^{s-k}\sum_{i=1}^k(w_i-1/2)$. Over a dyadic period, the integral of $w_i-1/2$ from the left endpoint to $z$ equals $-2^{-i}\|2^{i-1}z\|$ after removing whole periods. Multiplying by $Q$ to recover the sum over bins gives the centered contribution $-2^{s-1}\mathcal T(z)$ on the grid. Summing widths $u+1$ through $r-1$ gives $\Delta(z)-2^{r-1}\mathcal T(z)$, including the empty sum when $r=u+1$. This identity also proves residual transport while changing the cutoff at fixed depth. Changing depth requires the new histogram.

**Final width.** At $T_{r-1}\le N<T_r$ put $L=2^{r-1}$ and write $N=T_{r-1}+rA+f$, with $0\le A<L$, $0\le f<r$, and $t=A/L$. For $0\le z<1$ the full integers run through $L,\ldots,L+A-1$.

- The leading column tests $n<2Lz$. Since $2Lz$ is integral on the grid, its centered contribution is exactly $L B(t,z)$.
- For $k\le d<r$, put $q=2^d$. The count with residue below $qz$ is uniform in each complete cycle. A residual prefix of a cycle of length $R=A\bmod q$ contributes $\min(R,qz)-Rz=qK(R/q,z)$. Here $R/q=\{2^{r-1-d}t\}$. Extending this sum to all $j\ge0$ adds at most $Q/4$ by $K\le1/4$, including the case of an empty range $k\le d<r$.
- For $1\le d<k$, write $qz=a+y$, with $a$ integral and $0\le y<1$. All residues below $a$ qualify. At residue $a$ the additional test is $n+1<2Ly$. The strict inequality uses the actual successor and excludes equality at the left edge of the dyadic bin labeled by $y$. The successor still has width $r$ since $A<L$. The passing $n$ form an initial segment of length $P$, differing from $L\min(t,(2y-1)_+)$ by at most 1. Each residue occurs in this segment within 1 of $P/q$. The below-$a$ test contributes $Aa/q$ within $q/4$, by the preceding cycle argument. Subtracting $Az$ therefore leaves $(L/q)B(t,y)$ with error at most $q/4+2$.

The $f$ last starts cost at most $f$ in either sign. They can read across the carry into width $r+1$. The omitted $B$ terms at $d\ge k$ vanish on the grid, and $\sum_{d=1}^{k-1}2^d<Q$ bounds the crossing errors. Together these give $|H_N-\Delta-LF(t,\cdot)|\le Q+3r+2$. At $z=1$ all three functions are zero. At $N=T_u$ or another complete-width endpoint the formula uses the *next* width with $A=f=0$. The final width also approaches its right endpoint via $A=L-1$ with the discarded fragment uniformly bounded. This includes the smallest allowed input $k=1,u=0$.

## The sign repair and the dyadic limits

The decomposition $B(t,y)=-t\|y\|+\mathbf 1_{y\ge 1/2}K(t,2y-1)$ gives the lower bound. For the upper bound use $B(t,y)\le0$ on $y\le1/2$. On $y\ge1/2$ its maximum in $t$ occurs at $t=2y-1$ and equals $(2y-1)(1-y)$. Thus $\|y\|-B(t,y)\ge h(y)$, where $h(y)=y$ up to $1/2$, and $h(y)=2(1-y)^2$ above $1/2$. Put $g(y)=2y(1-y)$. On the lower half, $h(y)+g(\{2y\})/2-g(y)=y(1-2y)$. On the upper half the difference is zero. Iterating gives

~~~math
\sum_{d\ge0}2^{-d}\bigl(\|\{2^dz\}\|-B(t,\{2^dz\})\bigr)\ge g(z).
~~~

Each $K(y,z)\le z(1-z)$, so the entire $K$ series is at most $g(z)$. This proves $F\le0$. The nonnegative $K$ terms also give $F\ge-(1+t)\mathcal T(z)$, with a strict inequality for $0<t,z<1$ because $K(t,z)>0$. Pairing consecutive terms of $\mathcal T$ uses $\|y\|+\|2y\|/2\le1/2$ to give $\mathcal T\le2/3$. At $z=1/3$ all distances in the series equal $1/3$, so the bound is attained. The separate lower bound $\mathcal T\ge g$ follows from the same iteration since $h\le\|\cdot\|$.

The $B$ term agrees at the two ends of its wrapped variable, including at $t=0,1$. The same is true of the $K$ term at its wrap. All the summands are continuous after the wrap and bounded by geometric series uniformly in $(t,z)$. Hence $F$ is continuous across dyadic cuts in either variable, with $F(0,z)=-\mathcal T(z)$ and $F(1,z)=-2\mathcal T(z)$. The branches meet after normalization by $1+t$.

For large $r$, take $k=\lfloor r/2\rfloor$ and $u=k-1$. The seed contributes $O(k2^k)$ in absolute value. Both this and $Q+3r+2$ are $o(L)$, uniformly in the cut. For $z$ between two grid points, monotonicity of $C_N$ bounds $H_N(z)$ between their centered values with error at most $N/Q$ on either side. After division by $L$, the added error is $O(r/Q)$ plus a uniform modulus of continuity of $F$ over mesh $1/Q$. Since $N/L=r(1+t)-2+(1+f)/L$ and $\log_2N=r+O(\log r)$, this proves uniform scaled convergence to $F(t,z)/(1+t)$ along every sequence with relative cut tending to $t$. Every $t$ occurs in this way, using $A=\lfloor Lt\rfloor$ for $t<1$ and $A=L-1$ for $t=1$. A fixed initialization depth leaves a nonvanishing mesh error. The same limiting profile holds for any fixed replacement of the initial $T_u$ digits with that exact successor tail, because only the first $T_u$ starts can differ and their centered counts differ by at most $T_u$.

**Both signs.** The positive star deviation is $\sup H_N/N$ and the negative star deviation is $-\inf H_N/N$. Their scaled profiles are respectively $0$ and $\Psi(t)=-\min_z F(t,z)/(1+t)$. For ordered intervals $[a,b)$ the signed excess is $H_N(b)-H_N(a)$. The positive and negative interval deviations both have scaled profile $\Psi(t)$, since intervals from a minimizing $z$ to 1 and from 0 to that $z$ attain the respective signs for $F$. Uniform endpoint control transfers to these extrema. Taking the maximum of the two signs gives star and extreme discrepancy respectively. The continuous function $\Psi$ equals $2/3$ at $t=0,1$. At an interior $t$ its interior minimizers have strict lower bound $F>-(1+t)\mathcal T$ and endpoint values are zero, hence $\Psi(t)<2/3$. At $z=1/2$, $F(t,1/2)=-(1+t)/2+\mathcal T(t)/2$ gives $\Psi(t)\ge1/6$. Thus the two discrepancies have the same limit set and sharp limsup $2/3$, and neither scaled discrepancy converges.

## Certificate and finite margin

On the grid the range of $H_N$ is at most $W+2(Q+3r+2)+(2/3)L(1+t)$, where $W$ bounds the seed residual range. For a nongrid interval an inner grid interval bounds its negative error and an outer one bounds its positive error, with length loss at most $2/Q$ in either direction. The inner interval may be empty. Since $N\ge(r-2)L(1+t)$, dividing and adding the mesh loss gives (3). At $r\ge3$ it decreases with $r$: the term with $W$ is decreasing, and $(Q+3r+2)/(r-2)=3+(Q+8)/(r-2)$ decreases before multiplication by $2^{-(r-1)}$. Thus the finite strict check at $r=65$ suffices for every $N\ge T_{64}$.

The literal width-15 histogram has $458753$ starts and fifteen actual lookahead digits. Its residual range is $W=2619399/32768$. The full literal width-16 histogram corroborates the transport identity. The width-32 and width-64 histograms use the analytic complete-width counts. The replay verifies that the coarse bound $W\le2^{40}$ leaves a strict margin $301609469246800585/11704459114768710500352$ below $1/94$ at $r=65$. For the ordinary generator the elementary estimate $W\le T_{15}+(2/3)2^{15}$ also suffices. Indeed the oscillation of $H_{T_{15}}$ is at most $T_{15}$ and that of the Takagi term is at most $(2/3)2^{15}$. Hence the measured histogram sharpens the envelope but is dispensable for the advertised cap for the usual constant.

A stored histogram and authenticated lookahead are adequate for the finite theorem once exact succession after the cutoff is established. Merely keeping the total or satisfying the coarse bound on a claimed residual cannot authenticate the seed. The checker transfers one count from the last bin to the first, keeping all counts nonnegative, the total correct and the coarse test passing. Comparison with the independently counted next cutoff rejects the corrupted histogram. A zero initial history with the genuine tail has at least $T_{64}-1$ starts in $[0,1/4)$ already at $T_{64}$, and at least that many at $2T_{64}$. Conversely, a continuation by zeros immediately after the seed and its actual lookahead preserves the certificate but puts at least $T_{64}-15$ zero shifts among the first $2T_{64}$. Both variants violate the claimed cap. The first drops the seed hypothesis and the second drops exact succession.

## Exact replay

The [independent checker](../../notes/phase89/Persistence/independent.py) uses direct substring windows, fixed-denominator integer series evaluation and exact rational margin comparisons. It checks all $k=1,\ldots,r$ and all $N\in[T_{r-1},T_r)$ through width 9, totaling 33,789 cutoff and depth pairs and 3,054,815 endpoint comparisons. For zero replacements of the seed at $u=k-1$ it checks the same domain through width 6, totaling 1,725 pairs and 32,031 comparisons. Each width exit is checked separately by exact residual transport and by evaluating $F(1,z)$. Ordered positive and negative grid interval deviations are cross-checked against all ordered pairs for $1\le N\le17$ at depth 3. The literal certificate comparison at depth 16 counts all starts through $T_{16}$ with lookahead. There is no literal digit enumeration past width 16. There is no random input or tolerance.

The output records three successor failures. It rejects absent lookahead, a same-length zero replacement at the carry $7\to8$ that changes the last two words from `111,110` to `110,100`, and the stale high bits of 5 at the step $5\to6$, changing `111` to `110`. The bound rejects equality at the cap, the first grid-sized $W$ beyond the cutoff, and a start one width early even with $W=0$. These controls exercise the stated sufficient condition. A failed margin test alone does not give a counterexample to the discrepancy cap.

On clean Hail scratch storage, Linux x86_64 with AMD Ryzen 7 7730U and CPython 3.14.4, the pinned replay and the independent replay each exited 0 and matched their frozen output byte for byte. An initial Windows archive used CRLF due to the local Git configuration and failed the byte comparison. The commands below use the pinned LF blob bytes. Hail wall times were 5.5 s and 5.9 s respectively.

In these commands `$stage` is a fresh local staging directory. Run them from the review checkout.

~~~powershell
git -c core.autocrlf=false archive --format=tar --output="$stage/pin.tar" 00a9c73e notes/phase89/Persistence/profile.py notes/phase89/Persistence/profile_expected.txt
tar -xf "$stage/pin.tar" -C $stage
ssh -o BatchMode=yes hail 'mktemp -d /tmp/phase89-sharp-verified.XXXXXXXX'
# Substitute the returned Hail directory for <scratch>.
scp -O -o BatchMode=yes "$stage/notes/phase89/Persistence/profile.py" "$stage/notes/phase89/Persistence/profile_expected.txt" notes/phase89/Persistence/independent.py notes/phase89/Persistence/independent_expected.txt 'hail:<scratch>/'
ssh -o BatchMode=yes hail 'set -eu; cd <scratch>; python3 -I -B profile.py > profile.out; cmp profile_expected.txt profile.out; python3 -I -B independent.py > independent.out; cmp independent_expected.txt independent.out'
~~~

SHA-256, unchanged across the successful replay:

| Artifact | Hash |
| --- | --- |
| Pinned `profile.py` | `f529ee2f96b36ceb3e4ef64da7bc705b08410661155a6d015aa154673f446c4a` |
| Pinned expected output and replay output | `e9daf77f3d749f42fbaaa5ba6ce270e7446bb6622ba413e677622c15ba93c1ff` |
| `independent.py` | `a4e5d7fa3a79ceb21850065b62c7ef795c6fee5d1c6071c66229317022d60cfa` |
| [Independent expected output](../../notes/phase89/Persistence/independent_expected.txt) and replay output | `bdccf13908dd71e0a0ec3367bc58f05e50e3c019ea26ed8893a650851a803b10` |

The sign repair and the complete-width identity are the mathematical inputs to the future and limiting claims. The historical priority remark, Lean and the site are outside this audit.
