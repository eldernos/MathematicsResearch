# A single odd-logarithm selector with effective exponent two for rational images

**Paper proof.** There is a deterministic computable partition of the positive odd integers into labels, with class-zero sum

$$
X=\sum_{\lambda(m)=0}\frac{2}{m3^m}.
$$

For every nonconstant $R\in\mathbb Q(t)$, $R(X)$ is defined and has irrationality exponent two. From $R$ and rational $\varepsilon>0$ one can compute an integer $q_0$ such that

$$
|R(X)-p/q|>q^{-2-\varepsilon}\qquad(q\ge q_0,\ p\in\mathbb Z).
$$

For every base $b\ge2$ and every finite list of distinct positive powers, the corresponding tuple of powers of this same $X$ is jointly normal in base $b$. In particular $(X,X^2)$ has the simultaneous overlapping word law in each base. The selector takes no expression, base, degree or denominator threshold as an input. Its labels through numerical slot $m$ take at most $m^{7+o(1)}$ bit time and $m^{2+o(1)}$ space under the arithmetic model below. [Selector and finite checker](guarded.py) · [Earlier fixed rule](Fixed.md) · [Exact fixture](expected.txt)

## 1. Exact selection rule

Write $a_m=2/(m3^m)$ and $U_m=9a_m/8$. For odd $m$, the sum of all odd weights from $m$ on is at most $U_m$ because $a_{m+2}<a_m/9$. Before slot $m$ let $S$ be the exact disclosed class-zero sum. Every possible completion is in $I_m=[S,S+U_m]$. These closed intervals nest along any history, since $a_m+U_{m+2}<U_m$. Their lengths tend to zero. This gives exact rational enclosures of $X$, with no digit oracle.

Use the [Early shell schedule and scores](../../phase86/Selection/Early/selector.py), including exact lexicographic tie-breaking. Slot 1 is zero. The first width-three block, starting at 9 in shell 2, is the fixed permutation $(2,1,0)$. This initializes an identifiable new history. Other blocks below shell 216 take their ordinary Early choice. From shell $r=216$ on write

$$
N=3^r,\quad K=\lfloor\sqrt[3]r\rfloor,\quad w=\lfloor K/3\rfloor,\quad B=\lfloor N/w\rfloor.
$$

Shell $r$ uses the $N$ odd slots from $N$ through $3N-2$, in $B$ complete width-$w$ blocks and one fixed increasing remainder. At block rank $\lfloor jB/r\rfloor$, $0\le j<r$, offer a guard for expression index $i=v_2(j+1)$. These are distinct ranks since $B\ge r$. Designate indices 0, 1 and 2 for $t$, $t^2$ and $1/(1-t)$. Index 3 is empty. For each $i\ge4$, strip the leading one from the binary numeral for $i-3$ and parse the rest as concatenated unary numbers $1^k0$. The first number gives the numerator coefficient count minus one. The rest gives the concatenated numerator and denominator coefficients in increasing degree order, with signed code $2a$ for $a\ge0$ and $-2a-1$ for $a<0$. Require at least one coefficient per polynomial. Skip invalid codes, zero denominators as polynomials, and pairs $P,Q$ with $W=P'Q-PQ'$ identically zero. Every nonconstant rational function has an integer pair in this enumeration, after clearing scalar denominators. A common polynomial factor is allowed.

An offered expression $R=P/Q$ comes with a finite test on $I_m$. If its index has no saved certificate, evaluate interval Horner enclosures for $Q$ and $W$ with exact interval addition and multiplication. Require that both exclude zero. Write $d,D$ for the minimum and maximum magnitudes in the $Q$ enclosure and $h,H$ for those in the $W$ enclosure. Save

$$
c=\min(1,h/D^2),\qquad C=\max(1,\lceil H/d^2\rceil).
$$

