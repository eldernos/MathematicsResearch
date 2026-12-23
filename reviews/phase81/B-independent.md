# Phase 81 · Independent reconstruction of Package B

**Verdict — Conditional on (H_A).** Fix a nonempty compact real set $C$ of upper box dimension zero, adjoining zero. For the law below, almost surely one partition works simultaneously for every integer $b\ge2$, $h\ne0$, $H\ge1$ and distinct labels $u,v$. With $W_i=U(D_i)$ the claim is

$$
\lim_{T\to\infty}\ \sup_{\substack{y\in C,\ c\in\{-H,\ldots,H\}^{\mathbb N}\\c_u\ne c_v}}
\left|\frac1T\sum_{0\le n<T} e\left(hb^n\left(y+\sum_i c_iW_i\right)\right)\right|=0.
$$

Here $h,H$ are integers, labels start at zero and $e(t)=\exp(2\pi it)$. Every bounded nonconstant integer pattern, including each proper nonempty union, can therefore be chosen after the partition. The first missing input in this review is cancellation on the **chosen moving block**. No independence of positions inside a permutation is needed.

Wave 1, reconstructed from [the packet](../../docs/phase81-blocks.md) at commit `9586cc2cfc0c619e49bd2ea11aaceac77a1eb75a`, tree `0076eecae3c80de586a741cadef2c5a9de17d09a`, before seeing any builder output. Both matched before edits. This is an independent AI derivation of the proposed implications. Cross-model review is not independent human peer review.

| Obligation in the packet | Verdict | Decisive point |
|---|---|---|
| Schedule, partition, cost (§§ One schedule, Cost and scope) | Paper proof | Deterministic for every outcome. Each class is infinite and uniformly sublinear in count. |
| Sampling, conditional expectation (lines 77–94) | Paper proof | Average back over the injections. A fixed remaining subset can be hostile. |
| Active labels, concentration (lines 95–109) | Paper proof for sufficiently late shells | The schedule is eventual. The literal every-shell label bound can fail. |
| Binary unions at zero and with all prescribed shifts | Conditional | Only differences $\pm1$ needed in (H_A). |
| Signed bounded patterns, each integer base, and simultaneous absolute normality | Conditional | For each $H$ use finitely many differences. Intersect over countably many parameters. |
| Finite distinct class tuples | Conditional | Zero padding and the multidimensional Weyl criterion. |
| Supremum over all proper unions without an early witness | Refuted | At zero the supremum of the modulus is one at every finite horizon. |
| Normality of $\ln 2$, all classes at log-star cost | Open | Neither follows. |

## 1. The deterministic law and its cost

Write $a_m=2/(m3^m)$ on positive odd indices and $U(E)=\sum_{m\in E}a_m$. Integrating $2/(1-t^2)$ from zero to $1/3$ gives $U(\mathcal O)=\ln 2$. Absolute convergence justifies every regrouping below, since the absolute weighted sum is at most $H\ln 2$.

At shell $r\ge1$ put $N=3^r$. Choose nets in $C$ of radius $3^{-4N}$ with log cardinalities $H_r=o(N)$ by the dimension assumption. One may use

$$
K_r=\max\left(3,\left\lfloor\inf_{j\ge r}
\min\left(\frac j4,\sqrt{\frac{3^j}{H_j+j+1}}\right)\right\rfloor\right).
$$

Both entries diverge, so the tail infimum diverges monotonically. Using $j=r$ gives eventually $K=K_r\le r/4$ and $K(H_r+\log N+1)/N=o(1)$. The argument works for any such nondecreasing schedule tending to infinity.

Use $w=w_r=\max(1,\lfloor K/3\rfloor)$. There are exactly $N$ odd slots $N,N+2,\ldots,3N-2$. In order, put independent uniform permutations of $[0,w)$ on successive full blocks of $w$ slots. On the last $t=N\bmod w$ slots put $0,\ldots,t-1$ in order. Put 1 in class zero. This covers each odd integer once. For each fixed label $i$, every sufficiently late shell has $w>i$ and contains a full block. Once widths fit, all newly admitted labels appear by the end of the first block, including at a jump. A pair is usable in **each** full block as soon as $w>\max(u,v)$.

