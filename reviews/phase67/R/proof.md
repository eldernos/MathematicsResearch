# First repetitions in arbitrary words

For **every** infinite word on a finite alphabet, the following are equivalent.

1. The lower limit of $r(n)/n$ is at least two.
2. The lengths with $r(n)>2n$ have natural density one.
3. For each prescribed $h$ from natural numbers to natural numbers with $h(n)/n$ tending to zero, the lengths with $r(n)>2n+h(n)$ have natural density one.

An offset $i$ starts the window at position $i+1$. Write $j(n)$ for the least second offset in any length-$n$ match at $0\le i<j$. Thus $r(n)=n+j(n)$ is the shortest prefix containing a repeated length-$n$ factor. Overlap is allowed. The minimum exists by pigeonhole applied to the sequence of windows in the finite alphabet power. The lower limit uses extended reals, so growth to infinity causes no ambiguity. The quantifier on $h$ precedes the density assertion. The lengths may depend on $h$.

**Kernel-verified.** See [General.lean](General.lean), namespace `Phase67.General`, in particular `lower_iff_zero` and `lower_iff_all`. No assumption of aperiodicity is needed. For alphabets of at least three symbols this alone forces no specified recurrent symbol. It gives no normality conclusion. Phase 66 Controls §2 already gives sparse examples with a fixed multiplicative gain and an omitted digit.

## Truncation gives the converse

At every real $c>1$, let $G(X)$ count $1\le m\le X$ with $r(m)>cm$. Truncating a match shows $j(m)\le j(X)$. If there is a largest qualifying $m$, then $G(X)\le m$ and $(c-1)m<j(m)$. Consequently

$$
(c-1)G(X)\le j(X).
$$

This includes the empty case. Thus density one implies lower limit at least $c$ by division by $X$ and addition of one. In particular, whenever $r(X)\le(c-\varepsilon)X$, at least $\varepsilon X/(c-1)$ lengths through $X$ fail the strict threshold. This proves the converse at two and the reverse implication for every fixed $c>1$. See `truncation_bound` and `lower_of_density`. The forward overlap proof below is specific to the threshold two.

## The actual uniform excess

Suppose the lower limit is at least two. For each integer $B\ge1$, eventually $r(n)/n>2-1/(B+1)$. A match of length $n$ at $i<j$ then gives $B(n-j)_+\le j$, since $r(n)\le n+j$. This rules out equal tails by taking $B=1$ and letting $n$ grow. The common prefix length $L(i,j)$ is the index of the first mismatch, starting at zero.

$$
H(Y)=1+\max_{0\le i<j\le Y}(L(i,j)-j)_+ .
$$

An empty maximum is zero. Take $B=2(A+1)$ and a threshold $N$ for the preceding inequality. For $Y\ge B(N+1)$ every pair in this maximum satisfies $B(L-j)_+\le Y$, using the trivial bound when $L<N$. Hence $A H(Y)\le Y$ eventually for each $A$, which is equivalent to $H(Y)=o(Y)$. The allowance envelope $K=\max_{1\le n\le X}h(n)$ is also $o(X)$ by separating a fixed finite prefix from the sublinear tail. See `match_excess`, `H_ceiling`, `H_sublinear` and `envelope_sublinear`.

## Finite inequalities and the overlap argument

Let $Y=X+K$ and use **any** positive integer $F$ for which matches ending at second offsets $j\le Y$ have length strictly below $j+F$. Set $S=K+F$. If $E$ counts positive lengths through $X$ with $r(n)\le2n+K$, then for every integer $a\ge1$,

$$
E\le 7\lfloor Y/a\rfloor+(a+4)S,
\qquad
E\le320(1+\lfloor\log_2 Y\rfloor)S.
$$

Use $X\ge1$ for the logarithmic notation. With $F=H(Y)$ and the running maximum $K$, these bound failures with the original variable allowance. See `finite_bound`, `logarithmic_bound` and `variable_bound`. Fix $a$ in the first inequality, divide by $X$, and let $X$ grow. The upper limit is at most $7/a$ for every $a$, giving the forward theorem. Lean implements the same limit directly by choosing $a$ from the requested precision.