This gives $0<c\le |R'|\le C$ on the whole parent interval, which is pole-free. An index keeps its first certificate and uses it on all later offers, since the parent intervals nest. If the test fails, use the ordinary minimum score. A pole or a critical point anywhere in the parent forbids certification there. Interval overestimation can also postpone certification. An identically constant output offers no guard. A derivative with negative sign is allowed throughout. Invalid and unoffered blocks use the ordinary minimum. All operations are finite, and all scores use the actual previous labels. The auxiliary law used to compute a score independently resamples the appropriate future blocks even if those blocks have guard reservations.

### Guard with a certified derivative

At a certified block starting at $m$, the only candidates are $(0,1,2,\ldots,w-1)$ and $(1,0,2,\ldots,w-1)$. Their class-zero enclosures are

$$
J_0=[S+a_m,S+a_m+U_{m+2w}],\qquad
J_1=[S+a_{m+2},S+a_{m+2}+U_{m+2w}].
$$

Both lie in $I_m$. Their gap is $a_m-a_{m+2}-U_{m+2w}>7a_m/8$, using $w\ge2$ and $U_{m+2w}\le a_m/72$. The image of each closed interval is obtained by evaluating $R$ at its endpoints and sorting the two values. The constant sign of $R'$ and the mean value theorem give an image gap greater than $7ca_m/8$, even when the order reverses. The parent image has length at most $9Ca_m/8$.

Set $g=ca_m/4$ and $Q_m=\lfloor(2Ca_m)^{-1/2}\rfloor$. Enlarge the parent **image** by $g$ on each side. Its length is at most $(9C/8+c/2)a_m<2Ca_m$. If $Q_m>0$, distinct reduced fractions of denominators at most $Q_m$ are separated by at least $1/Q_m^2\ge2Ca_m$. Thus at most one such fraction belongs to the enlarged closed image. If there is none, choose candidate 0. Otherwise choose the candidate whose closed image is farther from the fraction, resolving ties in favor of candidate 0. The gap exceeds $2g$, so at least one candidate has distance strictly greater than $g$. Fractions outside the enlarged interval already have distance strictly greater than $g$ to the parent. With either choice, all continuations satisfy

$$
|R(X)-p/q|>ca_m/4\qquad (p\in\mathbb Z,\ 1\le q\le Q_m).
$$

This covers unreduced fractions by reduction, and the statement is empty when $Q_m=0$. The cap uses an integer square root of $\lfloor1/(2Ca_m)\rfloor$. To locate the threatened fraction, find one with minimum denominator in the enlarged closed rational interval $[L,U]$. If it contains the integer $\lceil L\rceil$, use it. Otherwise subtract $k=\lfloor L\rfloor=\lfloor U\rfloor$ and invert to $[1/(U-k),1/(L-k)]$. If a reduced result there is $A/B$, return $(kA+B)/A$. After the first inversion the intervals are positive. On a positive interval containing an integer, $\lceil L\rceil$ minimizes both positive numerator and denominator. Positive translations and inverse steps preserve the two minimizers together, since both components in $(kA+B,A)$ are nondecreasing in each component for $k\ge0$. A possibly negative first translation still preserves the denominator minimum. Each endpoint follows its Euclidean algorithm with the tracks exchanged under inversion, so the procedure terminates. Closed endpoints, singleton intervals and integer images are included.

## 2. Normality on the guarded history

Use [LS-44 §§1–6](../../phase85/Efficient/README.md) for the finite families, phase rounding, restored means and real-frequency mesh. The score budget below applies to **any** replacement of at most $r$ block choices at each shell $r\ge216$, including choices depending on the disclosed past and failed certificates. The initial shell-2 permutation only changes the finite past. The Late Early scores admit $\max(w,3)$ columns rather than $w$ so the earlier labels enter every phase. The width-two enlargement is finite. A fixed test for the columns $v_0=1$, $v_i=0$ for $i\ge1$ appears in every sufficiently late shell, including every fixed regularized rational template, frequency and base. Later choices are absent from the auxiliary averaging law.

