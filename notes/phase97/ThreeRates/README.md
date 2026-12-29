# One real at three computational scales

**A1 · Paper proof.** There is a computable absolutely normal real $x\in(0,1)$ with the following limits at tolerance $1/2$. Each entry holds for all four scans on the same point and machine. The cost is the shortest program naming **any** failing base, divided by the observation horizon $N$.

| Allowed time, including output | Limiting bits per observation |
|---|---|
| Every $t$ with $t(N)/N\to\infty$ and eventually $t(N)\le 2^{\lfloor N^{1/3}\rfloor}$ | $a(1/2)$ |
| $2^N$ | $1/16$ |
| Unrestricted | 0, with bounded program length |

In natural order the first failing index $J$ satisfies $\ln J/N\to I(1/2)$. The first row even holds with $\liminf t(N)/N>a(1/2)$ in place of superlinearity. **A2** below extends it to $\log_2 t(N)=o(N)$, identifies the narrower range of the prefix estimate, and allows a choice of the middle rate when constructing the point.

## 1. Model and dependencies

At base $b\ge2$ use $y_i=\{b^ix\}$ for $0\le i<M$, terminating expansions and half-open intervals. Discrepancy is the supremum of the absolute difference between empirical mass and length, over initial intervals for star and all intervals for extreme. By half-open complementation extreme equals the supremum of **positive** excess over circular arcs. Failure means strictly greater than tolerance $e$, with equality passing. Instantaneous means $M=N$, persistent means some $M\ge N$ in the same base. Instantaneous star failure implies both instantaneous extreme and persistent star failure, each implying persistent extreme. All upper constructions serve the first and all lower bounds protect against the last.

Use the exact GF-696 deterministic plain machine $U(p,N)$. Only $N$ in binary is supplied, with separate read-only inputs, no state retained, oracle or advice. A program pays for every bit and may vary with $N$. It must halt with one canonical binary base, writing at most one bit per step. Prefix 0 copies an $L$-bit suffix in at most $L+2$ steps, costing $L+1$ bits. Prefix 1 compiles a fixed multitape machine with constant bit overhead and time $O((T+1)\log_2(T+2))$ on a $T$-step computation including input access. Write $C_x^t(N,e)$ for the minimum successful length by time $t(N)$, infinity if empty, and drop $t$ when unrestricted. An additional cap $B$ limits actual output bits. Write $F=J+1$ for the first base in the order $2,3,\ldots$ for the indicated scan. Put

~~~math
D(q\Vert p)=q\ln(q/p)+(1-q)\ln((1-q)/(1-p)),\qquad
I(e)=\inf_{0<p<1-e} D(p+e\Vert p),\qquad a(e)=I(e)/\ln 2 .
~~~

| Prior argument | Use and scope here |
|---|---|
| [GF-663 §§1–3](../../phase93/Frontier/README.md) | Sample formulas, continuity, strict convexity, certified rational enclosures of $I$, digit grid, polynomial equidistribution |
| [GF-664, finite tests](../../phase93/Effective/Selection.md) | Effective Lebesgue shell bound including the loss of observation zero |
| [GF-694 §3](../../phase96/Description/README.md) | Uniform unclocked search |
| [GF-696 §§1, 4, 6](../../phase96/Resources/README.md) | Machine, source, decoder and original finite exclusions |
| [Frozen A0 §§4–8](../../../reviews/phase97/A0-blind.md) | Earlier-input union, comparison with a separated schedule and affine interference estimate |

The proof uses GF-696's dense schedule throughout. A0's widely separated schedule can place its decoder beyond the requested clock. Its dyadic hull argument is replaced here by explicit endpoint tests. The construction selects a new point. No claim of priority or benchmark change is intended. Cross-model review is not independent human peer review.

## 2. The source and finite domination

For every integer $k\ge256$ use an independent uniform word $u_k$ of length $\ell_k=\lfloor k/16\rfloor$, read as an unsigned integer including initial zeros. Independently take a sequence of fair background bits. Set

~~~math
d_k=2^{\ell_k}+u_k,\qquad q_k=\lfloor k/2\rfloor+1,\qquad h_k=\lceil\log_2(4k)\rceil .
~~~

Force zeros at positions $jd_k+1,\ldots,jd_k+h_k$ for $1\le j\le q_k$, taking the union. Positions start at one after the binary point. Call the resulting binary sum $x$. Unbounded forced positions rule out a tail of ones even for exceptional sources. Thus a word of length $P\ge1$ corresponds to its usual half-open dyadic cell, including its left endpoint.

Put $m=1+\lfloor\log_2 P\rfloor$, $K=16m$. No index beyond $K$ can contribute since then $d_k\ge 2^m>P$. Our finite evaluation reads exactly $P+\sum_{256\le k\le K}\ell_k$ independent bits, allowing unused ones. Given these stride words let $W$ be the union of the forced positions clipped to $[1,P]$, $w=|W|$. Precisely $P-w$ independent fair bits survive. For a prescribed output word the conditional probability is zero if it conflicts with $W$, and $2^{w-P}$ otherwise, since exactly $2^w$ backgrounds realize it. In particular for every union $E$ of level-$P$ cells, conditionally on **any** such schedule and hence also unconditionally,

~~~math
\Pr(x\in E)\le 2^{H(P)}|E|,\qquad
H(P)=\sum_{256\le k\le K}q_k h_k
\le 256m^2(6+\lceil\log_2 m\rceil).
\tag{1}
~~~

