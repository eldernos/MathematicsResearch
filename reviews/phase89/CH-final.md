# Phase 89 final review of the signed profile and effective deadlines

**Proved as written.** The corrected binary Champernowne proof gives the sharp scaled limsup 2/3 for both discrepancies and the strict cap 1/94 at every cutoff from the certified seed, including for an arbitrary initial string with the stated residual bound and exact successor tail. All seven change deadlines hold at every integer cut $s\ge40$, and the spaced-window argument gives the stated, fully numerical deficit at every cutoff $N\ge40$.

I audited [dispatch C and H](../../docs/phase89-dispatch.md) at base `9b2926f9dcf140910a3b87afb645e753aa612f86`, tree `cc1fcf965835f5eb03547804f3d36c3deeb78f3a`. The [profile](../../notes/phase89/Persistence/Profile.md) blob is `04f0742bf7520a9fba9d47eaf2a9c05c0ed57c7e`. The [deadlines](../../notes/phase89/Applications/Deadlines.md) blob is `452b0cc9eec328e6097992640c6d443cd5bfdba0`. I recomputed the main implications from their definitions and checked the earlier objections in [Profile](Profile.md) and [Sharp](Sharp.md). This is an independent agent audit, not independent human peer review. The main verdict concerns paper proofs. The replay verifies finite claims.

## C. Signed profile and arbitrary history

**Telescoping passed.** The earlier counterexample $B(1/2,3/4)=1/8$ is valid. Write $S(y)=\{2y\}$ and $g(y)=2y(1-y)$. For $y\le1/2$, $\|y\|-B(t,y)=(1+t)y\ge y$, and $g(y)-g(S(y))/2=2y^2$. For $y\ge1/2$, the maximum of $B(t,y)$ over $t$ is $(2y-1)(1-y)$, by its two linear slopes on either side of $t=2y-1$. Then $\|y\|-B(t,y)\ge2(1-y)^2=g(y)-g(S(y))/2$. These comparisons include $y=1/2$ and the wrapped endpoints. Summing through $d=m$ with weights $2^{-d}$ gives a lower bound $g(z)-2^{-m-1}g(\{2^{m+1}z\})$ for the combined cost, using $g(\{z\})=g(z)$ also at $z=1$. The remainder vanishes. The nonnegative $K$ series is bounded above by $\sum_{j\ge0}2^{-j}z(1-z)=g(z)$. This proves $F(t,z)\le0$ on the entire square.

**Attribution and limiting profile passed.** In [GF-564, Theorem A and §2](../../notes/phase65/w1-x-wildcard-opus.md), the parameter is the integer containing digit $N+1$, divided by $2^{r-1}$. With the present $A$ and $f$, this is $(L+A)/L=1+t$, also when $f>0$. The earlier kernel $g$ is $-\|y\|$ in base two, its $G_{1+t}$ is $B(t,\cdot)$, and its $\psi_{\{(1+t)2^j\}}(z)$ is $K(\{2^jt\},z)$. Thus $F(t,z)=\Phi_{2,1+t}(z)$ exactly, including the continuous extension to $t=1$. The earlier normalized oscillation divides by $1+t$. The sign proof identifies this oscillation with the negative minimum and yields the same leading value for star discrepancy. Since $B(t,y)\ge-t\|y\|$, the lower bound $F\ge-(1+t)T$ follows. Pairing consecutive Takagi summands gives $T\le2/3$ with equality at $1/3$. At the completed-width ends $F(0,z)=-T(z)$ and $F(1,z)=-2T(z)$. For $0<t<1$, $K(t,z)>0$ at any interior minimizing endpoint, so the normalized oscillation is strictly smaller than 2/3. At $z=1/2$ the $K$ series is $T(t)/2$ and the leading value is at least $1/6$. The uniform asymptotic follows by taking $k=\lfloor r/2\rfloor$, since the residual divided by $L$ is $O(k2^k/L)$, the grid error divided by $L$ tends to zero, and monotonicity between endpoints costs at most $N/(LQ)$ plus the modulus of continuity of $F$. All relative cuts, including the limiting cut at 1, occur. The mesh-free bound for the fully specified number also follows from GF-564's $2r^2+6r$ error and $N\ge(r-2)L(1+t)$ for $r\ge3$.

**Signed count and transport passed.** For width $s\ge k$, each uniform inside column contributes $2^{s-k-1}$ to a given word and the leading column contributes $2^{s-k}$ exactly for a leading 1. At crossing depth $d<k$, count successor prefixes on $[2^{s-1}+1,2^s]$. The endpoint substitution $2^s\mapsto2^{s-1}$ keeps the high $k-d$ bits and all-one predecessor residue. Each aligned prefix block has length divisible by $2^d$, giving $2^{s-k}$ precisely when word bit $d+1$ is 1. After centering, each bit integrates to $-2^{-i-1}\|2^iz\|$ for bit index $i$ starting at zero. Multiplying the sum of the integrals by $2^s$ gives $-2^{s-1}T(z)$ on the grid. Summing complete widths gives $H_{T_{r-1}}(z)=\Delta(z)-LT(z)$, including an empty sum.

