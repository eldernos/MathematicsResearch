# What a finite convergence history determines

Two rational lower approximations to the same real can give different information about its binary digits. Here is one precise frequency theorem. At position $n$, let $P_n=\lfloor 2^n A_n\rfloor$ for a nondecreasing sequence of rational approximations with $0\le x-A_n\le 2^{-n-1}$. Its **innovation** is the observable integer $a_n=P_{n+1}-2P_n$. Use two such sequences, $A$ and $B$. Assume that, among the first $N$ starts,

- the lower limiting proportion of $a_n^A=2$ is at least $2/5$,
- the upper limiting proportion of triples $(a_n^B,a_{n+1}^B,a_{n+2}^B)$ equal to one of $020,021,100,101$ is at most $1/5$.

Then the limiting frequency of the output word $100$ is exactly $1/5$, and the limiting frequency of the digit $1$ is exactly $2/5$. Either hypothesis on its own permits frequency zero for $100$, and either on its own is compatible with simple normality. The rational number $20/31$ attains both bounds with distinct positive-tail schedules. The hypotheses involve only the two rational inputs. Section 5 gives the dual witnesses, endpoint bounds and arithmetic examples.

**Evidence.** The transfer theorems and realizations below are **Paper proof**. The exhaustive path checks and rational optimizations are **Finite certificate**. Applying the frequency theorem to a classical constant remains **Conditional** on proving both input laws for that constant. GF-76 supplies the kernel-verified certificate principle for stationary word distributions. Its existing implementation checks the finite programs here. The finite-state decoder and the sharp joint binary implication below also have kernel proofs integrated in this phase. [Calibrated decoder](../../NormalityChecker/ConvergenceDynamics.lean) · [Sharp joint theorem](../../NormalityChecker/CoupledInnovationCertificate.lean) [GF-76](../../docs/results.md#gf-76) · [Phase 29 proof](../phase29/distributional-constraint-synthesis.md) · [Reproduction script](../../scripts/phase30_convergence_certificates.py)

## 1. Floors on the convergence surface (A1 and A6)

Fix an integer $b\ge2$, rational partial sums $S_m\to x\in\mathbb R$, and indices $n,m\ge0$. All floors are mathematical floors, including at negative arguments. Write $P(n,m)=\lfloor b^nS_m\rfloor$, $X_n=\lfloor b^n x\rfloor$, $t_n=b^n x-X_n$, and $y_n=X_{n+1}-bX_n=\lfloor bt_n\rfloor$. Thus $y_0$ is the first fractional digit. At a radix rational these formulas give its terminating expansion. At any point the digit word $y_n\ldots y_{n+L-1}$ of integer value $v$ means $v/b^L\le t_n<(v+1)/b^L$.

The temporal increment $J(n,m)=P(n,m+1)-P(n,m)$ is signed. The spatial increment $B(n,m)=P(n+1,m)-bP(n,m)$ lies in $\{0,\ldots,b-1\}$ by the floor division algorithm. Subtract its definitions at two successive stages to obtain

$$
B(n,m+1)-B(n,m)=J(n+1,m)-bJ(n,m).
$$

For stages $u\le v$, set $J_{u,v}(n)=P(n,v)-P(n,u)=\sum_{m=u}^{v-1}J(n,m)$. Multiply the surface identity by the place values and sum over a rectangle. Cancellation of the intermediate floors gives

$$
\sum_{i=0}^{k-1} b^{k-1-i}\big(B(n+i,v)-B(n+i,u)\big)
=J_{u,v}(n+k)-b^kJ_{u,v}(n).
$$

The left side is the signed change in the integer represented by a $k$-digit block. In particular, for $n\ge1$ the digit at place $n$ changes **visibly** between $u,v$ exactly when $J_{u,v}(n)\not\equiv0\pmod b$. Counting visible changes at each step and comparing the two endpoint digits are different operations. For $b=2,n=1$, stages $0,1/2,1$ give two visible changes and equal endpoint digits. The single step $0\to1$ crosses two integer boundaries at that scale and changes no fractional digit.

**Crossing bands.** Put $\delta_m=b^n(x-S_m)$ at a fixed $n$. Then $P(n,m)=X_n+\lfloor t_n-\delta_m\rfloor$. If $\delta_v\le\delta_u$, the signed floor difference counts the integers in $(t_n-\delta_u,t_n-\delta_v]$. Equivalently,

$$
J_{u,v}(n)=\#\big((t_n+\mathbb Z)\cap[\delta_v,\delta_u)\big).
$$

Reverse the stages and negate the count for an upward error jump. This proof works for signed terms, arbitrarily large jumps and nonconsecutive stages. For $0\le\delta_v\le\delta_u\le1$ it becomes the single indicator $[\delta_v\le t_n<\delta_u]$, where brackets denote $0$ or $1$. Arrival *at* the boundary counts. Departure from an already reached boundary does not. Equal errors give the empty band.

Suppose from stage $u$ on that $\delta_m\downarrow0$ and $\delta_u\le1$. If $t_n<\delta_u$, the last unit crossing is at the first $v>u$ with $\delta_v\le t_n$, when such a stage exists. The pre- and post-crossing errors bracket $t_n$ with these same half-open endpoints. If $t_n>0$, the crossing occurs in finite time. At $t_n=0$ it requires actually reaching $x$. Strict lower approximations to a radix rational can leave a permanent one-unit deficit at every sufficiently fine scale even though the sums converge. If $t_n\ge\delta_u$, the integer prefix is already correct at $u$. On any monotone segment the accumulated number of unit boundary crossings is its net increment. For signed histories the total number counted with multiplicity is $\sum_m|J(n,m)|$, which can exceed the net increment.

For signed sums this last-crossing description can fail even at fixed precision. The rational stages $S_m=1+(-1)^m b^{-m-2}$ tend to $1$. At each fixed $n\ge1$ their prefixes eventually alternate between $b^n$ and $b^n-1$. The digit at that place changes infinitely often. Away from a boundary, convergence alone eventually puts all stages in the limit prefix cell.

**Error normalization.** An observation indexed by a particular summand is the occupation of its own moving error band. Holding the same partial sum for another stage changes the time index. Splitting a positive rational summand into $q$ equal rational pieces partitions its band into $q$ disjoint half-open bands. The crossing count over their union stays the same. In the unit regime, for deterministic bands $[l_n,u_n)$ one can quantify the information in the calibration. Suppose $|\delta_v-l_n|\le\eta$ and $|\delta_u-u_n|\le\eta$ at every sampled $n$, and all actual and intended bands lie in $[0,1]$. The indicator for a crossing can differ from $[l_n\le t_n<u_n]$ only when $t_n$ is within $\eta$ of one of the two endpoints. The empirical number of such visits bounds the total error, even with atoms at endpoints. A fixed band therefore measures an intrinsic orbit interval if the errors are exact. Normality alone gives no independence from arbitrary position-dependent endpoints. Subdividing terms and then choosing the substep by the unknown $t_n$ would merely recover that point from the choice. Independent schedules and estimates for their rational observations are needed for a predictive argument.

## 2. Calibrated frontiers and signed errors (A2 and A3)

For a positive series use a certified upper bound $U_m$ on its remaining sum. For instance, take the first $m$ with $U_m\le b^{-n-1}$, assuming the bound tends to zero. These first stages are nondecreasing because the thresholds are nested. A fixed-offset rule, an arithmetic block endpoint, or stages chosen separately in two expansions work whenever each stage satisfies its own tail condition and the resulting approximations are nondecreasing. The two streams need only align at digit position $n$. Skipped precision levels may reuse a single stage. A small bound at a few sampled positions establishes only the corresponding finite statements.

For $A_n=S_{m(n)}$, let $r_n=b^n(x-A_n)$, $P_n=\lfloor b^n A_n\rfloor$ and $c_n=X_n-P_n$. Two identities valid for every real approximation are

$$
c_n=\lceil r_n-t_n\rceil,\qquad y_n=a_n+c_{n+1}-bc_n,\qquad a_n=P_{n+1}-bP_n .
$$

The first follows by flooring $X_n+t_n-r_n$. The second follows by subtracting the two integer-prefix relations. The state $c_n$ is the outstanding prefix difference. Its value contains no count of earlier flips.

**Lower monotone transition theorem.** If $A_{n+1}\ge A_n$ and $0\le r_i\le1/b$ at both adjacent scales, then $c_i=[t_i<r_i]\in\{0,1\}$. Equality $t_i=r_i$ gives state zero. In state one $t_i<1/b$, hence $y_i=0$. Monotonicity gives $P_{n+1}\ge\lfloor b^{n+1}A_n\rfloor\ge bP_n$. If $c_n=0$ then $a_n=y_n-c_{n+1}\le b-1$. If $c_n=1$ then $a_n=b-c_{n+1}$. The full list of edges, written as (state, innovation, next state, output), is

$$
(0,j,0,j)\ (0\le j\le b-1),\quad
(0,j,1,j+1)\ (0\le j\le b-2),\quad
(1,b-1,1,0),\quad (1,b,0,0).
$$

Every listed innovation lies in $\{0,\ldots,b\}$. A low symbol $j<b-1$ pins the incoming state to zero. The high symbol $b$ pins both states to $(1,0)$ and outputs zero. The neutral symbol $b-1$ copies the state. Thus the first nonneutral symbol following a neutral run resolves the state throughout that run. An already known state also resolves neutral symbols forward. A low symbol generally leaves two possibilities for the outgoing state.

Both calibration and monotonicity matter. In binary take $x=3/2,A_0=3/4,A_1=x$. The weaker bound $r_0<1$ permits $a_0=3$. With $x=1,A_0=1,A_1=3/4$ both errors satisfy the sharp lower bounds but a negative term gives $a_0=-1$.

**Signed or two-sided frontiers.** Given rational enclosures $l_n\le r_n\le u_n$, the state lies between $\lfloor l_n\rfloor$ and $\lceil u_n\rceil$, inclusive. Indeed $r_n-1<r_n-t_n\le r_n$ and $t_n\ge0$. A uniform bounded interval gives a finite graph using the digit identity and these bounds. Retain finer restrictions from the actual enclosures when known. For the symmetric schedule $|r_n|\le1/b$, the states are $-1,0,1$. State $1$ requires $t_n<r_n$ and outputs zero. State $-1$ requires $t_n\ge1+r_n$ and outputs $b-1$, including equality. State zero allows all digits. For each allowed pair $(c,y)$ and every $c'\in\{-1,0,1\}$ insert an edge with innovation $y+bc-c'$. This gives innovations in $[-2,b+1]\cap\mathbb Z$ with both extremes attainable. At a negative step, dropping an edge merely because its innovation is negative would discard a valid realization.

These graphs are exact for **finite raw observations** under the stated universal hypotheses. To realize a lower-monotone path of length $h$, take the rational with its indicated $h$ output digits and a zero tail. Declare $P_i=X_i-c_i$ including the terminal vertex. The values

$$
A_i=\max\{x-b^{-i-1},\ P_i/b^i\}\qquad(0\le i\le h)
$$

are rational. Both arguments of the maximum are nondecreasing because $a_i\ge0$. The maximum lies below $(P_i+1)/b^i$ when $c_i=0$ by the definition of $X_i$. When $c_i=1$, this strict upper bound follows from $t_i<1/b$ (also true at the terminal zero tail). Thus every required floor and calibration holds. Continue with $A_i=x$ for $i>h$. For a signed path choose the same output prefix and terminal fractional part $t_h=(b-1)/b$ if $c_h=-1$, otherwise $0$. Set $A_i=x-c_i b^{-i-1}$. The digit restrictions give the required floors, including the closed lower threshold for state $-1$. A path on a product of lower graphs with identical output is realized by the first construction in each coordinate using the *same* $x$. These existence constructions use selected digits to prove sharpness of an information bound. The predictor below takes only the observed rational data as input.

## 3. Finite observations and identifiable words (A3 and A4)

Fix the information supplied to a decoder. A word is **identifiable** if every realization of that information has the same word. Visibility of a temporal change, as defined in Section 1, involves two observable finite stages. Identifiability of the limit word may require additional stages.

For a target length $L\ge1$, lookahead $R\ge0$, and start $n$, read precisely $a_n,\ldots,a_{n+L+R-1}$. Begin with every possible initial state, and with the empty output. For each observed symbol follow all edges with that label, append the output for the first $L$ steps, and keep the resulting state and word together. Let $W_{n,L,R}$ be the set of surviving words after discarding the terminal states. Induction on the number of symbols read proves equality with the set of path projections. An empty set diagnoses inconsistent input and certifies nothing. For genuine observations the path of actual corrections belongs to the set. The realization theorem proves equality with all possible words when *only* these raw symbols and the lower monotone hypotheses are supplied. Absolute prefix origins can be restored by a translation and change of scale. For a specified arithmetic series, additional arithmetic relations can shrink the set.

In the lower case it even contains at most two words. If $s=\sum_{i=0}^{L-1}a_{n+i}b^{L-1-i}$, the word integer is

$$
v=s+c_{n+L}-b^L c_n\equiv s+c_{n+L}\pmod {b^L}.
$$

Thus any two candidates are neighbors modulo $b^L$. A nonneutral anchor in the last $R$ symbols pins $c_{n+L}$ by backward propagation through the preceding neutrals in that suffix. This suffices for uniqueness. The edge test can succeed earlier, for instance when the last output edge has raw label $b$. A finite all-neutral window admits exactly the two words $0^L$ and $(b-1)^L$, realized by its two constant state paths. Choosing a default end state would make some such finite certificates false. If all *infinitely many* future symbols are known to be neutral, the all-$(b-1)$ tail is excluded by the canonical floor convention. No finite number of neutral observations establishes this infinite premise.

When the actual rational approximants and closed tail intervals are part of the observation, one can instead intersect their certified intervals for $x$. For $I=[h,k]$ nonempty, the complete set relative to that enclosure alone consists of

$$
\{j\bmod b^L:\ \lfloor b^{n+L}h\rfloor\le j\le\lfloor b^{n+L}k\rfloor\}.
$$

Every intermediate integer occurs because flooring a real interval cannot skip a value. A singleton at a rational endpoint is included. For an exclusive upper endpoint use $\lceil b^{n+L}k\rceil-1$ in its place, with $h<k$. Intersections with graph predictions are sound. Enclosures, raw labels, and a limiting digit stream obtained by another method are different inputs. In particular, validation against independent enclosures of the limit does not enter the raw predictor.

## 4. Counts, missing data and order of limits (A4)

Count overlapping words at the $N$ starts $0,\ldots,N-1$, permitting a word to extend past the last start. If $M$ consecutive innovations starting at zero are available, the number of complete windows is $K=\min(N,\max(0,M-L-R+1))$. Write $E=N-K$. Among those $K$ starts let $C_w$ count sets equal to $\{w\}$, $P_w$ sets containing $w$, and $U$ sets of size at least two. Empty sets require resolving the inconsistency first. For the actual count $T_w$,

$$
C_w\ \le\ T_w\ \le\ P_w+E\ \le\ C_w+U+E,\qquad
\sum_{|w|=L} C_w=K-U .
$$

These follow one start at a time, allowing every unread or unresolved start to favor the target in the upper bound. $P_w$ often improves the upper bound by excluding $w$ even at a nonsingleton start. No independence or simultaneous attainability of all individual upper bounds is needed. If the data budget is $N$ symbols, $E\le L+R-1$. If one counts only words wholly inside the first $N$ *digits*, at most $\min(N,L-1)$ of the $N$-start occurrences are dropped. The two endpoint conventions should not be added together unless both restrictions apply.

Arbitrarily many distinct certificates for $w$ imply infinitely many occurrences. A positive lower limit of $C_w/N$ gives that same positive lower bound for its frequency. Even with positive unresolved density the upper and lower bounds remain valid. If $p$ is a proposed frequency, put $u=(U+E)/N$ and let $h_w=C_w/(N-U-E)$ when at least one start resolves. The true frequency is $(1-u)h_w+u z$ for some $z\in[0,1]$. Consequently its error from $p$ is at most $(1-u)|h_w-p|+u\max(p,1-p)$. Apparent balance on the resolved subset alone does not control the rest.

For a two-sided limiting transfer, fix $L$. Suppose for every word of that length, with $C_w=C_w(N,R)$ and $u=u(N,R)$,

$$
\lim_{R\to\infty}\limsup_{N\to\infty}
   |C_w(N,R)/N-b^{-L}|=0,\qquad
\lim_{R\to\infty}\limsup_{N\to\infty}u(N,R)=0 .
$$

Then $T_w(N)/N\to b^{-L}$. For a given tolerance choose one fixed $R$ making both inner upper limits small, then take all sufficiently large $N$ at that $R$ in the count inequalities. The same conclusion holds with the corresponding convergence for $h_w$ and $u$. For all $L$ this gives base-$b$ normality. Quantitative moduli for the two estimates give effective moduli by that same choice of $R$ followed by $N$. A simple bound for unresolved fraction is the fraction whose last $R$ raw symbols are all neutral, plus $E/N$ for unread windows. Pointwise eventual resolution need not make this fraction small uniformly over distant starts. For example, put isolated anchors at square positions, with intervening neutral runs of unbounded length. Such raw sequences can be made genuine by taking the canonical binary digits with zeros at squares and ones elsewhere and truncating one extra bit at each stage. Then $P_n=X_n$ and the innovations equal those digits. Every fixed start eventually sees an anchor, while at fixed $R,L$ a proportion tending to one of the windows is all neutral. This gives a concrete failure of the reversed limit order.

## 5. Coupled graph and rational duals (A5 and G2)

For two lower frontiers of the same $x$, take pairs of edges from Section 2 with the same output digit. A product edge records the two states before and after, its pair of observable innovations, and one common digit. For example, observations implying unequal digits in the two components are infeasible. Relative prefixes, signs of increments, or other independently certified arithmetic marks can restrict the vertices or edges further. One may also project onto either input coordinate, retaining all paths consistent with that record. Intersecting two sets of separately guessed digits loses the requirement that the *entire* common output agrees throughout the window.

For a two-step binary example, the raw word $00$ on $A$ permits $00$ or $01$. The raw word $01$ on $B$ permits $01$ or $10$. Together they certify $01$ immediately. Its two state paths are $0,0,1$ and $0,0,0$, respectively. Both follow the same output and Section 2 constructs monotone rational realizations. Neither input identifies the two-digit word by itself.

For two signed frontiers, a common finite output also needs a common terminal tail. In the symmetric signed graph, opposite nonzero terminal states require incompatible terminal phases. Discard such paths. Otherwise choose the terminal phase $(b-1)/b$ if a terminal state is negative, and zero if neither is negative. For general narrower residual enclosures the coarse graph is only an outer bound: the binary word of raw labels 21 can be graph-legal while impossible when both residuals are fixed at $1/4$. Exactness statements about all finite paths above concern the lower monotone graph or the single unrestricted symmetric signed graph, with their specified calibration. The lower two-frontier certificate below uses a common zero terminal phase.

For statistics depending on $k\ge1$ edges, put one nonnegative variable $p_e$ on each legal $k$-edge path. Impose unit total mass and equal incoming/outgoing mass for each $(k-1)$-edge path (each state if $k=1$). An empirical path of $N$ successive starts has exactly its endpoint imbalance divided by $N$, so every subsequential stationary limit satisfies these rows. Conversely a stationary flow on this finite graph is a convex combination of normalized directed cycles, by successively subtracting a minimal mass around a positive-mass cycle. This gives the exact stationary graph relaxation. An extremal flow can require additional proof of realizability by a particular prescribed series. No Markov hypothesis on its orbit enters the argument.

Give a path $e$ rational input observables $g_j(e)$ and objective $F(e)$, for instance the indicator that its common output equals a word. To minimize the mean of $F$ impose $\sum_e p_e g_j(e)\ge\alpha_j$. Negating $F$ computes a maximum. A GF-76 lower dual consists of an offset $q$, multipliers $\lambda_j\ge0$, and a rational vertex potential $V$ such that, for every path,

$$
F(e)\ \ge\ q+\sum_j\lambda_j(g_j(e)-\alpha_j)
            +V(\mathrm{end}\,e)-V(\mathrm{start}\,e).
$$

Along $N$ starts, the last term sums to $V_N-V_0$. Thus the frequency bound loses at most $(\max V-\min V)/N$ in addition to any shortfall in the *observed* input means. For data censored at the right edge, use the complete starts or apply Section 4's unread-start errors to each bounded observable. The script builds the incidence rows and sends them to the Phase 29 rational simplex and independent primal/dual verifier. [Exact solver and verifier](../../scripts/phase29_constraint_synthesis.py) · [Kernel-verified word-distribution principle](../../NormalityChecker/ConstraintSynthesis.lean)

### The binary certificate

Let $H_i=[a_i^A=2]$ and let $U_i$ indicate that the three raw symbols of $B$ permit the output $101$ in the graph. This is an *upper* indicator for $101$. It is computed solely by testing membership in $\{020,021,100,101\}$. To check this list by hand, the first and third incoming states of an edge path outputting $101$ must be zero. If its middle state is zero the first two labels are $10$, and if its middle state is one they are $02$. The last label can be $0$ or $1$ in either case. All four choices occur.

Write $[v]_i$ for the common output word indicator, $W_i=[100]_i$, $T_i=[10]_i$, and $c_i=c_i^A$. Entrance $0\to1$ in the first component requires $y_i=1$ and $y_{i+1}=0$. Exit $1\to0$ is exactly $H_i$. Hence

$$
T_i\ge H_i+c_{i+1}-c_i,\qquad W_i=T_i-[101]_i\ge H_i-U_i+c_{i+1}-c_i .
$$

For the upper dual set $\psi_i=[00]_i-y_i$ and $\Phi_i=\psi_i-2c_i$. Partition binary pairs into their four types, using $[01]_i-T_i=y_{i+1}-y_i$ and $[00]_{i+1}=W_i+[000]_i$. Substitution gives the exact identity

$$
W_i+2T_i+[11]_i+[000]_i=1+\psi_{i+1}-\psi_i.
$$

Substitute the bound on $T_i$ and discard the two nonnegative indicators to get $W_i\le1-2H_i+\Phi_{i+1}-\Phi_i$. The bounds $0\le c_i\le1$ and $-2\le\Phi_i\le1$ hold because $c_i=1$ forces $y_i=0$. For totals over any $N\ge1$ consecutive, fully observed starts,

$$
\sum H_i-\sum U_i-1\ \le\ \#100\ \le\ N-2\sum H_i+3.
$$

These are explicit integer duals. For the lower bound the rows are $H$ and $-U$, the multipliers are $(1,1)$ and the potential is $c$. For minimization of $-W$ the multipliers are $(2,0)$ and the potential is $-\Phi$. All quantities other than the bounded endpoint potentials on the right of the summed certificate can be read from the two innovation streams.

The digit itself has a finite count bound. Indeed $y_i=T_i+[11]_i$ lies between $T_i$ and $1+\psi_{i+1}-\psi_i-W_i-T_i$. Substituting both lower bounds above gives

$$
\sum H_i-1\ \le\ \#1\ \le\ N-2\sum H_i+\sum U_i+3.
$$

If $\liminf\overline H_N\ge2/5$ and $\limsup\overline U_N\le1/5$, these sandwiches give $\overline W_N\to1/5$ and digit-one frequency $2/5$, hence simple nonnormality. Here a bar is the average over the first $N$ starts. The upper identity also gives $\limsup\overline T_N\le2/5$, while the entrance inequality gives $\liminf\overline T_N\ge2/5$. Averaging the identity again gives $\overline{[11]}_N+\overline{[000]}_N\to0$.

The same argument gives explicit constraints on extreme interval discrepancy. The orbit spends asymptotically zero time in $[0,1/8)$ and $[3/4,1)$ by the $000$ and $11$ conclusions. Their complement $[1/8,3/4)$ gives $D^-\ge3/8$. For the other direction, each $100$ occurrence places $t_i$ in $[1/2,5/8)$ and $t_{i+1}$ in $[0,1/4)$. Each arc contains at least $\#100-1$ of the first $N$ points. A circle interval shorter than $1/4$ misses one entire arc because their separations in both directions are at least $1/4$. Its mass excess is at most $1-(\#100-1)/N$. For intervals at least $1/4$ long the excess is at most $3/4$. Applying the same argument to complements bounds deficits too. Thus $D^+\le4/5$. [Discrepancy convention](../../docs/research-objectives.md#definitions)

### Sharp arithmetic examples and separate insufficiency

For a rational $x$ and periodic positive rationals $s_i\le1/2$ with $s_{i+1}\le2s_i$, start a series at $A_0=x-s_0$ and add $(2s_i-s_{i+1})/2^{i+1}$ at step $i$. These rational terms are nonnegative. Telescoping gives the limit $x$ and scaled remaining error $s_i$. Thus one may compute every observation by the term recurrence.

1. **Equality with different streams.** Take $x=20/31$ and repeat the schedules $(1/2,1/2,1/2,1/2,1/4)$ for $A$ and $(1/2,1/4,1/2,1/2,1/2)$ for $B$. The five orbit numerators modulo $31$ are $20,9,18,5,10$. The output is periodic $10100$. The first input repeats $02020$ and the second repeats $10012$. Per five starts $A$ has two high symbols, $B$ has one possible-$101$ triple, and the output has one $100$. Interchanging the observation roles fails on this very example. $A$ has two possible-$101$ triples, and $B$ has only one high symbol. Thus neither of these frontiers meets both input bounds on its own.
2. **First row alone.** For $x=2/3$ and $s_i=1/2$, the output repeats $10$ and the input repeats $02$. The high frequency is $1/2$, the number is simply normal in binary, and $100$ never occurs.
3. **Second row alone.** Take $x=1$ with $s_i=1/2$. The raw stream is all neutral, every output digit is zero, and $U_i=0$. Even simple normality is compatible with the second row. For $x=1/9$ and $s_i=1/18$, the orbit stays at least $1/9$ from zero, so every correction state is zero. Both input and output repeat $000111$. There is one possible-$101$ triple per six starts.

Consequently the stationary graph minimum and maximum with both rows are each $1/5$, and both separate minima are zero. The explicit series attain the extrema relevant to those three programs, so relaxing to stationary graph flows costs nothing in these examples. In particular, the exact frequency conclusion uses information beyond the identity that the two sequences have a common sum.

The two frequency rows are logically complementary; separate frontiers are one way to obtain them. A constant-residual schedule at the same rational $20/31$ can satisfy both. The sharp certificate itself does not prove that two different series are necessary to establish those bounds. [Independent reconstruction](reviews/decoder-certificates.md)

## 6. Invariants and gauges (A7)

For any frontiers of the same $x$ put $g_n=P_n^A-P_n^B$. Then

$$
g_n=c_n^B-c_n^A,\qquad a_n^A-a_n^B=g_{n+1}-bg_n .
$$

Substitution into the output relation cancels $g$. Equivalently, over $k$ places the weighted innovation difference equals $g_{n+k}-b^k g_n$. This is GF-59's bounded carry gauge with the sign fixed by our prefix convention. The output digits, limit word counts, and visits to a prescribed orbit interval are intrinsic. The raw labels, counts of high or neutral symbols, number of substeps, unresolved density at a given raw lookahead, and crossing-time distribution ordinarily depend on the representation. At an individually calibrated position, $g_n=1$ identifies $c_n^B=1,c_n^A=0$ from **two rational floors** and therefore forces $y_n=0$. More precisely $r_n^A\le t_n<r_n^B$. Reversing $A,B$ treats $g_n=-1$. Equal prefixes only imply equal states. The two neutral loops show why observing equality alone can leave a finite window unresolved. [GF-59 and its gauge convention](../phase27/expansion-atlas-and-equivalence.md)

For example, at $x=1$ the already exact approximation $A_n=1$ gives $c_n=0,a_n=0$. The strict lower frontier $B_n=1-b^{-n-1}$ gives $c_n=1,a_n=b-1$ at every position, with identical final digits. For the converse informational obstruction, any two alleged new constraints which are merely the displayed gauge identity and its telescoping sum have no extra force. Taking identical streams satisfies them for every $x$ that admits lower rational frontiers, including numbers with an omitted digit. Dyadic or base-$b$ truncations one place beyond the required precision supply such frontiers for any $x$ as an existence construction. Independent recurrence or tail arguments must establish an *observable law* such as the two rows in Section 5 to exclude these models.

## Reproduction

From the repository root, run

~~~sh
python3 scripts/phase30_convergence_certificates.py
~~~

The check constructs rational realizations of 1,438 lower four-edge paths over bases 2, 3 and 4, compares their exact word images with the raw decoder including infeasible and neutral windows, and tests signed paths and rational endpoint crossings. It enumerates the 158 common-output binary three-edge paths and verifies each column of both displayed duals. The Phase 29 simplex and its independent rational verifier check both separate minima and both joint extrema. The rational controls are independently generated from their summands. Exact limit digits are used only on the verification side. These finite computations check the constructions and examples. Uniform input-frequency estimates for classical series remain open.