Indeed $q_k\le K$ and $h_k\le2+\lceil\log_2 K\rceil$. Overlaps and truncation only lower $w$. This conditioning fixes schedule bits only. Conditioning on background bits later will have a separate price.

For $T_M=2^{\lfloor M^{1/3}\rfloor}$ use

~~~math
P_M=M(T_M+2)+M^2+20,\qquad \delta_M=2^{-M^2}.
\tag{2}
~~~

Since $P_M\le24M^2 T_M$, on $2^{3j}\le M<2^{3(j+1)}$ we have $m\le 2^{j+1}+6(j+1)+5\le2^{j+2}$ for $j\ge6$. Thus $H(P_M)/M\le4096(j+8)2^{-j}$, decreasing effectively to zero. More generally for rational $\alpha=u/v\in(0,1/2)$ use $T_M=2^{\lfloor M^\alpha\rfloor}$ (integer root of $M^u$). On $2^{vj}\le M<2^{v(j+1)}$ we have $m\le 2^{u(j+1)}+2v(j+1)+5\le2^{u(j+1)+1}$ once the linear term is at most the exponential, which persists by doubling. Substitution in (1) gives a linear polynomial in $j$ times $2^{-(v-2u)j}$ with computable coefficients.

## 3. Preventing short fast descriptions

We give the argument at any rational $0<e<1$, in particular $1/2$. For rational $0<r<a(e)$ choose rationals $0<e_0<d<e_1<e$ with $r\ln2<I(e_0)$. Such strict comparisons can be certified by dovetailing GF-663's enclosures. At length $M$ simulate **every** program of length at most $\lfloor rM\rfloor$ on **every** input $1\le N\le M$ through step $T_M$ inclusive, checking also time zero. Retain only valid halted outputs. The set, formed before sampling, has size at most

~~~math
M(2^{\lfloor rM\rfloor+1}-1)\le M2^{rM+1}.
\tag{3}
~~~

Each output has at most $T_M$ bits. The factor $M$ pays for all binary inputs, including earlier calls whose outputs need not recur at $M$. The program budget counts empty words and leading zeros. Encoding the input separately if desired would take $2(1+\lfloor\log_2 M\rfloor)+1$ bits or fewer by unary length followed by digits.

Let $z=2^{-P_M}\lfloor2^{P_M}x\rfloor$. For each output and $0\le i<M$, $b^i2^{-P_M}<\delta_M$. Computing residues at $z$ and sorting as $z_1\le\cdots\le z_M$, form

~~~math
A=\max_i(i/M-z_i),\qquad B=\max_i(z_i-(i-1)/M).
~~~

The right limit at the last tied observation and the value at the first give the two extrema of the initial-interval error, which decreases between jumps. Hence extreme is $A+B$, star is $\max(A,B)$. All comparisons at $z$ are rational, even for ties and zeros.

Forbid extreme discrepancy $>e_1$ at $z$ in any retained base. Moving samples by circular distance at most $\delta_M$ changes extreme by at most $2\delta_M$. Enlarge a positive witnessing arc at both ends by slightly more than $\delta_M$, or take the whole circle if necessary, then let the extra padding decrease to zero and reverse roles. Thus for $2\delta_M<\min(e-e_1,e_1-d)$ every true failure at $e$ is caught, and every point of a forbidden cell fails at $d$ for that base.

For Lebesgue measure take $g=b_0=\lceil4/(d-e_0)\rceil$, $k_b$ least positive with $b^{k_b}\ge b_0$. Rounding a witnessing arc out to the $g$-grid and covering it by intersecting base-$b^{k_b}$ digit cells costs at most $2/g+2/b_0$. Some residue class modulo $k_b$ has deviation $>e_0$ in independent digit blocks. By GF-663 §3, (1) there, the total **source** cost is at most

~~~math
2^{H(P_M)}g^2\left[
 M2^{rM+1}\exp(-MI(e_0))
 +\sum_{2\le b<b_0} k_b\exp(-2e_0^2\lfloor M/k_b\rfloor)
\right].
\tag{4}
~~~

Small bases are paid once each. Multiplying their weaker bound by the program count could destroy summability. For $M\ge 2\max k_b$ the floors are at least $M/(2k_b)$. Choose a positive rational below all the resulting decay rates including $I(e_0)-r\ln2$. Absorb the logarithm of the polynomial prefactor and $H(P_M)\ln2$ into half this margin times $M$ by §2. This yields an effective geometric tail, using $\exp(-c)\le(1+c)^{-1}$.

A program of length $\le rN$ finishing by $t(N)\le T_N$ and failing at any $M\ge N$ would appear in (3), since $T_N\le T_M$. Only the chosen envelope must increase. Avoidance from a row onset therefore protects even persistent extreme whenever $N$ is beyond it and the clock inequality holds **at that input**.

## 4. A short literal winner

For rational $s>a(e)$ take the first $Q=2^{\lfloor sM\rfloor}$ bases, from 2 through $Q+1$. Choose rationals $e<e_2<e_3<1$ and rational $S>1$ with $I(e_3)<\ln S<s\ln2$. Eventually $\lfloor sM\rfloor+2\le T_M$, so (2) gives the same precision for all these bases. This onset is effective by comparing the exponential and linear bounds on the blocks in §2. With $H_M'=\lceil S^M\rceil$, the shell $H_M'\le b<2H_M'$ is strictly inside the list once $H_M'>2$ and $4S^M<2^{sM-1}$, since $Q\ge2^{sM-1}$.

Forbid either of the following finite conditions at the left endpoint $z$.