For clarity, for each retained observation $n$, write $Z_n$ for its rounded phase and $Y_n=Z_n-\mathbb E[Z_n\mid\mathcal F_{s_n}]$, with $s_n$ the number of blocks visible at the lower cut. At each node $\mathcal F_j$ reveals its first $j$ whole blocks. For a test and grid prefix, use the forecast of the corresponding sum of $Y_n$ given $\mathcal F_j$. It changes only when $s_n<j\le t_n$, with $t_n$ the upper disclosure count. This follows from the tower law for $j\le s_n$ and the fixed upper observations for $j>t_n$. At $j=s_n+1$ the increment is still a difference of conditional means of $Z_n$, with the lower-field mean computed afresh. The LS-44 cuts affect at most $8K$ starts per test and the increment for a start has modulus at most 4. For $T'$ test and grid-prefix pairs, the vector increment has norm at most $d_* =32K\sqrt{T'}$. The uniform child mean vector equals the parent vector, so the minimum-score child has squared norm at most the parent squared norm plus $d_*^2$. Any forced child has norm at most the parent norm plus $d_*$. Starting from zero, induction bounds the norm by $d_*(\sqrt{g_0}+f_0)$ after $g_0$ greedy and $f_0$ forced moves. The induction uses $\sqrt{(s+f)^2+1}\le\sqrt{s^2+1}+f$ for $s,f\ge0$.

Since $B\le 5N/K$, $f_0\le r$, and $T'=\exp(O(r^{2/3}\log r))=N^{o(1)}$, every true centered retained prefix has normalized modulus at most

$$
e_r=\sqrt{5120T'K/N}+\frac{32Kr\sqrt{T'}}{N}
+\frac{4}{N}\left\lceil\frac{5N}{32r}\right\rceil+\frac{130}{D_r},
$$

where $D_r$ is the least power of two at least $4096r$. The last terms cover interpolation between grid prefixes and the true-versus-rounded centered errors. In particular the guard cost is charged to the **vector norm** as $32K r\sqrt{T'}$, and $e_r$ tends to zero. The bound needs no claim that guarded choices minimize the potential. The same argument allows any number of forced blocks $o(N/(K\sqrt{T'}))$ in a shell.

For a fixed real template $f$ from LS-44 with $|f'(X)|\ge\eta>0$, freeze its slope at the shell-start sum. It differs from the final slope by at most a fixed Hessian bound times $3\cdot3^{-N}/N$. The intercept at each lower cut is the actual value on that disclosed history. The two scalar columns 1 and 0 supply the required directional gap. In each auxiliary lower-field average a full fresh block is still uniformly permuted. The mesh bound and restoration of means from LS-44 §§5–6 therefore apply to the actual history, including guarded histories. With $G,T$ derivative bounds for the fixed template, and $C_M$ the fixed mesh constant in those sections, their zero-center bound for a raw shell prefix divided by $N$ is

$$
e_r+O_r/N+C_MK^{-1/8}+5\sqrt{3/w}
+40|h|\bigl(9G3^{-K}+27T3^{-N}9^K/N\bigr),
$$

where $O_r=2(r+3K+2w+2)+2$ counts possibly omitted starts and $h$ is the integer frequency. Here $H=d=1$ in the column estimates. The center is literally zero, so there is no center approximation term. Each summand tends to zero. For raw prefixes through a cutoff $M$, the shell scales sum to at most $3M\log_3 b/2$, with an initial finite contribution. The normalized full Fourier sum thus tends to zero. This is a regular-point statement and is proved for the guarded history without supposing that any offered guard eventually certifies.

### Descent on this same history