A prefix of $p$ slots of shell $j$ gives any class at most $\lceil p/w_j\rceil$ terms, including a cut in the remainder. For $N\le X<3N$ use $p=\lfloor(X-N)/2\rfloor+1$ in the last shell. With $q=\lfloor r/2\rfloor\ge1$ the indices below $3^q$ cost at most $3^q$, and the later prefixes cost at most $(X+1)/(2w_q)+r$. Thus

$$
\sup_i d_{D_i}(X)\ll\sqrt X+X/w_q+r=o(X).
$$

This holds also for A. For any fixed label, the previous complete shell eventually gives at least $\lfloor 3^{r-1}/w_{r-1}\rfloor\gg X/\log X$. Births through $X$ number at most $w_r=O(\log X)$. Consequently the fixed-length windows of [Phase 78 §4](../../notes/phase78/Partitions/README.md#42-the-theorem) can serve only $O_k(\log J)$ cuts among the first $J$ since each needs a different birth below $kJ+O_k(1)$. The LS-21 positive run-density condition fails. The same birth count rules out all-thin counts by Phase 78 Lemma 3.1.

For the [Phase 80 §3.2–3.3 inputs](../../notes/phase80/Costs/README.md#32-the-rapid-decay-set-c_gamma), $H_r=O(\sqrt N)$ permits $\max(3,\lfloor r/4\rfloor)$, giving $O(X/\log X)$ uniformly. For the **fixed** grouped image with $H_r\asymp N/L(4N)$, $L$ the binary log-star, take $K_r=\max(3,\lfloor F(L(4N))\rfloor)$ where $F(t)=t/g(t)$ is nondecreasing and divergent, $g$ positive nondecreasing and divergent. Then $K_r=o(L(4N))$, hence the entropy condition holds and $K_r\le r/4$ eventually since $L(4N)=O(\log r)$. For large $r$, $4\cdot3^q\le X\le 2^{4\cdot3^q}$, so the log-stars differ by at most one. Monotonicity of $g$ gives $F(t-1)\ge(1-1/t)F(t)$. The cost is $O(Xg(L(X))/L(X))$.

In fact the entropy condition forces $w_{r-1}=o(L(X))$ here by the same one-step comparison, so each fixed class costs $\omega(X/L(X))$. No statement transfers automatically to an image rebuilt using the outcome.

Compared with [Phase 76 §§2–3](../../notes/phase76/Results.md#2-theorem-1-one-partition-for-all-unions-and-all-bounded-patterns), this exchanges the dense residual class of LS-15 for sublinear counts throughout, losing its log-star guarantee on positive labels. LS-16 keeps thinness for finite forms. B seeks all bounded patterns and all radices for one prescribed compact background family. An arbitrary countable list need not lie in such a compact set. B permutes the whole shell and never assumes a selector disjoint from an existing residual layout ([Phase 80 §5.3](../../notes/phase80/Costs/README.md#53-disjointness-pushes-selectors-into-the-marks)).

## 2. Exact interface with A

Fix $b,h$ and $x=n\log_3 b\in[N,3N)$. Let $B=2\lfloor(x-r)/2\rfloor$, $\theta=x-r-B\in[0,2)$, $\ell_n=B-2K$ and $u_n=B+K$. For late shells,

$$
u_n\le x-r+K<3N,\qquad
b^n\sum_{m>u_n}a_m\le\frac{3^{x-u_n}}{u_n+1}=O(3^{-K}).
$$

The sum is over odds, majorized by all integer indices. Here $3^{x-u_n}=N3^{\theta-K}$ and $u_n+1\gg N$. The character error is uniform $O_{h,H}(3^{-K})$.

Keep only cuts with $\ell_n+1\ge N$ and $u_n<3N-2t$ (the first remainder slot when $t>0$). Failures lie within $O(r+K+w+1)$ of a shell endpoint in $x$, costing $O_b(r+K+1)$ even for a prefix. The $K$ consecutive odd slots $B-(2i+1)$, $0\le i<K$, start strictly after $\ell_n$. Skipping at most $w-1$ slots reaches a block start and $K\ge2w-1$ leaves room to finish. Choose the earliest such complete block $J_n$ before any permutation. Its exponent interval $I_n$ is consecutive in reverse order.

**(H_A)** For this schedule, these good observations and this deterministic choice, for every required fixed $b,h$ and nonzero integer $d$,

$$
\sum_{n\ {\rm good}}\left|M_n(d)\right|=o(N),\qquad
M_n(d)=\frac1w\sum_{m\in J_n}e(hd\,b^n a_m).
$$

The sum is in one observation shell. It suffices to prove this for $d=1$ at all nonzero frequencies by replacing $h$ by $hd$. If A supplies the linearized form, $3^{x-m}=3N\,3^\theta9^i$ gives $6hd\,9^i3^\theta/(x/N)$ in the character. The mean error is $O_{h,d}((r+K)9^K/(Nw))=o(1)$ by $m,x\gg N$ and $9^K\le\sqrt N$. No full-window mean or mean without absolute values suffices by itself. For example, two equal runs of opposite signs have zero total and unit modulus on either run.

The remaining A obligation is the shell cancellation above. A bound $O_{b,h,d}(NK^{3/2})$ for the shell sum of squared unnormalized sums on **each fixed interval**, uniform in both endpoints, suffices. Rounding to $J+1$ grid points costs $O(1/J+1/K)$ per normalized mean, allowing empty intervals. Bounding the squared maximum by the sum over $O(J^2)$ intervals and using Cauchy–Schwarz costs $O_b(JK^{-1/4})$ in the normalized shell average for fixed $h,d$. Send $r$ to infinity first, then $J$. I leave the fixed-interval mesh proof to A.

## 3. Sampling and the two levels of exposure

For $w\ge2$, unit complex numbers $z_j$, $\mu=w^{-1}\sum_j z_j$ and a uniform $s$-subset $S$ of positions, $1\le s\le w$, each position occurs with probability $s/w$. Each ordered pair of different positions occurs with probability $s(s-1)/(w(w-1))$ by symmetry and counting the $s(s-1)$ ordered pairs present. The diagonal contributes $s$ before normalization. The full off-diagonal sum is $w^2|\mu|^2-w$. Therefore

$$
\mathbb E\left|\frac1s\sum_{j\in S}z_j\right|^2
=\frac{s+\frac{s(s-1)}{w(w-1)}(w^2|\mu|^2-w)}{s^2}
=|\mu|^2+\frac{w-s}{s(w-1)}(1-|\mu|^2).
$$

At $s=w$ this is $|\mu|^2$. At $s=2$ it is $(w|\mu|^2+w-2)/(2(w-1))$, including $w=2$. At $s=1$ it is one. Repeated phases still have separate positions.

Fix a deterministic coefficient restriction and net point. Let $Z_n$ be the exponential in the claim truncated to indices $\le u_n$. Let $\mathcal F_t$ reveal the entire permutation of every block starting at or before $t$. A block crossing the lower cut is already known. A block crossing the upper cut contributes only a prefix, measurable in $\mathcal F_{u_n}$. The distinguished permutation is independent of $\mathcal F_{\ell_n}$. One can further reveal **all other blocks** in a field $\mathcal G$ containing $\mathcal F_{\ell_n}$, leaving precisely this permutation uniform.

Choose a modal coefficient $a$ among labels below $w$, breaking ties by the least label realizing a mode. Write $A_a$ for its $f$ labels and choose the least label $u^*$ outside $A_a$. This requires a nonconstant restriction, guaranteed eventually by the pair. Put $s=f+1$, $d=c_{u^*}-a\ne0$, $z_m=e(hd\,b^n a_m)$. Neither selection uses random positions. Enlarge $\mathcal G$ to $\mathcal E$ by the **labelled assignments** outside $A_a\cup\{u^*\}$ in this block. Every injection leaves $s!$ equally likely completions, with $(s-1)!$ for each possible position of $u^*$. Before this exposure each $S$ has $(w-s)!\,s!$ permutations. Thus $S$ is uniform given $\mathcal G$.

On each exposure atom the conditional mean is $P_{\mathcal E}s^{-1}\sum_{m\in S}z_m$, where $P_{\mathcal E}$ contains all outside phases and $e(hb^n a\sum_{m\in S}a_m)$. Its modulus is one even though it may depend on $S$. Average the **complex** expression back, then bound

$$
|\mathbb E(Z_n\mid\mathcal G)|
\le \mathbb E(|s^{-1}\sum_{m\in S}z_m|\mid\mathcal G)
\le\sqrt{|M_n(d)|^2+\frac{w-s}{s(w-1)}(1-|M_n(d)|^2)}
\le |M_n(d)|+\sqrt{(2H+1)/w}.
$$

The last step uses $f\ge w/(2H+1)$. Taking the tower down to $\mathcal F_{\ell_n}$ preserves this deterministic bound. The auxiliary exposure is discarded and never enters the next observation's history.

* A single exceptional label gives $s=w$ and exactly $|M_n(d)|$ for the block. If all coefficients differ then $s=2$. The error can be large at small widths. Negative differences conjugate the phase and equal coefficients cause no quotient by repeated values.
* For a hostile fixed subset take four labels of each of $0,1,-1$ in that order and six phases of each sign. Here $H=1$, $s=5$, $\mu=0$. A possible $S$ has five plus signs and mean one, exceeding $\sqrt{3/12}$. This tests the finite lemma, without assuming these phases occur in the Taylor series.
* Choosing the tied mode by the coefficient at the first **position** when three coefficients are distinct forces the first slot into $S$. Choosing the exceptional label from the outcome can similarly reveal its position. Determinism as a function of the permutation is insufficient. Fix the test first.

## 4. Paying for labels and every prefix

Since $u_n<3N$ eventually, even revealing whole blocks through the cut cannot reach the next shell. Blocks restart at boundaries. Earlier widths satisfy $w_j\le w_r$ even across jumps, every remainder label is below its own width, and label zero at 1 always fits. Thus no label $\ge w$ enters the truncated variable or its conditional expectation. No condition on the next width is required.

**Finite exception.** With $K_1=5$, $K_r=\max(6,\lfloor r/4\rfloor)$ thereafter and $C=\{0\}$, take $b=3,n=8$. Then $B=6,u_n=11$ reaches both slots $9,11$ of the next shell's first block, including label $1=w_1$. This is a discarded cut. Charge finitely many initial shells separately. Without monotonicity, earlier larger widths would also require a different charge.

The conditional drift on any good prefix is bounded in modulus by

$$
\sum_{1\le |d|\le2H}\sum_{n\ {\rm good}}|M_n(d)|
+O_b(N)\sqrt{(2H+1)/w}=o(N)
$$

under (H_A), for each fixed stratum once its pair has entered. The finite sum dominates changing differences. In fact this shell estimate is uniform over every restriction already nonconstant on $[0,w_r)$. A witness at the last shell alone need not have been present on earlier shells contributing to the same global prefix. For constant restrictions the block factor is deterministic of modulus one and this argument stops.

For concentration, use $D_n=Z_n-\mathbb E(Z_n\mid\mathcal F_{\ell_n})$ on good starts and zero elsewhere. Work within a shell, in each residue class modulo $Q=8K$. If the preceding observation is in the same shell, $B_n-B_{n-Q}\ge Q\log_3 b-2\ge 3K$ for large $K$ since $\log_3 2>1/2$. Hence $u_{n-Q}\le\ell_n$. Start each progression with the trivial field, then use $\mathcal F_{u_n}$ at successive times. The tower property gives martingale differences even at omitted starts. No independence between progressions is used.

There are $O_b(N/K)$ terms per progression. For either signed real or imaginary component $V$, $|V|\le2$ and its conditional mean is zero. Convexity on $[-2,2]$ gives conditional exponential moment at most $\cosh(2\lambda)\le e^{2\lambda^2}$. Iteration and Markov at $\lambda=t/(4m)$ give $\exp(-t^2/(8m))$ for the upper tail at $t$ after $m>0$ steps. A shell prefix above $\varepsilon N$ in modulus requires some signed component of a progression prefix above $\varepsilon N/(2Q)$. Charging signs, progressions, all prefixes, the net and every deterministic restriction gives failure probability at most

$$
O_b(NK)\exp\left(H_r+w\log(2H+1)-c_b\varepsilon^2N/K\right).
$$

This bound for **centered** sums even allows constant restrictions. The ratio of the pattern charge to $N/K$ is $O_H(K^2/N)=O_H(r^2/3^r)=o(1)$. The net and log prefactor are also $o(N/K)$ by schedule. For fixed $\varepsilon>0$ the resulting bound is summable since $N/K\gg 3^r/r$. No concentration assertion here depends on (H_A).

The probability of any failure beyond shell $R$ is at most the tail of that convergent sum. Intersect the resulting full-measure events over integer parameters and positive rational tolerances. For arbitrary $y$ the net error per character is at most $2\pi|h|3^{3N}3^{-4N}$. Restoring tails and omitted starts now costs $o(N)$ on every prefix. Once the drift estimate is applied, completed shells plus the final partial shell give $o(T)$ by geometric summation, since the last scale is $O_b(T)$ and any fixed initial segment costs $O(1)$. There is no normalization by the length of a very short shell prefix.

Only now evaluate the bounds at a restriction selected using the outcome. This is a pathwise statement, requiring no measurability of a rule choosing an infinite pattern. A pair arbitrarily far out affects onset, never the late-shell proof for that pair. The limits are uniform over $y,c$ within each fixed $(b,h,H,u,v)$, with no common rate over unbounded parameters. If (H_A) is available only for a particular base, this proof gives only that base directly.

## 5. Diagonal, joint tests and coupling

For nonempty proper $S$ the indicator has a witness and so does its complement. Their unshifted sums are $V_S$ and $\ln 2-V_S$ by absolute convergence. Both are covered, also with any prescribed $y$ added separately. Neither the empty nor full union has a witness.

At fixed $T$ and $y=0$, take a singleton class $i$ born after $M$. Then $W_i\le3^{-M}$ and the $T$-term average differs from one by at most $2\pi|h|b^T3^{-M}$. Such classes exist for arbitrarily large $M$. This proves the supremum-one assertion. The complementary pattern agrees with all ones through any desired finite label range by taking $i$ sufficiently large. Its average differs from that for $\ln 2$ by the same bound. Uniform cancellation over these complements alone for every $h$ would imply normality of $\ln 2$ in that base. This transfers phases, without claiming digit agreement. It is also wrong to vary the background set after seeing the outcome, for instance to include $-W_i$.

**Joint test.** Fix distinct labels $i_1,\ldots,i_k$, $k\ge1$, and any nonzero vector $p\in\mathbb Z^k$. Put $c_{i_j}=p_j$ and zero elsewhere. An unused label supplies a zero and some selected label has nonzero coefficient. With $y=0,h=1$ the claimed limit kills the character $p$ of $(b^nW_{i_j})_j$. All such tests hold on the same event. The [multidimensional Weyl criterion, MAGIC010 Lecture 2, §2.3, Theorem 2.2, p. 5](https://personalpages.manchester.ac.uk/staff/charles.walkden/magic/lecture02.pdf#page=5) applies to precisely this sequence of real vectors modulo one. The cited proof refers back to dimension one.

For completeness, character convergence gives integration against Haar measure for trigonometric polynomials. Convolving a continuous periodic function with the product of $k$ kernels $m^{-1}|\sum_{j=0}^{m-1} e(jt)|^2$ approximates it uniformly. Each factor has integral one and mass $O_\delta(1/m)$ outside distance $\delta$ of zero by the geometric sum. Uniform continuity handles the remaining cube. Continuous upper and lower ramps in arbitrarily small boundary strips then give box frequencies. Half-open base-$b$ word boxes with terminating expansions thus give joint frequencies, including the scalar normality implication used above. Repeating a label fails the difference test. Exhaustive groups such as a union and its complement lose zero padding for the all-ones vector, exactly the [Phase 76 §6.3](../../notes/phase76/Results.md#63-joint-distribution) exception.

**Coupling.** Take A's selector $D$ from label zero of every full block. Those positions are independent uniform draws. For $t_r=3^r\bmod w_r$ put

$$
R=\{1\}\cup\{3^{r+1}-2t_r:t_r>0\},\qquad
D_0=D\sqcup R,\qquad W_0=U(D)+\Delta,\quad \Delta=U(R).
$$

There is one extra position per nonempty remainder, always its first, and $a_1=2/3$. The count difference is $O(r+1)$ through shell $r$. No rationality or normality preservation under adding the possibly infinite correction is assumed. Exactly $y-U(D)=(y+\Delta)-W_0$. For a frozen schedule one can test $C\cup(C+\Delta)$ with log net overhead at most $\log 2$ and pattern $-1$ at zero, zero elsewhere. Alternatively A uses the same concentration argument directly with no pattern charge and distinguished mean $M_n(-1)$, independently of B's sampling lemma.

**Wave 2 check.** Match A's interval and endpoint convention to §2, and require its bound for all the needed differences. Check the return from $\mathcal E$ before any martingale step, finite restrictions before adaptive choices, and the distinction between uniform centered sums and drift requiring a witness. No conclusion about the diagonal follows from taking limits of individually normal sums.

## 6. Hail receipt · Finite certificate

Used `ssh -o BatchMode=yes hail` with a private Python `TemporaryDirectory` under `/tmp`. Hail, Python 3.14.4. Ran `python3 -B check.py` and `python3 -B -O check.py`, both exit 0 with identical output. Cleanup verified after context exit. The checker uses fourth roots of unity encoded by integer exponents modulo four, exact fractions and integer comparisons. It contains no floating point phase tests and makes no inference about (H_A).

~~~text
moments 30944 294128
patterns permutations fibers 1074 553548 27228
layouts prefixes 6075 109350
cuts good separated 165030 161646 155240
scale endpoints jumps remainders 1956 40 441
controls OK
~~~

The first test covers every fourth-root vector of widths 2–6 and every positive subset size. The second checks all nonconstant ternary signed coefficient vectors at those widths, all permutations, and every exposure fiber, comparing the full phase histogram with the factored one. Artificial two-shell tests use reversed full blocks, all widths $1\le w\le6$, $w\le W\le7$, and both slot counts 1–15. The cut tests use enlarged windows to exercise alignment at small scales, separately from the actual rapid-decay schedule at $12\le r\le500$. The latter tests four shell endpoint floors per scale. These are finite controls only.

<details>
<summary>Standalone check.py for both runs</summary>

~~~python
from itertools import combinations, permutations, product
from math import comb, factorial
from collections import Counter
from fractions import Fraction as F

def check(ok):
    if not ok:
        raise ValueError("failed check")

def norm(exps):
    c = Counter(t % 4 for t in exps)
    return (c[0]-c[2])**2 + (c[1]-c[3])**2

def rhs(z, s):
    w = len(z)
    m = F(norm(z), w*w)
    return m + F(w-s, s*(w-1))*(1-m)

cases = subsets = 0
for w in range(2, 7):
    for z in product(range(4), repeat=w):
        for s in range(1, w+1):
            v = sum(norm(t) for t in combinations(z, s))
            check(F(v, s*s*comb(w,s)) == rhs(z,s))
            cases += 1
            subsets += comb(w,s)
print("moments", cases, subsets)

patterns = perms = fibers = 0
for w in range(2, 7):
    for c in product((-1,0,1), repeat=w):
        if len(set(c)) == 1:
            continue
        a = max(c, key=c.count)
        j = next(k for k in range(w) if c[k] != a)
        d, s = c[j]-a, c.count(a)+1
        out = [k for k in range(w) if c[k] != a and k != j]
        z = [d*t for t in range(w)]
        counts, phases, sizes = Counter(), Counter(), Counter()
        for p in permutations(range(w)):  # label -> slot
            key = tuple(p[k] for k in out)
            counts[key,p[j]] += 1
            phases[key,sum(v*t for v,t in zip(c,p)) % 4] += 1
            sizes[key] += 1
            perms += 1
        sets, total = Counter(), 0
        for key,n in sizes.items():
            S = tuple(sorted(set(range(w))-set(key)))
            sets[S] += n
            check(n == factorial(s))
            check(all(counts[key,t] == factorial(s-1) for t in S))
            shift = a*sum(S) + sum(c[k]*t for k,t in zip(out,key))
            v = Counter((shift+z[t]) % 4 for t in S)
            check(all(phases[key,k] == factorial(s-1)*v[k] for k in range(4)))
            total += n*norm(z[t] for t in S)
            fibers += 1
        check(len(sets) == comb(w,s) and len(set(sets.values())) == 1)
        check(F(total,factorial(w)*s*s) == rhs(z,s))
        patterns += 1
print("patterns permutations fibers", patterns, perms, fibers)

# All pairs of small successive widths, including jumps.
prefixes = layouts = 0
for w in range(1,7):
    for W in range(w,8):
        for n in range(1,16):
            for m in range(1,16):
                labels, A, extra = [0], set(), {1}
                for size,width in ((n,w),(m,W)):
                    q,t = divmod(size,width)
                    start = len(labels)
                    for k in range(q):
                        A.add(len(labels)+width)
                        labels.extend(reversed(range(width)))
                    if t:
                        extra.add(len(labels)+1)
                    labels.extend(range(t))
                    check(max(labels) < width)
                    if q:
                        check(set(labels[start:start+width]) == set(range(width)))
                    for l in range(size+1):
                        p = start+l
                        check(max(Counter(labels[start:p]).values(), default=0)
                              <= (l+width-1)//width)
                        check({i for i in range(1,p+1) if labels[i-1]==0}
                              == {i for i in A|extra if i<=p})
                        prefixes += 1
                layouts += 1
print("layouts prefixes", layouts, prefixes)

# floor(log_3(b**n)) by exact integer comparison
cuts = good = separated = 0
for b in (2,3,5,9,10):
    t, power, mark = 0, 1, 1
    log = []
    while t < 3**8:
        log.append(t)
        power *= b
        while 3*mark <= power:
            t,mark = t+1,3*mark
    for r in range(4,8):
        N = 3**r
        for K in (3,6,9,12,15,18):  # enlarged windows
            w = K//3
            end = N+2*(N//w)*w
            for n,x in enumerate(log):
                if not N <= x < 3*N:
                    continue
                B = 2*((x-r)//2)
                lo,hi = B-2*K,B+K
                cuts += 1
                if n>=8*K and log[n-8*K]>=N:
                    check(2*((log[n-8*K]-r)//2)+K <= lo)
                    separated += 1
                if lo+1 < N or hi>=end:
                    continue
                first = N+2*w*((lo-N)//(2*w)+1)
                check(lo < first and first+2*(w-1) < B and hi<3*N)
                good += 1
print("cuts good separated", cuts, good, separated)

scale = jumps = remainders = 0
prev = 1
for r in range(12,501):
    N,K = 3**r,r//4
    w = max(1,K//3)
    check(prev<=w and 4*K<=r and K*K<N)
    jumps += w>prev
    remainders += N%w!=0
    for x in (N,N+1,3*N-2,3*N-1):
        check(2*((x-r)//2)+K<3*N)
        scale += 1
    prev = w
print("scale endpoints jumps remainders", scale, jumps, remainders)
check(2*((8-1)//2)+5 == 11 and 6//3 > 5//3)
check(norm([0]*6+[2]*6)==0 and norm([0]*5)==25)
print("controls OK")
~~~

</details>