* Some sample, including time zero, in some listed base is within circular distance $2\delta_M$ of zero.
* All listed bases pass instantaneous star at $e_2$.

The first condition implies distance at most $3\delta_M$ at the true point. Each map $x\mapsto\{b^ix\}$ preserves length, so this costs at most $6M2^{sM}\delta_M$ in Lebesgue measure. Off it, the samples move in the ordinary interval by at most $\delta_M$, so the same holds for the order statistics and for star. Once $\delta_M<\min(e_2-e,e_3-e_2)$, avoiding both conditions gives a true winner at $e$. If only the second occurs, every shell base passes at $e_3$ throughout that cell.

Here is the effective bound we use from [GF-664, steps 1–4](../../phase93/Effective/Selection.md). With their tolerance $e_3$ and shell parameter $S$, find rationals $p,\tau,u,A$ with

~~~math
0<p<1-e_3,\quad D(p+e_3\Vert p)<\ln S,\quad
p+e_3<\tau<1,\quad 0<u<p/3,\quad
v=p-3u/2,\quad D(\tau\Vert v)<\ln A<\ln S .
~~~

Use their stronger intermediate bound $D(\tau\Vert v)<(2D(p+e_3\Vert p)+\ln S)/3$ as well. Continuity gives strict slack. Put $\sigma=(\tau-p-e_3)/2$, choose dyadic $\eta<\min(\sigma/2,\sigma\exp(-(2\ln S+1)/\sigma))$ positive and set

~~~math
K_0=\lceil1/(u\eta)\rceil,\quad C=K_0^2(31+30K_0),\qquad
w=\frac{(1-\tau)v}{(1+\tau)(1-v)} .
~~~

Increase $L$ from $\max(3,2+\lceil1/\sigma\rceil,1+\lceil2/(1-\tau)\rceil)$ until $H_L'\ge2K_0+2$, $2S^2 L(A/S^2)^L\le w$ and $(1+1/L)^3 A/S<1$. These tests persist by the ratio bound. GF-664 uses $M-1$ positive times, bounding the passing weight by $S^{-2(M-1)}$ and giving a mean of at least $w A^{-M}/M$. Its second moment estimate gives Lebesgue cost at most $(4C/w)M^3(A/S)^M$ for the shell to pass. Thus the two exclusions together cost at most

~~~math
2^{H(P_M)}\left[6M2^{sM-M^2}+(4C/w)M^3(A/S)^M\right].
\tag{5}
~~~

The strict gap $\ln(S/A)>0$ and §2 again give a computable geometric tail. More explicitly, bound $M^j$ by $2^{j(n+1)}$ on $[2^n,2^{n+1})$, and absorb this linear logarithm plus the fixed log constants into any positive fraction of $2^n$ once the ratio is decreasing. The first term has $sM-M^2\le-M$ for $M\ge s+1$.

At $M=N$ a winner has length $\le\lfloor sN\rfloor+2$. Its literal costs at most $\lfloor sN\rfloor+3$ bits and $\lfloor sN\rfloor+4$ steps, hence takes $O_s(N)$ time. Existence of the right literal suffices. The timed program does no selection.

## 5. Keeping the original exclusions

Include the following GF-696 §4 events, with the same source as §2. We give their bounds to make clear what is retained when the selection changes. At each $M\ge256$ run the trials of (3) with cutoff $f(M)=\lfloor M/16\rfloor-\lceil\sqrt M\rceil$ (empty if negative) and time $2^N$ on input $N$. For each output write $L=\log_2 b$. The moderate versus long split at $L=M^{16}$ is an integer comparison with $2^{M^{16}}$.

**Moderate outputs.** For $L<M^{16}$ truncate to $P=M^{17}+10$. Sample motion is $<1/128$ on the circle. Round a failing arc out to mesh $1/64$, enlarge by $1/128$ at each end and test for truncated excess $>1/2-3/64$ on any such enlarged arc. Transfer to fair true samples by enlarging again, then cover by digit cells of radix $b^6$. This leaves deviation $>26/64$ in some class modulo six. The cost per base is at most

~~~math
6\cdot65^2\,2^{H(P)}\exp(-2(26/64)^2\lfloor M/6\rfloor).
~~~

Here $2(26/64)^2/6>(\ln2)/16$. For normality also test $2\le b\le M$ on the same truncation for positive grid arc excess $>8/G$, $G=\lceil M^{1/8}\rceil$. True excess $>12/G$ survives enlargement and rounding. Transfer back by $1/G$ each side and cover by radix $b^G$ cells at cost $\le2/G$, leaving $4/G$. Thus the total is at most

~~~math
M(G+1)^2 G\,2^{H(P)}\exp(-2(4/G)^2\lfloor M/G\rfloor).
~~~

Both bounds use the Bernoulli estimate $\exp(-2nz^2)$ for $n$ trials at deviation $z$, by $I(z)\ge2z^2$. The normality exponent has magnitude at least $2M^{5/8}$ eventually by $G\le2M^{1/8}$ and $\lfloor M/G\rfloor\ge M/(2G)$. On dyadic blocks $H(P)$ is bounded by a computable cubic in the block index by (1). This and the log prefactors are absorbed effectively by half the indicated margins, even after (3) with cutoff $f$ for the first bound. For a stretched exponential sum use dyadic blocks again, multiplying each block maximum by the block size. The resulting bounds decrease at least geometrically once the exponential in the block index dominates the polynomial.