In the current width, the leading threshold $2Lz$ is integral, and depths $k\le d<r$ yield the exact residue-cycle terms $2^d K(\{A/2^d\},z)$. The omitted sweep tail is at most $Q/2$, also at $r=k$. At depth $d<k$ the eligible successors still have width $r$, since the last counted whole integer is at most $2L-2$. Rounding the successor threshold changes the eligible initial length by at most one. Selecting a residue class incurs at most one further count, and the below-threshold residue excess is at most $2^d/4$. This gives the state-dependent $B$ term with error at most $2^d/4+2$. The final $f$ starts cost at most $f\le r-1$, including when a start crosses the next-width carry. The total fits $Q+3r+2$.

**Every later cutoff passed.** The residual's oscillation enters additively, with twice the uniform pointwise error and profile range at most $(2/3)L(1+t)$. Inner and outer grid brackets add at most $2/Q$ after normalization, including for an empty inner interval. With $W\ge0$, the second term of (3) decreases for $r\ge3$, by writing $(Q+3r+2)/(r-2)=3+(Q+8)/(r-2)$ before including the geometric factor. At $k=16$, $u=64$, $r=65$, inserting $W=2^{40}$ gives a strict margin of $301609469246800585/11704459114768710500352$ below $1/94$. The literal width-15 residual has range $2619399/32768$, and the complete-width identity transports it to width 64 for the ordinary expansion. The elementary width-15 estimate also suffices for that expansion.

For an arbitrary initial string of length $T_u$, the histogram must count starts with the actual $k-1$ lookahead digits. Every start at or after $T_u$ then uses only the consecutive-integer tail, so the finite theorem applies with that string's own measured residual. A zero replacement at $N_0=T_{64}$ gives at least $N_0-1$ starts in $[0,1/4)$ and therefore $D_{N_0}\ge3/4-1/N_0$ and $D_{2N_0}\ge1/4-1/(2N_0)$. Both cutoffs violate a cap inferred from the tail alone. For any fixed replacement, discrepancies differ from the ordinary ones by at most $T_u/N$ because at most $T_u$ starts can change. The scaled asymptotic survives such a replacement.

## H. Effective bounds for the seven unchanged inputs

**Integer separation passed.** A homogeneous block at positions $s+1,\ldots,Q(s)$ lies within $2^{-Q(s)}$ of the lower or upper dyadic endpoint $p/2^s$. Write $q=2^s$. In each of the four integral arguments, $U=Ax+C$ or $U=A\pi^2+C$ with $0<U<1/(2q^d)$, where $d=1$ or $2$ respectively. Hence $A\ne0$. If the cleared integer at $p/q$ is nonzero, the weighted approximation error is at least $1/q^d-U>1/(2q^d)$. If the integer vanishes, the weighted error is exactly $U$. These arguments apply to written fractions with even numerators.

For a positive integer $m$, $\log L_m=\sum_{p^j\le m}\log p$. Rosser and Schoenfeld bound this by $1.03883m$. Bounding the exponential at $2.07766$ by its degree-20 Taylor sum plus the geometric upper bound for the remaining terms gives $e^{2.07766}<7.99$. This proves both $L_{2n}<7.99^n$ and $L_n^2<8^n$. The three powers used for smallness satisfy $(3/5)^2<1/2$, $(799/800)^{800}<e^{-1}<1/2$, and $(4/5)^4<1/2$. [Rosser–Schoenfeld, Theorem 12, (3.35)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8)

| Number | Exponent choice and strict separation | Deadline $Q(s)$ |
| --- | --- | --- |
| $\ln 2$ | $n=2(s+3)$, $|\ln 2-p/q|>2^{-10n-5}$ | $20(s+3)+5$ |
| $\ln 3$ | $j=400(s+3)$, $|\ln 3-p/q|>2^{-34j-5}$ | $13600(s+3)+5$ |
| $\pi$ | $n=4(2s+5)$, $|\pi-p/q|>2^{-12n-6}$ | $48(2s+5)+6$ |
| $\arctan(1/2)$ | $n=800(s+3)$, $|\arctan(1/2)-p/q|>2^{-15n-6}$ | $12000(s+3)+6$ |
| $e$ | GF-469 gives $|e-p/q|>1/(2q^2)$ for $s\ge40$ | $2s+1$ |
| $\sqrt2$ | Nonzero square norm gives $|\sqrt2-p/q|>1/(4q^2)$ | $2s+2$ |
| $\varphi$ | Nonzero quadratic norm gives $|\varphi-p/q|>1/(4q^2)$ | $2s+2$ |

