# Rational-affine transfer of positive lower word frequencies

Let $b\ge2$ be an integer and use canonical base-$b$ digits, with the terminating expansion at radix rationals. Write $C_b(w;x;N,H)$ for the number of occurrences of a nonempty word $w$ wholly inside digit positions $N+1,\ldots,N+H$ of $x$. Positive lower word frequencies on a sequence of windows $(N,H)$ with $H\to\infty$ mean that $\liminf C_b(w;x;N,H)/H>0$ for each fixed $w$. For a word of length $\ell$ with integer value $m$, write $I_w=[m/b^\ell,(m+1)/b^\ell)$ for its cell.

**Theorem (Paper proof).** For any nonzero rational $r$ and rational $s$, $x$ has positive lower frequencies for all words if and only if $rx+s$ does, on the same sequence of windows. For each target word $w$ there is a source word $v$ and an integer $R\ge1$ with

~~~math
C_b(v;x;N,H)\le R\,C_b(w;rx+s;N,H)
~~~

for every $x,N,H$. The witness and bounded delays are computable by rational arithmetic. The Phase 34 Lambert word laws extend to nonconstant rational-affine images. A separate weaker hypothesis gives all nonconstant rational-affine images of squarefree-index Lambert values strict upper discrepancy below one on prefixes and the same moving windows.

Baseline `29eb2f6c21a249be0c35cd488836c3590c12cff6`. The existence construction and asymptotic arguments are **Paper proof**. Lean verifies the finite implication from a supplied endpoint certificate, and the script checks individual instances as **Finite certificate** evidence. The Lambert applications use the stated Phase 34 proofs and published analytic inputs. Cross-model review is not independent human peer review. [Lean scope](formal-affine.md) · [Phase 34 arithmetic proof](../phase34/marked-lambert.md) · [GF-131 and GF-134–135](../../docs/registry/GF.toml)

## Finite rational certificate

Put $T(t)=bt\bmod1$ on the circle, $y=(p/q)x+s$ with $p\ne0$, $q\ge1$ integers, and $u_n=\{b^nx\}$, $v_n=\{b^ny\}$. Let $P$ be the finite set of residues $c_n=\{qb^ns\}$, including the transient when the denominator shares a factor with $b$. At each shift,

~~~math
qv_n=pu_n+c_n\pmod1.
~~~

For real $u\in[0,1]$ and $c\in P$ the possible $v$ are $(pu+c+j)/q\bmod1$ for $0\le j<q$. Use $R=q|P|$ rows, one for each phase and division branch. Reduction of $p/q$ is optional.

Let $\ell=|w|$ and let $[a,a+\eta]$ be the closed middle half of the half-open cylinder $I_w$, so $\eta=b^{-\ell}/2$. Order the $R$ rows arbitrarily. Choose the least nonnegative $h_0$ with $b^{h_0}|p|\ge2q$ and the least positive $d$ with $b^d\ge4b^\ell$. At row $i=0,\ldots,R-1$ use delay $h_i=h_0+id$. Start with the closed interval retained at the preceding row, initially $[0,1]$. Its image under the real affine map $u\mapsto b^{h_i}(pu+c+j)/q$ has length at least two. This follows from the choice of $h_0$ at the first row. At each later row the preceding interval has length $\eta q/(b^{h_{i-1}}|p|)$, so the new image has length $b^d\eta\ge2$. If $A$ is the lower endpoint of the image, it contains $m+[a,a+\eta]$ with $m=\lceil A\rceil$. Retain its inverse image. Sorting the two inverse endpoints handles negative $p$.

After the last row take the closure of a radix cylinder inside the retained interval. For $[A,B]$, any depth $L$ with $b^{-L}\le(B-A)/2$ works using left endpoint $\lceil b^L A\rceil/b^L$. Increase $L$ if necessary so $L\ge h_{R-1}+\ell$. Let $v$ be this word, retaining leading zeros. If $u_n\in I_v$, the row indexed by $c_n$ and the actual branch sends $v_n$ at its delay into the interior of $I_w$. Verification reduces to two rational endpoint checks per row, including for terminating expansions.

