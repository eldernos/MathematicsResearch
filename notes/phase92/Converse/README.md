# What a normal output costs in decoding bits

**Paper proof.** Suppose a continuous map $F$ sends every infinite binary stream $X$ to a simply normal binary stream $Y$. Write $L(n)$ for the least number of output bits determining the first $n$ source bits uniformly over all inputs. Then

~~~math
 L(n)-n\longrightarrow+\infty.
~~~

More precisely, every nondecreasing integer allowance $g$ with $L(n)\le n+g(n)$ eventually satisfies

~~~math
 \sum_{j\ \mathrm{large}}2^{-g(2^j)}<\infty.
~~~

These conclusions persist on any fixed nonempty source cylinder, even if both competitors are required to lie there. In fact the uniform conclusions for simply normal outputs survive discontinuous selection (§4). For continuous $F$ a dense $G_\delta$ of individual sources beats every fixed additive allowance infinitely often. For computable $F$ there is a computable witness. An individual source can also have zero overhead at every cutoff.

[The nonmonotone counterexample](Nonmonotone.md) shows why the series uses an allowance or the running maximum. [Finite formal core and replay](LeanReplay.md) covers only the selection and budget inequalities. The topological and infinite arguments are paper proofs. Cross-model review is not independent human peer review.

## 1. What is measured

Use the product topology on $\{0,1\}^{\mathbb N}$, with $[u]$ the cylinder of extensions of a finite word $u$. Number positions from zero and take prefixes $X_{<n}$. Treat all streams symbolically, including both expansions of a dyadic real. If real digits are needed, use the terminating expansion at such points. Simple normality means the frequency of ones tends to $1/2$. Normality requires the overlapping frequency of each length-$a$ word to tend to $2^{-a}$.

For a fixed domain $D=[u_0]$, including the full space, put

~~~math
 L_X(n)=\min\{m:\ \forall Z\in D,
 F(Z)_{<m}=F(X)_{<m}\ \Rightarrow\ Z_{<n}=X_{<n}\},
 \qquad L(n)=\sup_{X\in D} L_X(n).
~~~

An empty minimum is infinity. A collision between distinct sources makes $L(n)$ infinite from their first difference onward. Conversely a continuous injection has finite $L(n)$ by compactness. The images of the finitely many disjoint length-$n$ source cylinders are disjoint compact sets, separated by some finite common prefix length. Finite $L(n)$ is a maximum. On the full space $L(n)\ge n$ by counting. On $D$ the corresponding lower bound for $n\ge |u_0|$ is $n-|u_0|$. An individual $L_X(n)$ can be smaller.

All public parameters are fixed. In [GF-653](../../phase91/Collatz/Edits/README.md) the source here is the **unedited** stream, $B$ is the edited stream, and $Y$ is the continuing parity row. The [finite cut bijection](../../../NormalityChecker/Phase91CollatzCut.lean) equates the information in equal-length prefixes of $B$ and $Y$. It cannot restore edits lost before the cut map. The two nine-bit inputs 000000000 and 000000001 already collide under unreserved C2 with the standard initial state. Forced headers give uniform $N+o(N)$ recovery, consistent with this lower bound. The [multi-partner version](../../phase91/Transducers/Editing.md) uses the same distinction. A terminating algorithm querying finitely many source bits for each output prefix is continuous, since fixing those answers fixes the computation. Output length measures neither forward lookahead nor state size, elapsed time, oracle cost or decoding complexity.

## 2. Complete coverage at bounded cost

For continuous maps the first conclusion needs only that the image have empty interior. Every output cylinder contains an eventually zero stream, so simple normality implies empty interior.

Suppose a fixed nonnegative integer $C$ works at infinitely many lengths $n\ge |u_0|$. This also covers any bounded subsequence by rounding up and enlarging the allowance. For every successful length and every length-$n$ extension $u$ of $u_0$ set

~~~math
 P(u)=\{F(X)_{<n+C}:X\in[u]\}.
~~~

The sets at a level are nonempty and pairwise disjoint. Choose an attained minimum $k$ of their positive integer sizes over **all** these levels, realized at $u$ of length $n$. For every later successful $m$, there are $2^{m-n}$ descendants $v$ of length $m$. Each has at least $k$ output prefixes. Their disjoint union lies in the $k2^{m-n}$ extensions of $P(u)$. Hence all descendant sizes equal $k$ and the union fills the entire extension set.

Fix, for example, the lexicographically first $w\in P(u)$. For every $j$ choose a successful $m\ge n+j$. Coverage makes

~~~math
 K_j=[u]\cap F^{-1}([w0^j])
~~~

nonempty. These compact sets decrease, so some single $X$ belongs to all of them. Then $F(X)=w0^\infty$, with limiting one frequency zero. Replacing the zero tail by any prescribed tail proves $[w]\subset F([u])$. Thus empty interior excludes even infinitely many successes. This argument needs no assumed inverse algorithm or injectivity beyond the separation at successful levels.