Here are the details behind the bounds. Consider witnesses at $(i,j)$ and $(I,J)$ of lengths $n,m$, with $d=J-j\ge0$, $j\le n+K$ and $J\le m+K$. If $7d+4K+3F\le j$, put $M=\min(n-d,m)$. Then $4M\ge3(J+F)$. The common overlap at $J$ has copies at $i+d$ and $I$. Equal lags concatenate. Otherwise write the two earlier positions as $J-P<J-p$. Comparing their copies gives $p<J+F-M$. Transporting period $p$ to the copy at $J-P$ gives a length-$M-p$ match with second offset $J-P+p$. Hence $P<J+F-M+2p\le M$.

Thus $J\le i+n,I+n$. Extend the older match, in increasing order of $t$, from $t=n$ to $d+m-1$. The two positions $i+t,j+t$ are in the later window at $J$. Shift both back by $J-I$ and use the already established equality at $t-(J-I)$. This proves a match of length $d+m$ at $(i,j)$ without assuming either lag primitive. See `cluster` and `extendLetters`.

Divide offsets into slices of width $\lfloor Y/a\rfloor+1$. Discard lengths below $7\lfloor Y/a\rfloor+4S$. For the remaining lengths in one slice the preceding condition holds because $n<j+F$. The extension and the ceiling give $d+m<j+F$, so all lengths within the slice differ by less than $S$. Their residues modulo $S$ distinguish them. There are at most $a$ slices. For the logarithmic bound split each dyadic octave into eight equal parts. Within one part $8J\le9j$. If the extension condition fails, $j<32K+24F$ and both lengths are below $40S$. Otherwise their difference is less than $S$. Encoding by octave, part and residue modulo $40S$ proves the second bound.


## A stronger upper density for proportional allowances

Assume again that the lower limit is at least two. For every real $\delta\ge0$, the upper natural density of lengths satisfying $r(n)\le(2+\delta)n$ is at most

$$
\min\left(1,\frac{7\delta}{1+\delta}\right).
$$

**Kernel-verified** in `earliest_spacing`, `proportional_count` and `proportional_density`. The bound is nontrivial for $0\le\delta<1/6$. For positive $\delta$ this does not imply density zero. Optimality remains **Open**. This improves the Phase 66 Euler §4 estimate after truncation at one wherever the new bound is nontrivial and $\delta>0$.

**Spacing.** Let $j=j(n)<J=j(m)$ and $d=J-j$. Necessarily $n<m$. Use a strict ceiling $F$ through $J$. Then

$$
4n<3j+6d+3F,\qquad 7n<6(J+F).
$$

The second inequality follows from $n<j+F$. To prove the first suppose the reverse weak inequality holds. It forces $6d<n$ and makes $M=n-d$ the overlap length. Put $A=J+F-M\le n/3$. Write $p_1=j-i$ and $p_2=J-I$ for the respective lags. If equal, concatenate as before. Otherwise the shorter lag is below $A$ by comparing the two copies. The longer lag is below $3A\le n$ by transporting the shorter period, as in the previous section.

If $p_1$ is the shorter lag, then $p_1+d\le n$ and $p_2\le n$ suffice to extend. If $p_2=p$ is shorter, take $u=\max(0,d-p)$. The period $p$ is available starting at $I$, so it transports to the older copy starting at $i+u$, for length $n-u-p$. Indeed $j+u\ge I$ and $j+n\le J+m$. Applying the ceiling there gives $n<i+2(u+p)+F$. Since $u+p=\max(d,p)\le n/3$, we get $i+n>4n/3-F\ge j+2d$. This again suffices to extend. In every case the older match reaches length $d+m$, contradicting minimality of $J$. This proves the slope-one spacing conclusion suggested in Phase 66 Review-general by a direct argument. No other proposed ratios or sharpness examples from that investigation are assumed.

**Counting.** Put $k=\delta/(1+\delta)$. The qualifying lengths satisfy $(1-k)j(n)\le n$. It suffices to handle $7k<1$. Choose any $\eta>0$ with $c=7(k+2\eta)\le1$, and take $N$ so $H(j)\le\eta j$ for $j\ge N$. Write $C=N+\max_{1\le j\le N}H(j)$. We prove by induction on $X$ that every subset of qualifying lengths through $X$ has cardinality at most $cX+C$.