Each complete source occurrence at $n$ yields a complete target occurrence at one of the starts $n+h_i$ in the same window. Each target start can have at most $R$ preimages, one per delay. With an unpadded witness of length $L$, the bound instead pays at most $\max(0,h_{R-1}+\ell-L)$ source starts at the right end. The lower target frequency is at least the lower source frequency for $v$ divided by $R$. Apply the same argument to $(y-s)/r$ for the converse. The proof gives the same equivalence for infinite recurrence of every word, by the bounded delays and charges.

For example, in base two with $y=x/3$, target `001`, and branches in increasing order, the source has length 17 and index 8968. Its delays are 3, 8 and 13. All three images of the closed source cell lie in the interior of the cylinder for `001`.

### Independent finite cover over fixed block strides

Set $B=b^\ell$. If the target point misses $w$ at shifts $0,\ell,\ldots,(m-1)\ell$, it lies in one of $(B-1)^m$ closed arcs of length $B^{-m}$. Use the closures of the radix cells whose successive length-$\ell$ blocks all differ from $w$. At a cell endpoint use the cell specified by its canonical sequence. Multiplying the arcs by $q$, translating by $-c$ over $c\in P$, and taking the inverse image by $t\mapsto pt$ gives a closed cover of every source point with such a miss. Its Haar measure is at most $q|P|(1-1/B)^m$. Multiplication by nonzero $p$ preserves Haar measure under inverse image, and multiplication by $q$ increases the covering lengths by at most a factor of $q$. Choose $m$ with the bound below one. The complement contains an open arc. Closed rational interval arithmetic finds a source cylinder there, padded to length at least $m\ell$. This proves the finite inequality with charge $m$. For fixed $q|P|$, the nested construction typically uses fewer delays at long target lengths.

## Proof by invariant supports

Write $\lambda_{N,H}(x)=H^{-1}\sum_{n=N}^{N+H-1}\delta_{u_n}$ for the empirical circle measure. Each cluster is $T$-invariant by a telescoping error bounded by $2\|f\|_\infty/H$ for continuous $f$. The word property is equivalent to full support of every cluster. Indeed, every open arc contains a closed radix cell. Positive lower frequency on that cell's word gives positive cluster mass on its closure by the closed-set Portmanteau inequality. Conversely, if a word has lower frequency zero, pass to windows where its proportion tends to zero. In a cluster along those windows, the open interior of its cylinder has mass zero by the open-set inequality. Counting all starts through $N+H-1$ instead of complete occurrences changes the proportions by at most $(|w|-1)/H$. No boundary atom assumption is needed.

On common windows pass to a cluster of the triples $(u_n,v_n,c_n)$. If its $y$ marginal has proper support $S$, invariance gives $T(S)\subseteq S$. Every nonempty open interval expands onto the circle under a finite iterate, so $S$ is compact and nowhere dense. Cover the circle by finitely many closed arcs on each of which multiplication by $q$ is a homeomorphism onto its image. Each restricted image of $S$ is compact and nowhere dense, so $qS$ has the same properties. The closed arithmetic relation implies that the $x$ marginal pushed forward by multiplication by $p$ is supported on $\bigcup_{c\in P}(qS-c)$. This is a proper closed set. A full-support $x$ marginal pushes forward to full support under the continuous surjection $t\mapsto pt$, a contradiction.

## Synchronized laws on the exact joint orbit

Suppose $x$ has all-word positive lower frequencies in base $b$ on the given windows. For finitely many coordinates $x_i=r_i x+s_i$ with nonzero rational slopes and rational shifts, choose a positive common denominator $D$ of the slopes. Put $z=x/D$ and $a_i=Dr_i$. Fix a common eventual period $d$ of the vector $(\{b^ns_i\})_i$. At a sufficiently late start $n\equiv j\pmod d$, denote $\{b^ns_i\}$ by $\gamma_{i,j}$. Then the orbit vector is exactly