Coverage alone puts $[w]$ in the **closure** of the image. A closed range of the restricted map suffices here. Without closedness take $F(X)=e(X)X$, where the leading bit is one exactly for eventually zero $X$. Both choices of tag occur over every finite prefix. This discontinuous injection has dense range of empty interior (the opposite tag over a given tail is absent), misses $0^\infty$, and recovers in $n+1$ bits. Its outputs need not be simply normal.

## 3. Charging a missing extension

Assume first that $F$ is continuous. Allow a deadline just at the scales $n_j$, eventually satisfying $n_{j+1}\ge(1+\delta)n_j$ for fixed $\delta>0$. This includes $2^j$ and, after dropping a finite prefix, $\lceil\rho^j\rceil$ for every $\rho>1$ with $\delta=(\rho-1)/2$. Write $a_j=g(n_j)$, $m_j=n_j+a_j$, with $a_j$ nondecreasing. We may take $a_j\ge0$ by replacing it by its positive part. On a tail this changes weights by at most a fixed factor, since the original sequence was bounded below.

Call $j$ eligible if $a_j\le n_j$. Then

~~~math
 m_{j+1}-m_j\ge n_{j+1}-n_j\ge \delta n_j\ge (\delta/2)m_j.
~~~

In particular the dyadic gap is at least $2^j$ and at least $m_j/2$ when eligible. For a simply normal $Y$, write $S(t)$ for its number of ones before $t$. If the whole interval $[p,q)$ is zero with $q\ge(1+\delta/2)p$, then $S(q)/q\le (S(p)/p)/(1+\delta/2)$. Along infinitely many such intervals with $p\to\infty$ this contradicts convergence to $1/2$ at both endpoints. Any positive limiting one frequency suffices.

Let $A_J$ be the set of entire output streams avoiding an all-zero block on **each eligible** $[m_j,m_{j+1})$ for $j\ge J$. It is closed as an intersection of clopen tests. The closed sets $D\cap F^{-1}(A_J)$ cover $D$. Baire gives one of them containing a nonempty cylinder $[v]\subseteq D$. Increase $J$ so $n_J\ge |v|$ and recovery holds at every scale from $J$ on. No uniform modulus of frequency convergence was used.

For any source prefix $u$ at scale $j$ inside this cylinder, let $k$ be the number of length-$m_j$ output prefixes realized over $[u]$. Set $b=n_{j+1}-n_j$ and $d=a_{j+1}-a_j\ge0$. The $2^b$ children at the next scale have disjoint prefix sets by recovery, all contained in the $k2^{b+d}$ possible extensions. On an eligible step at least the all-zero suffix is absent over **each** old word. Earlier omissions only reduce the capacity. Thus the average child size is at most $k2^d$, strictly less on an eligible step. Integrality of $k2^d$ gives a child with

~~~math
 k_{j+1}+c_j\le k_j2^d,\qquad
 c_j=\mathbf 1_{\{a_j\le n_j\}},\qquad k_j=k.
~~~

Start at any allowed length-$n_J$ prefix and keep selecting such a descendant. Even a single missing extension suffices on a charged step. Division by $2^{a_{j+1}}$ and summation give

~~~math
 \frac{k_{M+1}}{2^{a_{M+1}}}
 +\sum_{j=J}^{M}c_j2^{-a_{j+1}}
 \le \frac{k_J}{2^{a_J}}.
~~~

The unit is charged at the **destination**. For example one old word, $b=1,d=2$, and child sizes 3 and 4 lose just $1/4$ in normalized size when $a_j=0$. The earlier weight would be 1. At skipped indices $2^{-a_{j+1}}\le2^{-a_j}<2^{-n_j}$. The latter sum is finite since the positive integer scales eventually increase strictly. Consequently

~~~math
 \sum_{i=J}^{M+1}2^{-a_i}
 =2^{-a_J}+\sum_{j=J}^M c_j2^{-a_{j+1}}
   +\sum_{J\le j\le M,\ c_j=0}2^{-a_{j+1}}
 \le 2^{-a_J}+\frac{k_J}{2^{a_J}}+\sum_{j\ge J}2^{-n_j}.
~~~

This proves the claimed summability, including arbitrary jumps. No two consecutive weights need be comparable.

## 4. What survives discontinuity

For simply normal outputs the series conclusion needs **no regularity of the selector**. In the compact product of source and output spaces take the closure $H$ of the graph over $D$. Each recovery constraint holds for any two pairs in $H$, since a violation would be witnessed by a relatively open finite-prefix condition in $H\times H$ and hence by two original graph points. The closed projections

~~~math
 D_J=\pi_X\bigl(H\cap(D\times A_J)\bigr)