**Real logarithm integrals passed.** In $Y=a+1-t-a/t$, any Laurent coefficient of $t^{-h}$ in an integer polynomial in $Y$ is divisible by $a^h$, because each contributing product uses at least $h$ negative-power factors. Integration uses denominators at most the degree, and the endpoint power cancels by that divisibility. For $a=2$, $Y\le3-2\sqrt2<1/5$, its coefficient norm is 6, and $L_n<3^n$, giving $U<(3/5)^n$ and $|A|<32^n$. On $[17/16,9/8]$, $Y\ge7/144>1/32$ and the integral of $dt/t$ exceeds $1/32$, giving $U>2^{-5n-5}$. For $a=3$, $Y<27/50$. The maximum of $Y-2Y^2$ is $1/8$, and the negative part has size at most $(27/50)(2\cdot27/50-1)<1/8$. Here the degree is $4j$, the coefficient norm of $Y-2Y^2$ is at most $8+2\cdot8^2=136$, and $7.99\cdot136<2^{11}$. Hence $U<2(799/800)^{2j}$ and $|A|<2^{22j}$. On the same subinterval $1/32<Y<1/4$, so $Y(1-2Y)>1/64$ and $U>2^{-12j-5}$. The chosen exponents give $U<1/(2q)$ for both rows. The lower bounds for $U$ also lie below $1/(2q)$, so each lower bound applies in both branches of the integer test.