~~~math
\Phi_j(T^n z),\qquad \Phi_j(t)=(a_i t+\gamma_{i,j}\bmod1)_i.
~~~

Every cluster law of the joint circle orbit marked by $n\bmod d$ has mass $1/d$ at each mark. Its conditional support at mark $j$ is exactly $\Phi_j(\mathbb T)$. To prove this, the affine certificate first gives the word property for $z$. Given a word $v$, choose $e\ge|v|$ with $e\equiv1\pmod d$ and form $V$ containing $v$ at offsets $0,e,\ldots,(d-1)e$, filling the gaps with zeros. Each complete $V$ yields one complete $v$ at mark $j$. At most $d$ copies of $V$ charge that occurrence. This gives positive lower frequency on every open arc at each mark by using a contained closed cylinder. The empirical mark masses and the early transient differ from their limiting contributions by $O(1/H)$. Take a common cluster of the marks and parameter before projecting. Its conditional parameter laws $\mu_j$ satisfy $T_*\mu_j=\mu_{j+1}$, with indices modulo $d$, by telescoping against marked test functions. The joint conditionals are $(\Phi_j)_*\mu_j$ on that same cluster. [Power-radix spacer precedent](../phase34/spacer-and-carry.md#word-frequencies-on-aligned-windows)

For fixed simultaneous words $w_i$, compute the open set

~~~math
\bigcap_i \Phi_{j,i}^{-1}(\text{interior}(I_{w_i}))
~~~

by cutting at rational endpoints. If nonempty, the joint word at mark $j$ has a positive lower frequency on the same windows. Use a closed source cylinder in this set with length at least the maximum component word length, followed by the spacer argument. If the set is empty, the joint word never occurs at that mark after the transient. The word hypothesis implies $x$ is irrational, so each orbit coordinate is irrational and avoids all cylinder boundaries. The criterion also applies to words at fixed nonnegative offsets by multiplying $a_i$ and $\gamma_{i,j}$ by the corresponding powers of $b$ and padding the source cylinder to cover the offsets. A product of full-support marginals on two or more coordinates gives positive mass to open rectangles disjoint from the finite union of these circle images, violating the exact joint law.

### Exact transition identity for a factor of three

Write $x=3y\bmod1$ and take base two. At each shift, the next two digits of $x$ differ exactly when $T^n y$ belongs to

~~~math
P_3=[1/12,1/4)\ \cup\ [5/12,7/12)\ \cup\ [3/4,11/12).
~~~

This is the inverse image of $[1/4,3/4)$ under multiplication by three. Let $C^{\rm start}$ count starts throughout the same window in both expansions. The mutually disjoint cylinders for `001`, `110`, `0111`, `1000`, `00011` and `11100` all lie within $P_3$. They give the finite row

~~~math
\begin{aligned}
C^{\rm start}(01;x)+C^{\rm start}(10;x)
\ \ge\
& C^{\rm start}(01;y)+C^{\rm start}(10;y)
-C^{\rm start}(010;y)-C^{\rm start}(101;y)\\
&+C^{\rm start}(0111;y)+C^{\rm start}(1000;y)
+C^{\rm start}(00011;y)+C^{\rm start}(11100;y)-1.
\end{aligned}
~~~

The words `001`, `110`, `010` and `101` partition the transitions in $y$ displaced by one start. This accounts for the endpoint allowance of one. The same row holds for complete counts with the same allowance. For $H\ge2$, the complete triples read all complete transitions in $y$ except the one at the first start, and every counted positive word gives a complete transition in $x$. For $H<2$ the complete row is trivial. At a common stationary cluster the endpoint allowance vanishes. The four new terms are a nonnegative refinement of the GF-77 pointwise dual. At $y=1/15=0.\overline{0001}_2$, hence $x=1/5$, the old lower row gives $1/4$ and the new row gives the exact transition proportion $1/2$.

There is also an exact stationary formula. Partition the interiors of the three intervals of $P_3$ into maximal half-open dyadic subintervals contained in those interiors. At each common stationary cluster, the $x$ transition mass equals the sum of the corresponding cylinder masses for $y$. The six cuts of $P_3$ are strictly preperiodic under doubling and have zero mass under any invariant measure. Indeed, invariance implies a cycle and its preimage have the same mass, so every point strictly preperiodic to that cycle has zero mass. For the symbolic formula, dyadic cylinders agree with their circle cells away from dyadic endpoints. Nonzero dyadic endpoints are also strictly preperiodic. Neither the cells in the sum nor the transition cells contain zero in their closures. [Phase 29 common-orbit and factor-three constraints](../phase29/distributional-constraint-synthesis.md)

## Lambert consequences

Fix $k,s_0\ge1$ and $7/12<\alpha\le1$. Put $Q=2^k$ and use observation radix $2^{s_0}$. For every fixed rational-affine image with nonzero slope of each following value, each fixed word occurs completely at least $cH$ times on every sufficiently late integral window $N^\alpha\le H\le N$, for some $c>0$:

- $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$.
- $E_+(Q)=\sum_{n\ge1}(Q^n+1)^{-1}$.
- $\sum_{(n,M)=1}(Q^n-1)^{-1}$ for fixed $M\ge1$, including $E_{\rm odd}(Q)$ for $M=2$.
- The mixed family in the Phase 34 proof, with indices squarefree outside a fixed nonempty finite set of primes.

GF-134 already gives the ordinary, signed and coprime-index cases in the observation radix. The mixed family follows from the separate Phase 34 midpoint construction using a marked prime in its finite exceptional set. Use the spacer inequality from the GF-131 proof to transfer its binary counts from the windows $(s_0N,s_0H)$ to the observation radix, including at $\alpha=1$. The padded affine certificate then applies to each family in that radix. A proportional late window fits in each sufficiently long prefix. The constants and onsets depend on the corresponding arithmetic input. [Phase 34 coefficient variants](../phase34/marked-lambert.md#exact-midpoints-and-coefficient-comparisons) · [Power-radix spacer inequality](../phase34/spacer-and-carry.md#word-frequencies-on-aligned-windows)

For concrete sums, the assertions apply to every nonzero rational scaling of every fixed tail $\sum_{n>h}(Q^n\pm1)^{-1}$, with $h$ fixed. The omitted terms are rational, including non-dyadic translations such as the first term for ordinary $Q=4$ or signed $Q=8$. Two further identities are

~~~math
E_{\rm odd}(Q)-E_+(Q)=E(Q^2),\qquad
E(Q)-E_+(Q)=2E(Q^2).
~~~

These follow from $1/(t+1)=1/(t-1)-2/(t^2-1)$ and deleting the even indices from the ordinary sum. The normalized gap $Z=(E_{\rm odd}(2)-E_+(2))/3$ equals $E(4)/3$. The binary pair $(E(4),Z)$ has a positive lower joint frequency of `01` in the first coordinate with `001` in the second, since $t\in(1/8,1/6)$ satisfies those cylinder conditions for $(3t,t)$. The pair with `00` in the first coordinate and `001` in the second is impossible since $3[1/8,1/4)$ misses $[0,1/4)$. The four added terms in the transition row each have positive lower frequency on the actual $Z$ windows. For signed $k\ge3$, GF-66 gives nonnormality in each fixed radix $2^{s_0}$ and GF-58 transfers it to each nonconstant rational-affine image. The positive-frequency transfer supplies disjunctivity of those same images. [Expansion atlas](../../docs/atlas/expansions.toml) · [GF-58 and GF-66](../../docs/registry/GF.toml)

### Squarefree-index Lambert values and discrepancy

On any sequence of windows with $H\to\infty$, the property that **every empirical circle cluster has infinite support** is rational-affine invariant. If a cluster of $y$ has finite support $S$, pass to a common cluster of $(u_n,v_n,c_n)$. Its $x$ marginal is supported on the finite set $\{t:pt\in qS-P\}$. The inverse affine map gives the converse. For $B=b^{s_0}$, the exact alignment relation is

~~~math
\lambda^{(b)}_{s_0N,s_0H}(y)
=\frac1{s_0}\sum_{j=0}^{s_0-1}(T_b^j)_*\lambda^{(B)}_{N,H}(y).
~~~

A finite-support aligned cluster therefore gives a finite-support cluster in the original radix.

For $x=E^*(2^k)$, GF-135 gives positive lower frequencies of every binary word $0^m1$ on the specified windows. Their closed orbit cells are $[2^{-(m+1)},2^{-m}]$. Given any finite set $F$, some such cell is disjoint from $F$, while its word frequency forces positive cluster mass on it. Every cluster of $x$ thus has infinite support. By the relation and alignment above, the same holds for every nonconstant rational-affine image in every fixed observation radix $2^{s_0}$ on every sequence of those moving windows. It holds for prefixes by the same argument from the positive lower prefix frequencies.

If discrepancy tended to one along a sequence of the stated windows, choose half-open arcs whose mass minus length tends to one, taking the complementary circle arc when the original discrepancy difference is negative. The lengths tend to zero and their masses to one. Along a subsequence their centers converge, forcing convergence of the empirical measures to a Dirac mass. This contradicts infinite support. Thus each rational-affine image of each $E^*(2^k)$ has $D^+<1$ in every fixed radix $2^{s_0}$, and the limsup over all windows $N^\alpha\le H\le N$ is also strictly below one for each fixed $7/12<\alpha\le1$. Only the positive laws for $0^m1$ are required. [GF-135 arithmetic input](../phase34/marked-lambert.md#one-sided-squarefree-residual)

An explicit gap in terms of a single source frequency follows from the same relation. For general $b$ and $B=b^{s_0}$, let $F_B$ be the fixed points of multiplication by $B$ on the circle. Choose $v=0^m1$ so that its closed source cell avoids the finite set $\{t:pt\in qF_B-P\}$. Let $\Delta>0$ be the circle distance from $p\overline I_v+P$ to $qF_B$. On a source window $(s_0N,s_0H)$ suppose $v$ occurs completely at least $c\,s_0H$ times. Set $\rho=\Delta/(2qb^{s_0-1})$. Each source hit at a shift $n=s_0j+i$ with $0\le i<s_0$ forces $T_B^j y$ to have distance greater than $\rho$ from $F_B$. Indeed, $T_b^i$ maps $F_B$ to itself and is $b^i$-Lipschitz, and multiplication by $q$ is $q$-Lipschitz. The arithmetic relation would otherwise contradict the separation by $\Delta$. At most $s_0$ source shifts use the same $j$, so at least $cH$ of the $B$-orbit points have distance greater than $\rho$.

For $H\ge3$ this gives

~~~math
D_H(\{B^N y\};B)\le 1-\min\left(c/2,\ 1/4,\ \rho\,\frac{B-1}{B+1}\right).
~~~

To verify it, put $\varepsilon$ equal to the displayed minimum. A larger discrepancy would give an arc $I$ of length less than $\varepsilon$ containing more than $(1-\varepsilon)H$ orbit points. There must be two consecutive points $u,Bu\bmod1$ in $I$, since at most $2\varepsilon H$ adjacent pairs can touch a point outside $I$. For each $t\in I$, the distance of $(B-1)t$ from zero is less than $(B+1)\varepsilon$, by comparing $t$ both to $u$ and to $Bu\bmod1$. Thus all of $I$ lies within distance $\rho$ of $F_B$, in conflict with the $cH$ points outside that neighborhood. The grid separation is rational and computable. The value of $c$ comes from the source word theorem.

For $k\ge2$, GF-132 also gives simple nonnormality of the original $E^*(2^k)$ in every base $2^{s_0}$, since it is the case $b=2$ of the weighted squarefree series. GF-58 transfers the resulting full nonnormality to all its rational-affine images. The resulting joint conclusion for those images is nonnormality with a strict upper discrepancy gap. [GF-132 proof](../phase34/spacer-and-carry.md#mean-digits-of-the-weighted-squarefree-lambert-family) · [GF-58](../../docs/registry/GF.toml)

## Countermodels

- **Simple normality within the full-support class.** Let $A_j$ be the first $j$ digits of a fixed binary normal expansion and concatenate $A_j(01)^{\lfloor j/2\rfloor}11$ for $j=1,2,\ldots$ to form $x$. The normal and alternating parts each occupy asymptotic proportion $1/2$. Boundaries affect only $O(j)$ starts of any fixed word width through stage $j$, against total length of order $j^2$. An incomplete final stage has negligible relative length. Thus $x$ is simply normal and every word has positive lower frequency. In the alternating parts, each tail approaches $1/3$ or $2/3$ from above, since the guard `11` is larger than the alternating continuation `01`. At distance $h$ digits from the guard the positive error is at most $2^{-h}$. The first digit of $3x$ is therefore zero in these parts except within a fixed distance of their ends. The $A_j$ parts generate Haar circle measure by the normal word frequencies, up to a fixed-width boundary loss in each part. The image of Haar under multiplication by three is Haar, so the first digit of $3x$ has mean $1/2$ on these parts in the limit. Overall, the proportion of ones of $3x$ tends to $1/4$, and $3x$ still has positive lower frequency for every word by affine transfer. This also refutes preservation of the frequency values.
- **Squarefree word data.** The stationary measure $\sum_{m\ge M}2^{M-1-m}\nu_m$, with $\nu_m$ uniform on the shift orbit of $(0^m1)^\infty$, gives positive mass to every word with at most one 1, zero mass to `11`, and mean one frequency strictly below $1/(M+1)$ for every chosen $M\ge1$. Its circle support is infinite. This is stationary feasibility with the word and mean restrictions, without an arithmetic identification. A full-word result for any rational-affine image of the squarefree series would give the full-word property for the original series by the inverse map.
- **Strict discrepancy alone.** At $x=1/3$ in base two the orbit consists of $1/3$ and $2/3$ with limiting weights $1/2$, so $D^+=2/3$. Multiplication by three gives the fixed orbit at zero with $D^+=1$. The squarefree transfer uses the stronger infinite-support condition. The Phase 34 full-support zero-dimension construction and simply normal signed-budget control remain compatible with the positive-word theorem. [GF-133 control](../phase34/word-frequency-control.md) · [GF-145 signed-budget control](../phase34/lambert-discrepancy.md#how-much-uniform-word-frequency-can-a-signed-budget-allow)

## Prior art and evidence

- D. D. Wall's 1949 Berkeley dissertation established rational translation and nonzero rational multiplication invariance for base-$b$ normality. The Berkeley catalog confirms the title and year. Doty–Lutz–Nandakumar prove and attribute the statement as Corollary 4.4. GF-58 is the kernel-verified source used here. The dissertation itself was unavailable for direct inspection. Manai's 2026 preprint quotes the rational-affine statement as (2.1) and characterizes the multipliers preserving normality of every normal point in Theorem 1.1. Its conclusions concern normality. [Berkeley record](https://math.berkeley.edu/topics/phd-year-1949) · [Doty–Lutz–Nandakumar, arXiv:cs/0602032v1](https://arxiv.org/pdf/cs/0602032v1) · [Manai, arXiv:2609.24665v1](https://arxiv.org/html/2609.24665v1)
- Doty, Lutz and Nandakumar's *Finite-State Dimension and Real Arithmetic*, Theorem 4.3 of that version, preserves both finite-state dimensions for every real input, fixed integer radix, rational translation and nonzero rational multiplier. Their finite-block entropy comparison and Bergelson–Downarowicz's Proposition 4.25 about lower and upper orbit entropies concern entropy values. Those values alone cannot detect support, as the full-support and periodic zero-dimension controls show. Bergelson–Downarowicz also state Rauzy's Theorem 3.12, which characterizes the translations preserving normality of every normal input as the deterministic numbers in that base. [Bergelson–Downarowicz, arXiv:2506.12929v1, Theorems 3.12 and 4.29 and Proposition 4.25](https://arxiv.org/html/2506.12929v1)
- Calude and Staiger's *Generalisations of disjunctive sequences*, Theorem 2.3(3)–(5), gives the forbidden-block decomposition, identifies the complement of disjunctivity with a union of nowhere dense automaton languages, and obtains porosity. The disjoint-block description is the symbolic antecedent of the finite cover above. The 1997 Calude–Priese–Staiger overview is listed as CDMTCS 063. Its complete PDF could not be fetched from the institutional archive in this check. The checked literature yielded no exact antecedent for the same-window rational-affine inequality for positive lower frequencies. Historical priority remains unresolved. [Calude–Staiger, Math. Log. Quart. 51 (2005), 120–128](https://www.cs.auckland.ac.nz/~cristian/crispapers/GenDisjunctiveSeq.pdf) · [CDMTCS archive index](https://www.informatik.uni-halle.de/arbeitsgruppen/theorie/publikationen/cdmtcs/)
- The arithmetic applications depend on Phase 34's marked-Lambert proof and the Phase 33 reconstruction. Mira Cult's claim 0002 at commit `149831943806a656c9efaa14cacbd9c915b2a2ba` is the antecedent for ordinary $E(2)$ with the short-window quantifier. The published comparison is the $7/12$ range discussed by Perelli–Pintz–Salerno, pp. 529–530. Captain Sude's separate v1.0.0 Theorem 1 gives the prefix lower guarantee $N\exp(-C_w(\log\log N)^3)$ for each fixed nonempty word $w$, which is sublinear. The affine results require no new prime estimates and use the proportional-count input through GF-134–135. [Pinned ordinary theorem](https://raw.githubusercontent.com/Mira-Cult/math/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/README.md) · [Phase 33 reconstruction](../phase33/mira-audit.md) · [Published prime estimate](https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0.pdf) · [Captain Sude v1.0.0](https://raw.githubusercontent.com/CaptainSude/erdos-borwein-disjunctivity/v1.0.0/paper/erdos-borwein-disjunctivity.tex)

The exact script on Hail checks 564 branch rows, 1,800 affine window inequalities, 72 rational arc checks, 1,188 complete joint-window inequalities and the period-four equality example. It covers terminating inputs, negative slopes and shifts, and translation denominators with a radix factor. Run it with no arguments for the checks, or run `python3 -B scripts/phase35_affine_transfer.py --certificate 2 1 3 0 3 1` for the `001` example, where the last two inputs are target length and integer index. The checks audit the finite construction. The written proofs and inherited analytic inputs establish the asymptotic conclusions. [Exact script](../../scripts/phase35_affine_transfer.py)

Suggested registry records, with identifiers assigned on integration:

- **Lean-supported paper proof**, principal. Rational-affine preservation of positive lower word frequencies on the same prefixes and moving windows, with the finite witness inequality and GF-134 applications. Lean checks a supplied certificate's implication and the existence proof is written.
- **Paper proof**, principal. Infinite-support preservation and strict discrepancy for all nonconstant rational-affine images of squarefree-index dyadic Lambert values, including a quantitative moving-window inequality. Arithmetic input GF-135, with nonnormality for $k\ge2$ via GF-132 and GF-58.
- **Paper proof**. Exact marked support and admissible joint words for affine coordinates, and the factor-three stationary transition identity and finite row. Related to GF-76, GF-77, GF-100 and GF-131. The rational arc verifier is **Finite certificate** evidence.