If a nonzero polynomial in $\mathbb Q[t]$ vanished at $X$, choose one $P$ of least degree. Its degree is positive and $P'$ is nonzero and of smaller degree, so $P'(X)\ne0$. The regular-point conclusion for the polynomial template $P$, base 2 and $h=1$ would give a Fourier mean tending to zero, although each phase is $e(2^nP(X))=1$. This contradiction proves transcendence of $X$ independently of guard success. For a nonconstant rational function, $Q$ and $W=P'Q-PQ'$ are nonzero polynomials, so both are nonzero at $X$. To see the latter algebraically, reduce $P/Q$ over $\mathbb Q[t]$. If its derivative were identically zero, each reduced factor would divide its own derivative, so both would be constant in characteristic zero. Clearing common polynomial factors leaves the same implication for the original pair.

Horner intervals for any fixed integer polynomial have both endpoints converging to the polynomial's value at $X$ as $I_m$ shrinks, by induction through interval multiplication and addition. Each valid index is offered in every sufficiently large shell. It therefore obtains a certificate at a finite offer. To find the first one, compute successive labels with the specified selector and stop when its finite test first succeeds. At every prior block, success or failure is a finite rational decision. In particular the selector never waits at a block for a transcendence proof or for an undecided sign to resolve. The terminating search for the onset uses transcendence only in the proof of its termination.

### Joint words and boxes

For distinct positive integers $d_1,\ldots,d_s$, any nonzero integer character row $u$ gives the nonconstant polynomial $P(t)=\sum_j u_jt^{d_j}$. Its derivative survives at $X$ by transcendence. Apply the regular-point conclusion to $P$ for each fixed $b$ and use torus Weyl. Thus the points $(\{b^nX^{d_j}\})_j$ have the volume law for half-open boxes, at all prefix cutoffs. The same argument with a regularized template agreeing with $R$ near $X$ also gives absolute normality of every nonconstant rational image. A sufficiently small dyadic cutoff is available since $Q(X)\ne0$.

Use the fractional expansion with terminating zeros at ambiguous endpoints. The cylinder for a word $w$ of length $k$ and integer value $v$ is $I_w=[v/b^k,(v+1)/b^k)$. A start at $n$ means that $T_b^n x=\{b^n x\}\in I_w$. For $C_w(s,L)$ the number of starts in $[s,s+L)$, write $P_w(s,L)=C_w(s,L)/L$ for $L>0$ and $P_w(N)=P_w(0,N)$. The joint version has one word per coordinate and the same starting $n$ in each. The limiting frequency is $b^{-\sum_j k_j}$, including length-zero words. At $N$ overlapping starts one may need $N+k_j-1$ digits for coordinate $j$ of positive word length $k_j$. For counts entirely inside $N$ digits in every coordinate, delete $\min(N,\max(0,\max_j k_j-1))$ last starts and, for frequency per eligible start, divide by the remaining number. The deletion changes the count by at most that many and preserves the limit for fixed words.

Here $D_N$ is the supremum of $|N^{-1}\#\{0\le n<N:T_b^n x\in J\}-|J||$ over half-open intervals $J\subset[0,1)$. Star discrepancy restricts to $J=[0,t)$. Absolute word error uses specifically $I_w$, change density counts adjacent unequal digits, and the displayed phase sums are Fourier estimates. The word conclusion uses torus Weyl, with no numerical rate for $D_N$ claimed here. A repeated coordinate or a power zero would impose a nonzero character that is constant, so those lists cannot have the asserted product law. Each base is treated separately.

## 3. Effective denominator onset

Fix a valid expression of index $i$ and put $P_i=2^{i+1}$. It is offered at mesh indices $j+1\equiv P_i/2\pmod{P_i}$. Once $r\ge P_i$ there is an offer in each shell, the first at $P_i/2-1$ and the last at least $r-P_i$. The slot at mesh index $j$ differs downwards from $N+2Nj/r$ by less than $4w$, by the floor in the rank and $0\le N-wB<w$. For consecutive offers $m<m'$ for this expression, with $m$ in shell $r$, the gap is bounded by $2NP_i/r+4w$ within a shell. At a shell join it is bounded by $2NP_i/r+4w+3NP_i/(r+1)$. The next width can change at a join, but its rank still rounds down. Since $4w\le N/r$ for $r\ge216$, both cases give $m'/m\le1+6P_i/r$.