**Long outputs.** For $M^{16}\le L\le2^M$ put $s_0=\lceil\log_2 M\rceil+4$, $n_i=\lfloor iL\rfloor$ (bit length of $b^i$ minus one). At $1\le i<M$ use the disjoint blocks $(n_i-s_0,n_i+s_0]$ of bit positions. Count time zero and each block touched by a forced position as automatic hits, in total $c$. For an untouched block and an arc of length $p$ count a possible hit if the closed dyadic cell through $n_i+s_0$, multiplied by $b^i$ modulo one, meets the closed arc. Rational interval intersection suffices, including across the cut. Forbid more than $Mp+M/2-2$ hits on any mesh-$1/M$ circular grid arc, counting automatic hits. Rounding out proves coverage.

Fix the schedule. Reveal the background in order, up to $n_i-s_0$ and then through the block. The parent after scaling has length $\ge2^{s_0}$ and each child length $\le2^{1-s_0}$. The child is uniform among equal subintervals. Successful children lie within one child length on each side of the periodic arc. A partial period costs at most $2^{-s_0}$ more, so conditional probability is at most $p+5\cdot2^{-s_0}\le p+1/M$. Earlier decisions are measurable at the parent. Iterating conditional moments at tilt $1/4$, with $\exp(1/4)-1<2/7$, gives the bound

~~~math
\exp\left(-\frac{Mp+M/2-2-c}{4}
+\frac27(M-c)(p+1/M)\right)
\le \exp(1)\max\{\exp(-M/8+c/4),\exp(-5M/56)\}.
\tag{6}
~~~

The right side uses the two endpoints in $p$. Actual orbit samples need no independence.

**Collisions.** A touch gives $jd_k\le M2^M+s_0$, hence $k,j\le32M$, $h_k\le s_0+3$. With $R=4s_0$ it follows that $|iL-jd_k|\le R$ and $d_k\ge(M^{16}-R)/(32M)\ge M^{14}$. One window meets at most one block, by the spacing of centers. Forbid, once per length over **all** bases, the existence of two distinct indices $k,k'$ in these bounds, $1\le i,i'<M$, $1\le j\le q_k$, $1\le j'\le q_{k'}$, with both strides at least $M^{14}$ and