For a nonempty subset, take its last length $m$, put $J=j(m)$ and $F=H(J)$. If $J<N$ then $m\le C$. Otherwise remove its last group, consisting of all lengths with second offset $J$. That group costs at most $m-(1-k)J+1$. The remaining subset ends at $n$ with $7n\le6(J+F)$, taking $n=0$ for an empty remainder. Inductively the total minus $cm+C$ is at most

$$
\frac{6c}{7}(J+F)+(1-c)m-(1-k)J+1
\le (k-c/7)J+(1-c/7)F+c\le0.
$$

Here $m+1\le J+F$, $1\le F\le\eta J$ and $k-c/7=-2\eta$. This argument counts a partially occupied final group even when its second offset exceeds $X$. Let $X$ tend to infinity and then let $\eta$ decrease to zero. Using the actual previous **length** instead of its offset in the induction is what eliminates the loss in the proportional bound.

## Arithmetic transfer and two unconditional cases

For an integer $b\ge2$ write $t_i=\{b^i x\}$ and use the ordinary greedy digit $\lfloor bt_i\rfloor$ at position $i+1$. From $t_{i+1}=bt_i-\lfloor bt_i\rfloor$, an $n$-letter match at $i<j$ gives $b^n(t_j-t_i)=t_{j+n}-t_{i+n}$. In particular

$$
q=b^j-b^i,\quad p=\lfloor b^jx\rfloor-\lfloor b^ix\rfloor,\quad
b^n|qx-p|<1 .
$$

**Kernel-verified implication, conditional arithmetic premise.** Suppose for every $\varepsilon>0$ that all sufficiently large natural denominators $q$ and all integer numerators $p$ satisfy $|x-p/q|\ge q^{-2-\varepsilon}$. For a match with such a denominator we obtain $b^n<q^{1+\varepsilon}\le b^{j(1+\varepsilon)}$. To cover every pair of offsets, fix a denominator threshold $Q$ and drop $Q$ digits from both copies. Their new denominator $b^Qq$ exceeds $Q$, and hence $n-Q<(j+Q)(1+\varepsilon)$ for $n>Q$. Taking $j=j(n)$ and then letting $\varepsilon$ decrease to zero implies the lower limit is at least two. See `match_approximation`, `lower_of_rational_floor` and `density_of_rational_floor`. This development uses no external assertion of the premise for a named real.

**Kernel-verified unconditionally.** For $x=\sqrt2$ or $x=\varphi$, the lower limit is at least two and both finite estimates hold with $F=1$ in all bases $b\ge3$, or $F=2$ in binary. The stronger ternary ceiling uses the small error of the actual match. Each number is irrational with $x^2=ax+c$ for integers $a,c$ and $|2x-a|\le17/6$. For $|qx-p|\le1/6$ the conjugate factor satisfies $|q(a-x)-p|\le3q$. The product of the two factors is the nonzero integer $p^2-apq-cq^2$, so $1\le3q|qx-p|$. If $n\ge j+F$ and $b^F\ge3$, then $b^n\ge3b^j\ge6$. The match contradicts the preceding norm estimate. See `quadratic_ceiling`, `quadratic_logarithmic`, `sqrt_two_density` and `golden_density`.

## Provenance and verification

Phase 66 Euler §§3–4 supplied the general forward paper argument. Its AllBases, Density and Limit modules supplied the overlap, finite encoding and limiting templates for Euler’s number. The independent TwoLags development splits lag classes. This module uses one interval. Phase 66 Review-general proposed the slope-one spacing ratio among other conjectural extensions. The exact inequality and its use in the last-group induction above are checked here directly. The generic converse, rational transfer, quadratic specializations and proportional count are standalone Phase 67 formalizations by the R implementation worker. No historical priority or human peer review is claimed.

See the [source](General.lean), [Hail Lean log](lean.log) and [checkpoint](CHECKPOINT.md) for pins and replay instructions. No repository module is imported. Coordinator replay is separate.