**Circle integral passed.** Since $x+y\ge2\sqrt{xy}$, the powered ratio is at most $u^2(1-u)/(1+u)$ with $u=\sqrt{xy}$. Differentiation gives the interior maximum at the root of $u^2+u-1=0$. It lies between $61/100$ and $62/100$, and the ratio is below $(62/100)^2(39/161)<1/10$. On $[1/4,1/2]^2$, both $x(1-x)$ and $y(1-y)$ are at least $3/16$, giving the lower integral bound $(9/256)^n/16$. For fixed $y<1$, the $n$th derivative of $(1-xy)^{-1}$ is $n!y^n/(1-xy)^{n+1}$, and all boundary terms vanish since $x^n(1-x)^n$ has order $n$ at each end. This gives the stated signed polynomial over the original integrable kernel. Termwise integration of one monomial gives $\sum_{h\ge1}1/((h+i)(h+j))$. Off the diagonal, partial fractions give a sum of terms with denominators $k|i-j|$ for $1\le k\le n$. On the diagonal the rational remainder after $\zeta(2)$ has denominators $k^2$, $k\le n$. Thus $6L_n^2$ clears the rational terms and puts an integer coefficient on $\pi^2$. The coefficient norms are at most $8^n$ and $2^n$ because $\binom{n+i}{i}\le4^n$. This gives $|A|\le128^n$. The kernel has integral $\zeta(2)=\pi^2/6<2$. [Kernel formula in Glasser, eq. (1)](https://mathphys.uva.es/files/2021/12/Beukers.pdf#page=2)

Now $6(9/256)^n/16>2^{-5n-2}$, and $U<12(4/5)^n<12\cdot2^{-(2s+5)}<1/(2q^2)$. The integer test gives $|\pi^2-(p/q)^2|>2^{-12n-2}$. If $|\pi-p/q|<1$, then $|\pi+p/q|<9<16$, so division proves the claimed deadline. The other values of $p/q$ satisfy it directly.

**Angle integral passed.** On the arc joining $2-i$ to $2+i$, $Y(z)=z+5/z-4$ is real and ranges from zero to $2\sqrt5-4\in(1/4,1/2)$. The maximum of $Y(1-2Y)$ is $1/8$, and it is at least $3/32$ between $Y=1/8$ and $Y=1/4$. The parameter derivative is bounded by $2\sqrt5<5$, giving length at least $1/40$ on the positive half of the arc. The measure of that half is $\arctan(1/2)<1/2$. The paired Laurent terms have coefficients $a_{-h}=5^ha_h$ and endpoints exchanged by $5/z$. Upon dividing the integrated difference by $2i$, the pair contributes $2a_h\operatorname{Im}((2+i)^h)/h$ and the constant term contributes $a_0\arctan(1/2)$. Thus $L_{2n}$ suffices and the coefficient norm bound $210^n$ gives $|A|\le1680^n<2^{11n}$. With the chosen $n$, $2^{-4n-6}<(3/32)^n/40\le U<(799/800)^n/2<1/(2q)$. This proves the angle row with the real principal branch used in [Phase 88, §4](../../phase88/Radices/Angles.md#4-an-explicit-gaussian-integral-for-arctan12).

**The three remaining rows passed.** [GF-469's sharp dyadic approximation section](../../notes/phase51/w1-de-classical-labs-astra.md) gives the strict $e$ separation for all written dyadic numerators except at $s=5$, outside this range. For either quadratic $x$, if $|p/q-x|<1$, its distance from the conjugate $x'$ is less than $1+|x-x'|<4$. The product $q^2(p/q-x)(p/q-x')$ is a nonzero integer, proving the strict separation. This argument covers both parity choices even away from the two immediate endpoints. The cases $|p/q-x|\ge1$ satisfy the bound directly.

**Finite initialization and all-cutoff transfer passed.** The first 40 phases have sorted truncations known to 24 places from the 64 certified fractional digits. Each sorted true phase is between its representative and that representative plus $2^{-24}$. The positive and negative star terms move in opposite directions, so their sum, the extreme discrepancy, changes by at most $2^{-24}$. The upper endpoints in the [seed output](../../notes/phase89/Applications/expected.txt) therefore give the stated $A_{40}$ values. A change at digits $i,i+1$ has displacement at least $1/4$ at shift $i-1$. A window counted by $Q(s_j)\le N$ places that shift in $[s_j,Q(s_j)-2]$. The first preceding $K$-window starts at or after 40, the last ends within the suffix, and consecutive hits are separated by at least $K+2$. The [finite spacing theorem](../../notes/phase88/Discrepancy/Lean.md) gives the minimum with $1/(8\cdot2^K)$ and $\lfloor K/2\rfloor$. Adding the signed initial and suffix excesses on the same interval gives the claimed bound, with zero suffix mass at $N=40$. For $Q(s)=as+c$, the condition on window $j$ is equivalently

~~~math
a^{j+1}((a-1)(40+K)+c+K)\le (a-1)N+c+aK.
~~~

This gives an integer-only count $J$ including equality. At $K=\lfloor(\log_2N)/2\rfloor$, $J$ grows on the log scale, and the length term grows at least on the square-root scale. The resulting extra deficit mass grows on the squared-log scale and the resulting normalized lower bound tends to zero.

## Proposed clarifications

- In the profile sign proof, write the finite telescoping remainder and include $y=1/2$ explicitly. In the arbitrary-history example, give the discrepancy inequality at the doubled cutoff. Both are immediate from the existing proof.
- In the deadline note, specify integer $s\ge40$, show the three elementary power comparisons, and state that each lower bound for $U$ is below the integer-test threshold. For the last three rows, cite GF-469's strict approximation inequality directly and include the two-factor norm bound for all written dyadic approximants. These are explanatory additions. The deadline constants and onset check as stated.

## Hail replay

I archived the four pinned Python sources and their fixtures using `git -c core.autocrlf=false archive` at the exact base, copied the archive by SCP to a fresh Hail scratch directory, and ran the following comparisons there with CPython 3.14.4. All eight runs exited zero and matched their fixtures byte for byte.

~~~sh
set -eu
for mode in plain optimized; do
    opt=
    if [ "$mode" = optimized ]; then opt=-O; fi
    for row in Persistence/profile:profile_expected \
               Persistence/independent:independent_expected \
               Applications/deadlines:deadlines_expected \
               Applications/checker:expected; do
        source=${row%:*}
        fixture=${row#*:}
        directory=${source%/*}
        name=${source##*/}
        python3 -I -B $opt "notes/phase89/$source.py" > "$name.$mode.out"
        cmp "notes/phase89/$directory/$fixture.txt" "$name.$mode.out"
    done
done
~~~

| Output | SHA-256 in both modes |
| --- | --- |
| Profile | `e9daf77f3d749f42fbaaa5ba6ce270e7446bb6622ba413e677622c15ba93c1ff` |
| Independent profile | `bdccf13908dd71e0a0ec3367bc58f05e50e3c019ea26ed8893a650851a803b10` |
| Deadlines | `4763aa72d432c07c66ed5343aac705049b1aa54d94d2155d5d90faf8cbf24e6b` |
| Histories | `d877aea9ef12b78808c044b69b3344a0098debc3c97edc831166e3fffe8cfde3` |

The finite replays exercise the carry and certificate controls, the strict cap margin, the small integral coefficients, the initial enclosures and schedule boundaries. In particular, the first guaranteed windows at $K=2$ end at 905, 612005, 4278, 540006, 85, 86 and 86 in the order of the table. The infinite conclusions follow from the signed counting, integral and spacing arguments above.

On Hail, `python3 -B scripts/portal.py check` exited 1 on both the archived base and the base with this review added. The diagnostics were identical. Twelve Phase 89 Lean modules lack phase assignments, the generated proof-dependency map is stale, and the check reports eight registry warnings.