~~~

cover $D$ because every actual output passes some tail test. Baire again supplies $[v]\subseteq D_J$. In §3 count all output prefixes of pairs in $H\cap([v]\times A_J)$ over each source prefix. Every source has at least one such output. Nesting, disjointness between distinct source prefixes and the missing suffix hold unchanged. There is no claim that all limits of normal outputs are normal.

If a constant works infinitely often, choose a doubling subsequence of successes and apply the preceding argument with that constant. This proves the limit assertion too. The tag example in §2 explains why mere empty interior without closedness cannot replace the frequency assumption in this extension.

## 5. Consequences for deadlines

In the full space let $r(n)=L(n)-n$ and $R(n)=\max_{1\le i\le n}r(i)$. For finite recovery $R$ is the least nondecreasing majorant. Thus the series converges for $R$, and every all-cutoff nondecreasing allowance $g$ satisfies $g\ge R$. An eventual allowance may need a finite constant floor for the initial cuts. Enlarging a deadline makes the series easier to pass. The proof does not give a decoder from a summable series.

For dyadic scales the series is equivalent by grouping $2^j\le n<2^{j+1}$ to $\sum_n 2^{-g(n)}/n<\infty$, since each block is bounded below by half the next dyadic weight and above by the current one. In particular $j2^{-g(2^j)}\to0$ by summing from $\lceil j/2\rceil$ through $j$. Monotonicity between powers of two yields

~~~math
 g(n)-\log_2\log_2 n\longrightarrow+\infty.
~~~

This holds for $R$. It is stronger than just excluding a bounded additive correction to the double logarithm, and still weaker than summability.

Write $\ell_1(n)=\log_2 n$ and $\ell_{i+1}=\log_2\ell_i$ for large arguments. For any fixed $p\ge2$, the trial allowances

~~~math
 g(n)=\ell_2(n)+\cdots+\ell_{p-1}(n)+c\ell_p(n)+O(1)
~~~

fail the series test for $c\le1$ and pass for $c>1$, with the initial sum empty for $p=2$. Indeed the dyadic weights for $p=2$ are comparable to $j^{-c}$. For $p\ge3$ they are comparable to

~~~math
 \frac{1}{j\,\ell_1(j)\cdots\ell_{p-3}(j)\,\ell_{p-2}(j)^c}.
~~~

Here the intervening product is empty at $p=3$. Repeated logarithmic substitution in the integral test proves the threshold. Thus even adding any fixed finite list of successive iterated logarithms with unit coefficients fails. Rounding by a bounded amount changes convergence by at most constant factors. These exclusions apply also to **upper bounds** by any such eventually increasing divergent-test schedule, by rounding up. No sufficiency or pointwise lower bound at every iterated-log scale follows.

The true $L(n)$ is nondecreasing, but $r(n)$ can drop. The [explicit counterexample](Nonmonotone.md) even has $\sum_j2^{-r(2^j)}=\infty$ with normal outputs. On the other hand the limit $r(n)\to\infty$ and the series along every geometrically separated subsequence with nondecreasing sampled $r$ do hold.

## 6. Individual recovery

Return to continuous $F$. For integers $C\ge0,t\ge1$ put

~~~math
 U_{C,t}=\bigcup_{n\ge t}\{X\in D:\ \exists Z\in D,\
 Z_{<n}\ne X_{<n},\quad F(Z)_{<n+C}=F(X)_{<n+C}\}.
~~~

For a witness $Z$ keep $Z$ fixed and restrict $X$ to a neighborhood preserving both finite prefixes. This proves openness. Every subcylinder contains a pair of witnesses for some $n\ge t$, since otherwise restricted uniform recovery there would contradict §2. Therefore

~~~math
 \bigcap_{C,t} U_{C,t}
 =\{X\in D:\limsup_n(L_X(n)-n)=+\infty\}
~~~

is dense $G_\delta$ by Baire. This uses only empty interior of the image. Under simple normality one can replace $C$ in the output length by $g(n)+C$ for any **fixed** nonnegative nondecreasing integer $g$ failing the dyadic series test. Density then follows from §3 since adding $C$ preserves divergence. This proves the corresponding infinite limsup above $n+g(n)$. There is no uncountable intersection over schedules.

For a total computable oracle encoder, start with any source cylinder. At stage $s\ge1$ search over $n\ge s$ and pairs of eventually zero extensions of the current prefix. Require different first $n$ bits and identical first $n+s$ output bits. Enumerate finite descriptions fairly, for instance by total length plus $n$. Each simulation terminates. Density gives some pair of actual witnesses and their computations query only finitely many input coordinates. Replacing both tails beyond these queries and the first $n$ bits by zeros proves termination of the search.