Let $r_L$ be the shell of the first certificate, found by the terminating search above, with saved $c,C$. Choose an integer

$$
r_*\ge\max\bigl(216,r_L+1,P_i,6P_i,\lceil24P_i/\varepsilon\rceil\bigr)
$$

and let $m_*$ be its first offer. Set $A=2C$, $B_*=\lceil4A^2/c\rceil$, and take

$$
q_0=\max\bigl(1+Q_{m_*}, B_*^{\lceil2/\varepsilon\rceil}\bigr).
$$

The letter $Q_m$ here denotes the cap from the guard, not the polynomial denominator. For $q\ge q_0$ take the first offer $m'$ from $m_*$ onward with $q\le Q_{m'}$ and let $m$ be its predecessor. The cap increases weakly to infinity since $C$ is fixed and $a_m$ decreases. The strict inequality $q>Q_m$ implies $a_m>1/(Aq^2)$. With $t=m'/m\le1+\delta$, $\delta=6P_i/r\le\min(1,\varepsilon/4)$, we have

$$
\log(1/a_{m'})=tm\log 3+\log(m/2)+\log t\le t\log(1/a_m).
$$

Indeed $\log t\le t-1\le(t-1)\log(m/2)$ at these slots. Therefore $a_{m'}\ge a_m^{1+\delta}$. The guard at $m'$ implies

$$
|R(X)-p/q|>\frac{c}{4A^2}q^{-2-\varepsilon/2}\ge q^{-2-\varepsilon}.
$$

Guarding all integer denominators through an unbounded cap already excludes any fixed rational value of $R(X)$. Dirichlet gives the lower bound two for its irrationality exponent. The algorithm for $q_0$ has no hard-coded bound for $r_L$, and the unary enumeration and mesh periods can make the computed threshold very large. It is uniform as a terminating procedure given the rational function and $\varepsilon$.

## 4. Costs, exact inputs and comparisons

The score uses the [LS-44 §4 arithmetic bound](../../phase85/Efficient/README.md#4-bit-account-independent-of-the-checker), including packed phase means with denominators dividing $D_r(w!)^8$. The bound is $N^{7+o(1)}$ bit time and $N^{2+o(1)}$ space per shell with schoolbook arithmetic. The score implementation may rescan past labels for each phase. There are $N^{2+o(1)}$ local phase evaluations per shell, each using at most $O(N\operatorname{poly}(r))$ operations on $O(N^2\operatorname{poly}(r))$ bits. Extra historical columns occur only at finite widths. The number of guards is at most $r$. A scheduled $i$ is at most $\log_2 r$, so the dense unary-polynomial data have $O(1+\log r)$ size as a loose bound. Prefix numerators and denominators have $O(N)$ bits since the denominator divides $3^{3N}\operatorname{lcm}(1,\ldots,3N)$, using the elementary lcm bound in [LS-66 §4](../../phase87/Separation/Dominance.md#4-guards-and-actual-work). Keeping reduced fractions, polynomial intervals and endpoint images have $O(N\operatorname{poly}(r))$ bits. Multiplication, division and gcd on these operands take at most quadratic bit work in operand length in the indicated model. The Euclidean inversion stack has at most linear length in operand bits and entries bounded in that size, by the simultaneous numerator and denominator minima on positive intervals. Thus inversion and integer square root each fit $O(N^3\operatorname{poly}(r))$ bit time and $O(N^2\operatorname{poly}(r))$ space. Cached margins take $O(N\operatorname{poly}(r))$ bits. Even recomputing the prefix by a history scan at each guard fits the score bound. Summing shells gives the stated cold bounds. To approximate $X$ to $2^{-n}$, accumulate the selected slots through $n+2$ and floor to $n+1$ fractional bits. The tail is at most $3^{-(n+2)}/(n+3)$ and the total error is less than $2^{-n}$. Exact digit extraction and practical time at shell 216 are separate questions.

| Prior construction | Comparison on its own selector |
| --- | --- |
| [LS-44](../../phase85/Efficient/README.md) | Its rational-image normality already gives joint powers by characters. Its original fixed class zero has the separate escape question in [Fixed.md](Fixed.md). |
| [Phase 88 affine guards](../../phase88/Measures/README.md) | Effective exponent two for all finite rational affine rows, plus the inherited nonlinear normality law. The present guard measures spacing in a nonlinear image, and the theorem concerns rational functions of one class-zero sum. It gives no nonlinear exponent bound on arbitrary post-selected columns. |
| [GF-94, cap two](../../phase30/arithmetic-applications.md#f5-computable-selection-at-continued-fraction-cap-two) | A bounded-quotient generator and absolute normality for its transcendental algebraic images. This already gives joint powers and exponent two of the generator, and rational Möbius images inherit bad approximability. The cited theorem gives no exponent bound for general nonlinear images. |
| [GF-101, real closed field tower](../../phase31/cap-two-fields.md) | Cap-two generators and absolute normality of transcendental elements, including joint laws under its character condition. Its continued-fraction cap applies to the generators. |
| [Phase 88 joint Lean selector](../../phase88/Joint/Assembly.md) | Kernel-verified joint words and boxes through degree three. Its label stream differs in specification. The present all-degree and rational-exponent theorems are paper proofs. |

The first seven positive odd slots of the new rule have labels $(0,0,0,0,2,1,0)$. The old LS-44 zero class contains slot 9. Phase 88's affine guard puts its zero class at slot 11 within that first width-three block. Tail domination gives different class-zero values since at the first differing slot the term exceeds the sum of all later weights. This comparison uses the repository's pinned papers and source statements. No external priority claim follows. No classical benchmark status follows.

## 5. Finite certificate and provenance

The [checker](guarded.py) compares image endpoints with independent direct-power evaluations and enumerates small rational grids to cross-check unique threats and minimum denominators. Its input cases use $m=5$, widths 2 and 3, and $S=a_1+a_3$. They are local guard controls, before any nonlinear mesh reservation of the full stream. The cases include $t$, $t^2$, $t^2-(S+a_5)^2$, its negative and $1/t$. The centered square and its negative threaten 0. Forcing the other branch fails by exact grid enumeration. Scaling the centered square by $10^4$ demonstrates multiple low-denominator points at the unsound input-width cap. Further tests cover a critical point and a pole on a larger interval and successful certifications on a nested subinterval, constant and invalid inputs, closed endpoints, schedule joins including the width change at 729, and the old rule's signed grids. These finite checks establish the listed finite arithmetic only.

Dispatch base `44e76ecf6e7057de095171fda54229e70e298da3`, tree `045d59237d26884a4271377d211244062034fa08`. The pinned source trees at that base are `0e6daccedc16cec8a45d128a7d3714ace50dfd52` for LS-44, `b34ced9485791e97d1a04a135a055663a9f7b6ce` for Early, `acfceea0ff022ed23430811d6b4f47e2f195d6e5` for the Phase 88 measures work, and `fb799bd6bb047bfc70a497bdeef119004a6a8877` for the Phase 88 joint work. The Phase 88 dispatch `bfd69d2580c3eaf79b5a867c2144812a8d22ba29`, reviewed sources `476f2277372e4eb50dafcade8591ffde87de01a3`, lock `dee9ec83eaf8a94b8ee0ffadf6d4b7f05d3ee9cb` and receipt `75c0243a559623b3b23e68ced9c41fbc029798be` are all ancestors of the dispatch. The receipt tree is `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b`.

The finite receipt records the [Hail replay](Replay.md). No kernel proof or independent human peer review is attached. Cross-model review is separate from independent human peer review.
