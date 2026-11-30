# Positive short-window word frequencies with zero strong finite-state dimension

**Theorem (paper proof).** There is a computable irrational $x$ whose canonical binary expansion is simply normal and, for every fixed binary word $w$ and every fixed $\alpha\in(0,1]$, has a positive limiting frequency of $w$ uniformly over complete occurrences in windows $[N,N+H)$ with $N^\alpha\le H\le N$. Its lower and strong finite-state dimensions are zero in each radix $2^s$. It has strict upper discrepancy in every radix $2^s$ and is simply nonnormal there for $s\ge2$. In binary the upper frequency of visits to the middle interval $[1/3,2/3)$ is at most $1/4$.

This is a control for hypotheses that only count completed words or impose a coarse middle-interval bias. The conclusion is stronger than ordinary disjunctivity together with zero lower dimension. The construction realizes the short-window quantifier of the Lambert results at both zero lower and zero strong dimension, even with the binary simply normal marginal. It imposes no actual Lambert coefficient or carry constraints. [Earlier disjunctive controls](../phase32/README.md) · [Short-window transfer](spacer-and-carry.md#word-frequencies-on-aligned-windows)

## Periodic templates

Enumerate all nonempty binary words $w_j$ in length order, then lexicographically, starting at $j=1$. Let $P_j=w_j\overline{w_j}$, where $\overline{w_j}$ is the bitwise complement. Repeating $P_j$ gives a periodic string of length-$|P_j|$ period, with half its digits ones. Let $\mu_j$ be the shift law that chooses a position of this period uniformly. The two constant strings have laws $\mu_{\mathrm z}$ and $\mu_{\mathrm o}$. Define the shift-invariant word law

~~~math
\mu=\tfrac38\mu_{\mathrm z}+\tfrac38\mu_{\mathrm o}
+\sum_{j\ge1}2^{-j-2}\mu_j.
~~~

Every one-letter marginal is $1/2$, and $\mu(w_j)\ge2^{-j-2}/|P_j|>0$.

For stage $m\ge1$, truncate this mixture after $j=m$ and divide the leftover mass equally between the two constant pieces. Write the resulting weights as $p_{\mathrm z,m}=p_{\mathrm o,m}=3/8+2^{-m-3}$ and $p_j=2^{-j-2}$ for $1\le j\le m$. They sum to one. Choose a template length $\ell_m$ that is $2^{m+3}m^2$ times the least common multiple of $|P_1|,\ldots,|P_m|$. The template $V_m$ has the two prescribed constant runs followed by $m$ pieces, each a whole number of copies of $P_j$. The $j$-piece length is $p_j\ell_m$. These lengths are integers divisible by $|P_j|$, as required.

Take computable starting positions $T_m$ such that $T_m\ge\max(2^m,\ell_m^m)$ and $T_{m+1}>2T_m$. In $[T_m,T_{m+1})$ repeat $V_m$ beginning at its first digit, cutting it at the right endpoint if necessary. Set the finitely many earlier digits to zero. The sequence is computable from position indices by integer comparisons, division and indexing the relevant template. Its word estimates below ensure that it is neither eventually constant nor eventually periodic, so it defines an irrational with the specified canonical digits.

## Interior-window statistics

For a fixed word of length $L$, count in each full template using the infinite periodic extension of each piece. The provisional counts are exactly its frequency under the truncated mixture times $\ell_m$. A word can change its count only if it crosses an endpoint of a periodic piece. At most $(m+2)(L-1)$ starts per template need correction, and $(m+2)/\ell_m\to0$. The truncated mixture itself converges to $\mu$ on each cylinder.

A window $[N,N+H)$ with $H\le N$ crosses at most two stages once $N$ is large. If it crosses from $m$ to $m+1$, then $T_{m+1}\le 2N$. Discarding the partial template fragments at its ends and at the stage boundary costs at most $2(\ell_m+\ell_{m+1})+O(L)$ positions. For every fixed $\alpha>0$ this is $o(N^\alpha)$ as $N\to\infty$, by the bounds on the template lengths at their starting positions. The loss is $o(H)$ uniformly. The remaining full templates give complete-word frequency $\mu(w)+o(1)$ uniformly over the windows in the theorem.

The same frequency conclusion holds for entire prefixes. The total discarded length from stage ends is at most $\sum_{T_j<N}\ell_j=o(N)$. To see this, split off finitely many stages, use $\ell_j/T_j\to0$ for the rest, and note that $\sum_{T_j<N}T_j\le2N$. After discarding initial stages, the boundary error within full templates is an arbitrarily small fraction of their length. This also proves, for each fixed finite list of periodic labels, convergence of the prefix fraction covered by their actual pieces to the sum of their mixture weights.

## Finite-state dimension and the simply normal marginal

Simple binary normality follows from the marginal $1/2$. The one-letter zero symbol in every radix $2^s$, $s\ge2$, has lower prefix frequency at least $3/8$. In fact the constant-zero pieces alone occupy asymptotic share $3/8$, and the number of length-$s$ aligned blocks fully inside them differs from their length divided by $s$ by at most two per piece. For fixed $s$ this loss has zero density. In particular $3/8>1/2^s$, so simple normality fails in each such radix. Similarly, outside the periodic part of total weight $1/4$, all but a zero-density set of positions start with $00$ or $11$. Those phases are outside $[1/3,2/3)$, giving the middle-interval estimate. Finally $0^s1$ has positive lower frequency, so binary digits a distance $s$ apart differ with positive lower frequency. The existing period-breaking theorem gives strict upper discrepancy in radix $2^s$. [Power-radix period test](../phase32/lambert-power-radices.md#a-word-absent-from-the-periodic-blocks)

To check the piece-boundary assertion and the entropy statement, the number of piece boundaries in any long prefix divided by its length tends to zero. Full templates at stage $m$ have at most $m+2$ boundaries each, with $(m+2)/\ell_m\to0$. The incomplete template fragments and stage cuts contribute $o(N)$ as above. Consequently the proportion of length-$L$ aligned starts that cross any piece boundary tends to zero for each fixed $L$.

Now fix $s$ and a finite cutoff $J$ of periodic labels. Consider aligned words of length $L$ in radix $2^s$, or length $sL$ binary words at multiples of $sL$. Let $\epsilon_J=\sum_{j>J}p_j$. Apart from mass with limiting upper bound $\epsilon_J$, the words lie wholly in the first $J$ periodic types or the two constant strings. The union of word supports from those types has size at most $Q_J=2+\sum_{j\le J}|P_j|$, independent of $L$. The fraction of aligned starts in the two constant pieces and the first $J$ periodic types differs from their fraction of all positions by a vanishing term, since the alignment costs at most two blocks per piece boundary. The Shannon entropy of the aligned empirical word law, in natural logarithms, has upper prefix limit at most

~~~math
\log 2+\log Q_J+\epsilon_J L\log(2^s).
~~~

Use the binary flag for the good set of words and bound the entropy of the remaining support by $L\log(2^s)$. The estimate is valid without assuming convergence of the aligned laws. Divide by $L\log(2^s)$, let $L\to\infty$ for fixed $J$, and then let $J\to\infty$. The upper normalized aligned block entropy is zero, which gives zero strong finite-state dimension and hence also zero lower dimension. [Aligned entropy characterization and order of limits](../phase32/factorial-information.md#aligned-and-overlapping-entropy-extrema) · [Finite-alphabet characterization](https://arxiv.org/html/2109.14574v1#S4)