Record both transcripts. Freeze the first source up to a length strictly larger than the previous length and beyond every queried coordinate on either tape, including at least the first $n$ bits. Keep the second source as the fixed competitor for this stage, with its own answers. Every extension of the frozen prefix still has that competitor. The nested prefixes grow without bound, so computing any bit requires only finitely many completed stages. The limit source has the asserted infinite limsup. For a computable failing schedule use $n+g(n)+s$ instead. This search gives no practical rate.

## 7. Controls and limits

* **An easy path.** Take a computable normal stream $T$ (one construction is in [the block estimate](Nonmonotone.md)). Encode an arbitrary tail $Z$ by $H(Z)$, obtained by writing its successive bits at positions $1,2,4,\ldots$ in $T$. This continuous injection preserves normality since each edit affects at most $a$ windows of width $a$ and only $O(\log N)$ positions through $N$ change. Send $0^\infty$ to $T$. For $X=0^i1Z$ send the first $i$ bits of $T$, then the complement of $T_i$, then $H(Z)$. The first mismatch recovers $i$, the suffix recovers $Z$, and continuity at the zero stream follows from growing agreement. Every output is normal, and $L_{0^\infty}(n)=n$ exactly.
* **High peaks and returns.** Instead put the first mismatch at $d(i)=2i$ for $i=4^s$, $s\ge1$, and at $d(i)=i$ otherwise. After the mismatch insert $1^i0$ before $H(Z)$ to resolve coincident positions. This still gives a continuous injection since $d(i)\ge i$ and finite prefixes do not affect normality. Now $L_{0^\infty}(n)=1+\max_{i<n}d(i)$. At $n=i+1$ for the exceptional $i$ the overhead is $i$, and at $n=2i+1$ it returns to zero. Even an individual infinite limsup need not be a limit.
* **Long full stretches.** In chronological output positions $p_s=2^{2^{2^s}}$, $s\ge1$, force zero, filling all other positions successively with source bits. The closed range has empty interior and contains the all-zero stream. Here $r(n)$ is the number of reserved sites through the $n$th free position and is nondecreasing. For $2^{2^s}<j<2^{2^{s+1}}-1$ one has $r(2^j)=s$ since $2^j+s<p_{s+1}$ (at $s=1, j=4$ one has $r(16)=0$). These runs make the dyadic series divergent. Empty interior alone gives no such series estimate.
* **Cylinder-dependent transients.** In the easy-path construction insert a literal copy of the first $h(i)$ bits of $Z$ after the mismatch and encode only the remaining tail by $H$, for arbitrary finite $h(i)$. Entire stretches branch freely, yet normality persists. With $h(i)=(i+1)^3$ the all-zero copied stretches prevent a common late relative-run threshold on the entire space. The Baire cylinder is essential to the proof. No source cylinder can enjoy bounded overhead permanently.

## 8. Comparison and scope

The [Kraft–McMillan theorem in the MIT information theory notes](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/5d8f16adc3385c9ff2975b121bd620e4_MIT6_441S16_course_notes.pdf#page=73) concerns uniquely decodable codeword lengths. The prefixes here nest across levels, so they cannot simply be pooled into a prefix code. [Delay and Redundancy in Lossless Source Coding](https://arxiv.org/abs/1012.4225) studies the rate penalty for a memoryless source under finite decoding delay. Here the constraint is on every output, including those of exceptional inputs, and the quantity is an absolute prefix length.

The [symbolic embedding theorem](https://arxiv.org/abs/2507.02717) treats subshifts under entropy and periodic-point conditions. A shift-commuting map of the full shift would send a fixed input to a fixed output. Our maps have no commutation hypothesis, and the set of normal streams is not a closed subshift.

The closest summability comparison is the Kučera–Gács coding problem. [Barmpalias, Lewis-Pye and Teutsch](https://arxiv.org/abs/1602.07113) exclude nondecreasing computable redundancies with divergent **all-length** series for general computation from Martin-Löf random oracles, including a category conclusion. [Barmpalias and Lewis-Pye](https://arxiv.org/abs/1606.07910) give the matching coding direction in that setting. Their oracle must be algorithmically random and recovery uses a computation. Here one encoder is tested by prefix separation without an effective decoder, simple frequency convergence suffices, and the sum samples geometric scales. A computable encoder on a computable source can even produce a computable normal record. These comparisons establish no priority claim.

For the Collatz application the lower bound applies as soon as the fixed-parameter delivered row has the stated frequency property on **every** source. It does not estimate a particular editor's exact overhead or settle a dynamical conjecture. The first missing implication for sharpness is an all-cutoff encoding construction attaining a proposed passing allowance. Counting compatible words at widely separated endpoints alone leaves intermediate decoding deadlines unproved. For individual sources, while the easy path in §7 refutes $L_X(n) - n \to +\infty$ for every $X$, whether $L_X(n) - n \to +\infty$ holds for comeager $X$ remains open.