~~~math
|i'j d_k-i j'd_{k'}|\le 2MR .
\tag{7}
~~~

Two touches from different indices for one base imply (7) by elimination. Conditioning on $d_k$ leaves at most $4MR+1$ possibilities for the other stride in a range of size $\ge M^{14}/2$ if it reaches that threshold. Thus the cost is at most $(32M)^6(4MR+1)2/M^{14}\le2^{36}M^{-6}$, using $R\le4M$. This cost is never multiplied by (3).

Off (7) there is no touch or a single touching index $k$. Then $c\le k/2+2$ in the latter case, and a touch for fixed $b,k$ costs at most $M(32M)(2R+1)2^{-\ell_k}$ by counting possible strides for each $i,j$. Integrate (6) over these schedules, using the unconditional touch bound on the restricted set. Up to constant factors the first endpoint costs

~~~math
2^{-k/16}\min(1,\exp(-(M-k)/8))\le2^{-M/16}.
~~~

For $k<M$ this uses $(\ln2)/16<1/8$. For $k\ge M$ the touch alone suffices. The other endpoint and no-touch case suffice directly. Summing over at most $(M+1)^2$ arcs, $32M$ indices and the trial set gives the GF-696 upper bound $2^{40}M^{10}2^{-\lceil\sqrt M\rceil}$ apart from (7). Grouping between consecutive squares gives a polynomial times $2^{-j}$ on the $j$th group, with successive ratio eventually below $3/4$ effectively. The collision tail uses the integral of $u^{-6}$.

## 6. One selection and its rates

List the normality and interference rows of §5 and all certified rational tests of §§3–4, including the rational exponents in §2. One may insert the A2 rows below in this **same list before selection**. Enumerate by dovetailing finite codes and strict certificates, never waiting on equality. Every requested admissible rational tuple appears and can be located by search. For row $i\ge1$ choose a computable onset $L_i$ beyond all its auxiliary thresholds with sum of probabilities for $M\ge L_i$ below $2^{-i-2}$. Each displayed estimate gives a computable tail, independently of the point to be chosen.

Each event is clopen in the source. For a truncated test use the bits of §2. For a long trial take the largest block endpoint needed and the same finite schedule cutoff as for that prefix, also including every schedule word tested by (7). A finite collection can therefore use precisely $P+\sum_{k=256}^{K'}\ell_k$ source bits with $P$ the largest background position read and $K'$ the maximum of the prefix and collision cutoffs, padding unused bits. No truth test on an infinite real is made.

Exhaust background and word bits in a fixed computable interleaving. For any prefix of $n$ source bits compute conditional sums to arbitrary accuracy. Finite terms follow by counting completions on the union of the prefix and required coordinates. For the rest, multiply the unconditional row and length tails by $2^n$, since $\Pr(E\mid v)\le\Pr(E)/\Pr(v)$ and $\Pr(v)=2^{-n}$. First cut off late rows using the geometric budgets, then approximate finitely many early rows. At the root the sum is below $1/2$. Each parent sum is the average of its two child sums. Dovetail strict upper comparisons and choose a child certified below $1/2$, left first on ties. This terminates at every step. Membership in any excluded event would eventually give a conditional term one. Thus the resulting source avoids all of them, and §2 computes the real. The shrinking normality tests give discrepancy tending to zero at every fixed base, hence all overlapping word frequencies by the corresponding radix intervals. In particular $x$ is irrational.

* **Fast and natural.** For any $r<a(e)<s$ as above, §§3–4 eventually give cost $>rN$ and a literal costing $\le sN+3$ when the respective time inequalities hold. For the natural lower bound take $0<r'<r$. Every base of length $\le r'N$ has a literal within the lower trial budget and time eventually. Hence $\log_2 F\ge r'N$ eventually, while §4 gives $\log_2 F\le sN+2$. Since $F/2\le J<F$, squeezing gives the stated natural law. If $\limsup t(N)/N<a(e)$ no program can even print a winner eventually.
* **Intermediate.** For every $r<1/16$ positive, $f(M)\ge rM$ for all sufficiently large $M$. Section 5 therefore gives $C_x^{2^N}(N,1/2)>rN$ including persistence. At $k=N$ the forced windows put times $1,\ldots,q_N$ for base $2^{d_N}$ in $[0,1/(4N))$, strictly by the infinite forced zeros. Their excess is at least $(\lfloor N/2\rfloor+1-1/4)/N>1/2$. The decoder prepends a one to the paid $\ell_N$ payload bits to form $d_N$, prints a one and decrements the counter once per printed zero. Its $O(N2^{N/16})$ work fits $2^N$ eventually even after simulation. Every schedule has this success, so later exclusions cannot spoil it.
* **Unrestricted.** A single program containing the enclosure algorithm for $x$ returns 2 at $N=1$ and otherwise dovetails over bases and precisions to certify all positive-time samples in $(0,1/N)$. For irrational $x$ the vector over varying bases is equidistributed by GF-663 §1, since each nonzero integer character has irrational leading coefficient. A strict box hit is eventually certified. Losing time zero still gives star discrepancy $\ge1-2/N$, sufficient for $N>2/(1-e)$. This proves bounded cost without any bound on search time.

The fast and natural conclusions extend from rational tolerances to all real $0<e<1$ by monotonicity and continuity of $I$. To keep the literal within a given clock use a slightly larger rational tolerance still below the available rate margin. At $1/2$, $a(1/2)\ge1/(2\ln2)>1/16$.

**Effectivity.** For rational tolerance and rational positive rate error the row onsets and natural bounds are computable by choosing strict inner brackets, then absorbing the fixed length and rounding losses. Lower and literal upper tests apply separately at each input meeting the indicated time bounds. A supplied onset for the envelope and a supplied eventual lower time margin give a computable two-sided onset. For the decoder use fixed compiler constants and an effective exponential comparison, or simulate the finitely many payloads at a specified input to check fit. The asymptotic bound guarantees an effective eventual comparison for a fixed implementation with fixed overhead constants. No numerical compiler constants are inferred from optimality. A bare asymptotic promise on arbitrary clocks supplies no uniform onset, even for computable clocks. A clock equal to $N^2$ except for zero at the step of first halt of a specified computation would otherwise bound halting times. No feasible complexity of the selected point or uniform onset over arbitrary real tolerances is asserted.

## 7. A2 · How far prefix domination goes

For any finite computable trial list at length $M$, take $B_M$ to be its largest actual output bit length, zero for an empty list. Formula (4) works with $P=M(B_M+2)+M^2+20$ if the count bound (3) holds. The clock used to obtain this list need not be $B_M$. For capped trials discard overlong words **whole**, including those from earlier inputs exceeding their own cap. For persistent success the maximum must cover all the retained earlier inputs. Arbitrary clocks or caps can inherit a bound by containment in a computable list. In particular it suffices for each desired slack to have an effective onset for
$H(P)\ln2/M$ below the corresponding positive margin. To absorb *arbitrarily small* margins by this argument one wants $H(P)=o(M)$. This holds precisely when

~~~math
\log_2(2+B_M)=o\left(\sqrt{M/\log_2 M}\right).
\tag{8}
~~~

Indeed $m=1+\lfloor\log_2 P\rfloor$ is comparable to $\log_2 M+\log_2(2+B_M)$, and $H(P)\sim64m^2\log_2 m$ by summing $q_k=k/2+O(1)$ and $h_k=\log_2 k+O(1)$ (the sum of $k\log_2 k$ follows by integral comparison). If $m$ is at least a positive multiple of $\sqrt{M/\log_2 M}$ along a subsequence then $\log_2 m\ge(\log_2 M)/3$ there eventually. The reverse implication follows by $\log_2 m\le\log_2 M$ eventually in the little-oh regime. For example $B_M=2^{\lfloor\sqrt M\rfloor}$ fails (8). This is a boundary for uniform transfer of exponentially small costs with vanishing rate loss.

**Actual loss.** Even after mixing over the stride words, the order and leading coefficient in this boundary are sharp. Let $X_P$ be the output prefix, $S_P$ the schedule read in §2, $\mathcal H$ Shannon entropy in bits. For $k\le16(m-4\lceil\log_2 m\rceil)$ all windows are fully visible eventually since $q_k d_k+h_k\le16m\,2^{m+1}/m^4+O(\log m)<2^{m-1}$. The omitted top indices cost $O(m\log^2 m)$ positions. Windows of one index are disjoint since $d_k\ge h_k$ for $k\ge256$. For two different indices $k<k'$ condition on $d_k$. A fixed pair of individual positions agrees for at most one $u_{k'}$, with probability $\le2^{-\ell_{k'}}$. The sum of expected pair overlaps is bounded independently of $P$ by

~~~math
\sum_{k'\ge256}q_{k'}h_{k'}2^{-\ell_{k'}}
                 \sum_{256\le k<k'} q_k h_k <\infty .
~~~

Counting the union by subtracting pair overlaps yields $\mathbb E w\ge H(P)-O(m\log^2 m)$. Since $\mathcal H(X_P\mid S_P)=P-\mathbb E w$ and $\mathcal H(S_P)=O(m^2)$, the chain rule and (1) imply

~~~math
H(P)-O(m^2)\le P-\mathcal H(X_P)
\le \log_2\max_v 2^P\Pr(X_P=v)\le H(P).
~~~

The middle inequality averages log likelihood ratios. Thus optimal uniform domination and Shannon loss both have the same leading term. This cannot decide how much distortion the **particular** failure sets incur. Sections 8–9 go further using their geometry.

## 8. A2 · Tuning the planted slope

Fix a rational planting tolerance $0<\beta<1$ and a computably prescribed $0<\rho<a(\beta)$. There is a computable absolutely normal point for these parameters, with the natural and unclocked laws of §6, and the following simultaneous properties for every real tolerance $0<e<1$ and all four scans.

1. For every clock with $\log_2 t(N)=o(N)$ and $\liminf t(N)/N>a(e)$ the limit is $a(e)$. More generally, under any clock eventually $\le2^{DN}$ for some positive integer $D$, the same limit holds with a cap $B$ satisfying $\log_2 B(N)=o(N)$ and $\liminf\min(t(N),B(N))/N>a(e)$.
2. For every clock with $\rho e/\beta<\liminf (\log_2 t(N))/N$ and finite $\limsup (\log_2 t(N))/N$, the uncapped limit is
   ~~~math
   \min\{a(e),\rho e/\beta\}.
   \tag{9}
   ~~~

In particular for $\beta=e=1/2$ the entire open interval $0<\rho<a(1/2)$ works at $2^N$, since evaluating the divergence at $p=1/4$ gives $I(1/2)\le(\ln 3)/2<\ln2$. Taking $\beta=1/2$ and $\rho=1/16$ uses the **exact** A1 source and retains all A1 rows, so these strengthenings can hold on its one point. In general choose the source anew for each prescribed slope. The two assertions quantify over clocks **after** selection and require no computability of those clocks.

**Source changes.** For rational $\rho$ take $\ell_k=\lfloor\rho k\rfloor$. For a general computable real use a rational approximation to $\rho k$ within $1/4$ and take its nonnegative floor, giving $|\ell_k-\rho k|\le2$. Exact floors are also computable for each fixed computable irrational by refinement, but a uniform equality test at integers is unnecessary. Fix rational $0<\rho_-<\rho$. Keep $d_k,h_k$ as before and put $q_k=\lfloor\beta k\rfloor+2$, except use the original $+1$ for $\beta=1/2$. Start sufficiently late that $q_k\le k-1$ and $2^{\ell_k}\ge h_k$, effectively by the strict margins. For the original pair keep 256. The decoder uses the whole payload as given, so no approximation algorithm for $\rho$ need run on its clock.

For precision $P$, $K=\lceil(m+2)/\rho_-\rceil$ suffices since a visible stride has $\ell_k<m$. Replace (1) by $H(P)\le K^2(2+\lceil\log_2 K\rceil)$. This preserves (8) with constants depending on the parameters, since the sum through this $K$ is of order $m^2\log m$. Keep the normality rows, §§3–4 with the adjusted bound, and add the following rows. The old $1/16$ lower exclusions are needed only for the original pair.

**Upper bound in (9).** For rational $e$ take $k=\lceil(eN+c_0)/\beta\rceil$ with integer $c_0>1+\beta/(4e)$. Eventually $q_k<N$, and $q_k\ge eN+c_0$ while $N2^{-h_k}\le N/(4k)\le\beta/(4e)$. The same decoder gives a strict star failure with $\rho eN/\beta+O(1)$ bits and at most $2^{\rho eN/\beta+O(\log N)}$ steps, by the fixed simulation cost. The natural literal supplies the other upper bound. The payload is existential and fully charged.

**Why change the lower estimate.** The old six-class moderate bound at tolerance $1/2$ directly gives strict exponential slack only for $\rho<2(26/64)^2/(6\ln2)$, and (6) has endpoint rates $1/8$ and $5/56$ in nats. Simply substituting a larger slope in that calculation fails. Instead fix rational $e$, integer $D\ge1$ and rational $0<r<\min(a(e),\rho e/\beta)$. At $M$ take the trials (3) with time $2^{DM}$ on every input. For $L<M^{16}$ use the endpoint grid (4) with $P=M(M^{16}+2)+M^2+20$, the same $g,b_0,k_b$ chosen there for $e,r$, and the new $H$. The distortion is bounded by a computable cubic in $1+\log_2 M$. This pays every $r<a(e)$, even when $r$ is close to that endpoint.

**Long outputs and collisions.** Keep $s_0,R,n_i$ and the possible-hit rules, testing now for $>M(p+e)-2$ hits. Put $A_D=\lceil(D+4)/\rho_-\rceil+2$. Since $jd_k\le M2^{DM}+s_0$, a touch implies $\rho_- k-2\le DM+\log_2 M+1$, hence $k,j\le A_D M$ for $M\ge256$. Also $h_k\le s_0+\lceil\log_2 A_D\rceil$. Take $M\ge\max(256,2A_D)$, so the touch error is at most $s_0+h_k+1\le R$, and $(M^{16}-R)/(A_D M)\ge M^{14}$. A window still meets at most one block. With these bounds the analog of (7) costs at most

~~~math
(A_D M)^6(4MR+1)2/M^{14}\le34 A_D^6 M^{-6}.
~~~

As before this is one exclusion per length for this row. Outside it there is at most one touching index, with $c\le\beta k+3$ including zero. For a fixed output its probability of touching index $k$ is at most

~~~math
M(A_D M)(2R+1)2^{-\ell_k}\le36 A_D M^3\,2^{-\rho k}.
\tag{10}
~~~

These are unconditional charges. The moment estimate below is conditional on the entire schedule, so integrating over the schedules with that touch is legitimate.

## 9. The interference estimate and the larger fast regime

We prove the tilt step of [A0 §7](../../../reviews/phase97/A0-blind.md) with a short argument for small arcs. For $0<p<1-e$ write $\Lambda=\ln(1-p+p\exp\lambda)$. There is a $\lambda>0$ such that

~~~math
A=\lambda(p+e)-\Lambda\ge I(e),\qquad
B=\lambda p-(1-e)\Lambda\ge0 .
\tag{11}
~~~

When $p\ge(1-e)/2$, use the Bernoulli tilt $\lambda=\ln((p+e)(1-p)/(p(1-p-e)))$. Then $A=D(p+e\Vert p)$ and $B=g(p)-g(1-p-e)$ for $g(u)=u\ln(1+e/u)$, increasing by $\ln(1+v)>v/(1+v)$ for $v>0$. Otherwise $B$ is strictly concave in $\lambda$, starts at zero with slope $pe>0$ and tends to $-\infty$. Use its positive root. Write $z=p\lambda/(1-e)=\Lambda$, $w=\lambda-z>z$ and $E(u)=(\exp u-1)/u$. The root identity gives

~~~math
\frac1{1-e}=\frac{E(z+w)}{E(z)}
\le\frac{E(2w)}{E(w)}=\frac{\exp w+1}{2}.
~~~

Indeed $E(u)=\int_0^1\exp(tu)\,dt$ is log convex by Cauchy–Schwarz, so the ratio for a fixed increment increases. Thus $A=ew\ge e\ln((1+e)/(1-e))$, the divergence at $(1-e)/2$, proving (11).

For rational loss $\xi>0$ use strict $A>I(e)-\xi$, $B>-\xi$. At $p=0$ a large finite tilt works, and at $p=1-e$ the limits are $-\ln(1-e)>I(e)$ and $-(1-e)\ln(1-e)>0$. Continuity and compactness give finitely many positive rational tilts covering $[0,1-e]$ and a small right neighborhood. Effectively enumerate rational subdivisions through $1-e+\delta<1$ with rational $\delta>0$ and a tilt per subinterval. Certify both strict inequalities by interval arithmetic with the logarithm and exponential enclosures of GF-664. Uniform continuity on a finite subcover with slack ensures termination. Let $V$ be the largest chosen tilt. For $2/M\le\delta$ the remaining larger arcs cannot meet the strict hit threshold.

If $c\le eM$, the conditional moment argument of §5 gives, for $\gamma=c/M$,

~~~math
\lambda(p+e-\gamma)-(1-\gamma)\Lambda
=(1-\gamma/e)A+(\gamma/e)B\ge(1-\gamma/e)I(e)-\xi .
~~~

Replacing $p$ by $p+1/M$ in the log moment costs at most $(\exp V-1)/M$ by the derivative bound, and the two rounding hits cost at most $2V$ in the exponent. If $c>eM$ use probability one. In either case the bound is

~~~math
\exp\left(2V+\exp V+\xi M-I(e)(M-c/e)_+\right)
~~~

where $u_+=\max(u,0)$. Substituting $c\le\beta k+3$ costs at most $3I(e)/e$ extra in the exponent. No touch uses $k=0$. Combining with (10), the decay before the $\xi M$ loss is at least

~~~math
\rho k\ln2 + I(e)(M-\beta k/e)_+
\ \ge\ M\min\{I(e),(\rho e/\beta)\ln2\}.
\tag{12}
~~~

This is linear between $0$ and $eM/\beta$ and increasing thereafter. It charges both earlier windows with a residual shortage and later windows whose touch alone suffices. In particular it covers indices on either side of $M$ without assuming the witnessing length equals the program input.

For explicit tails multiply $\exp(2V+\exp V+3I(e)/e)$ by
$(M+1)^2(1+36 A_D^2 M^4)M2^{rM+1}$ and by the exponential of $\xi M$ minus the right side of (12). This bounds the whole noncollision union. Choose $\xi$ less than half the strict gap above $r\ln2$ by certified search. Section 3's geometric absorption applies. All indices for (7) and the block tests are bounded as in §8, so these are valid rows for §6.

**Subexponential output.** For any rational $r<a(e)$ repeat the same trials with the additional restriction of at most $2^{\lfloor\theta M\rfloor}$ output bits. Take rational $\theta>0$ so small that

~~~math
I(e)\left(1-\frac{\beta\theta}{e\rho_-}\right)>r\ln2 .
~~~

A touch now has $\rho_- k\le\theta M+\log_2 M+3$. Even ignoring the price (10), the conditional exponent off (7) is at least $M I(e)(1-\beta\theta/(e\rho_-))$ minus $\xi M$ and at most
$I(e)(\beta(\log_2 M+3)/\rho_-+3)/e+2V+\exp V$
in further losses. This gives an effective summable bound by choosing $\xi$ inside the new margin. The moderate estimate is unchanged. Enumerate these rows for all certified rational parameters and all integers $D$. At large $N$, an output of subexponential bit length fits this restriction at **every** $M\ge N$, and a time $\le2^{DN}$ fits the simulation. This proves the lower bound of §8(1), including a cap much smaller than the time. Literals fit under the stated lower margins. The uncapped subexponential clock supplies its own bit cap. This argument crosses (8) without claiming smaller uniform prefix loss.

Finally squeeze real tolerances between rationals as in §6, preserving all strict clock margins. For (9) the lower bound uses an integer $D$ above the eventual exponent and the upper bound uses a rational tolerance just above $e$ with its decoder still in time. The computable-onset qualifications of §6 apply with the parameter approximations, strict comparison certificates and supplied envelope onsets. In particular no effective convergence modulus for arbitrary subexponential clocks is presumed.

**Limits of these conclusions.** Strict convexity of $I$ with $I(0)=0$ makes $a(e)/e$ strictly increasing from zero, so (9) has the A0 crossover at the unique solution of $a(e)/e=\rho/\beta$ below $\beta$. At the clock $2^N$ the decoder proof requires $\rho e/\beta<1$. For $\rho e/\beta>1$ its output alone is too long, and equality leaves no guaranteed simulation margin. For the original slope the condition holds at every $e<1$. At $e=\beta$, for clocks eventually bounded by $2^{DN}$, an exponential cap $2^{\lfloor\theta N\rfloor}$ with $0<\theta<\rho$ permits the lower estimate
$a(\beta)-(\theta/\rho)(a(\beta)-\rho)$
for the liminf. To obtain it, also include before selection the capped rows at $e=\beta$ for all rational $0<\theta<\rho$, all integers $D\ge1$ and all positive rational $r$ strictly below this estimate. Retain (10) in these rows. A touching index has $k\le(\theta M+\log_2 M+3)/\rho$ by the bit cap and $\ell_k\ge\rho k-2$. This upper bound is below $M$ eventually. On this interval the left side of (12) in bits decreases with $k$, giving at least the displayed rate times $M$ minus $(a(\beta)-\rho)(\log_2 M+3)/\rho$. Absorb this logarithmic loss and the same polynomial prefactors into the strict slack as above. For real $\theta$ approach from above by rational caps. The literal upper rate is $a(\beta)$ with adequate time. The gap is open here. At $\rho\ge a(\beta)$ a strict intermediate rate $\rho$ is impossible under $2^N$ on a point with this natural law, by the literal. Varying $\rho$ varies the construction. No staircase of several prescribed intermediate slopes at one fixed tolerance on one point follows.

## 10. Finite Lean 4 interface for Package I

The following are finite targets, with no claim of formalization here.

* **Prefix count.** For $W\subseteq\mathrm{Fin}\ P$ and $v:\mathrm{Fin}\ P\to\mathrm{Bool}$ define $Z_W(v)$ by clearing $W$. The preimage of one word $u$ has cardinal zero if $u$ has a one in $W$, otherwise $2^{|W|}$ by restriction to the freely chosen bits on $W$. For a finite set $E$ of words, sum the disjoint fibers to obtain
  ~~~math
  |\{v:Z_W(v)\in E\}|\le 2^{|W|}|E|.
  ~~~
  For $W$ varying over a finite schedule type of size $S$ with $|W|\le H$, summing gives $\le S\,2^H|E|$ successful pairs. The inequality $|W|\le H$ for clipped windows follows by finite union subadditivity. This avoids real measures.
* **Persistent trial union.** Given a deterministic bounded evaluator returning an optional base, take the image of inputs $1,\ldots,M$ times the disjoint sum of binary words of lengths $0,\ldots,h$, deleting absent results. Its cardinal is at most $M(2^{h+1}-1)$, by image cardinality and the finite geometric sum. Assume a halt by step $u$ persists in the evaluator at all larger step bounds. For nondecreasing cutoffs $h_N$ and envelopes $T_N$, any success at $N\le M$ with length $\le h_N$ and time $\le T_N$ whose base fails at $M$ produces a failing element of that image with $h=h_M$ and budget $T_M$. The actual clock need only satisfy $t(N)\le T_N$ at the starting input. In a finite source space where each large-base event has cardinal $\le A$ and the entire small-base union cardinal $\le B$, the union therefore costs $\le B+M(2^{h+1}-1)A$.
* **Underpowered clock.** If every successful base has binary length at least $L$ and writing a word of length $l$ takes at least $l$ steps, then $\min(t(N),B(N))<L$ makes the feasible set empty, even without a program bound. Conversely a successful word of length $L\le B(N)$ is feasible for $t(N)\ge L+2$ with cost $\le L+1$ under the literal rule. No conclusion in the two-step gap follows from these premises.

## 11. Replay and scope

**Finite certificate.** [verify.py](verify.py) uses only integers and exact fractions. From this directory run

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Compare stdout as raw bytes with [expected.txt](expected.txt), requiring exit zero and empty stderr. Supplying the transcript as the sole argument also checks it before emission. A changed byte must raise a ValueError. Inputs include cube boundaries and the dyadic block constant in §2, an exhaustive 11-bit model of clipping and overlap, actual stride indices 256 and 257, 1,152 dyadic transfer tests including 24 crossings of zero, a strict star witness using time zero, and a toy trace on $x=1/8$ where base 2 passes extreme by equality at four observations and fails at five. The decoder control uses a 65,537-bit output. The collision test checks a specified tuple of (7) at zero distance, at equality and just outside. These are finite checks of counts, precision, strictness and rejection behavior. They neither simulate the universal search nor certify the asymptotic theorems.

Source base `d8263adede3df7d7203f610787075dc098829c12`. The result is a paper deduction from the stated inputs, with no new Lean or external theorem dependency.
