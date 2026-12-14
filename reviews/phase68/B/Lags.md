# Exactly what a few lag tests can exclude

**Paper proof.** The following corrects the three-lag inference in the early [prediction note](Prediction-theory.md). It concerns limits along one deterministic sequence. It does not require independence of overlapping windows.

## 1. Extremum for an alphabet of size q

Fix $q\ge2$, $K\ge1$, $L=K+1$, and write $L=qv+r$, $0\le r<q$. Let $P_h(N)$ be the proportion of equal pairs among positions $i,i+h$ in a prefix of length $N$. The least attainable value of $\limsup_N\max_{1\le h\le K}P_h(N)$ on $q$ symbols is
$$
\lambda(q,L)=\frac{(q-r)v(v-1)+r(v+1)v}{L(L-1)}.
$$
Even the lower limit cannot be smaller.

For the lower bound, count unordered equal pairs inside each length-$L$ word. Moving a count from a symbol with at least two more occurrences to a less common one lowers the pair count. Thus each word has at least $\lambda\binom L2$ pairs. Summing over all sliding windows counts each lag $h$ pair $L-h$ times except at the ends. The total end loss is bounded in terms of $L$ alone, and $\sum_h(L-h)=\binom L2$. The same bound holds after deleting any fixed prefix.

For attainment, list the distinct permutations of one balanced multiset of length $L$. In stage $t$ concatenate $t$ repetitions of each permutation in the same order, for $t=1,2,\ldots$. Within the periodic repetition of a permutation, a fixed lag in $1,\ldots,L-1$ samples distinct slots. Averaging over the list gives exactly $\lambda$ by symmetry. Boundaries up to stage $t$ cost $O_L(t)$ pairs, and a partial last stage has length $O_L(t)$ out of $\Theta_L(t^2)$. Hence all the lag frequencies converge to $\lambda$.

For omission of one symbol in base $b=q+1$, the uniform benchmark is $1/(q+1)$. At $L=q^2$ one has equality. At $L>q^2$ even the continuous lower bound $(L-q)/(q(L-1))$ exceeds it. Thus agreement at every one of the first **$q^2-1$ lags** can coexist with omission, and agreement at the first $q^2$ cannot. In ternary, a concrete three-lag example concatenates $(0022)^{2t}$ and $(02)^{2t}$ in stage $t$. The two periodic regimes have lag profiles $(1/2,0,1/2)$ and $(0,1,0)$ with time weights $2/3,1/3$. The mixture is $(1/3,1/3,1/3)$. There are infinitely many exceptional four-windows, but they have density zero. A periodic search misses this possibility. Four lags require one agreement frequency at least $2/5-o(1)$ in the two-letter case.

## 2. Three lags with arithmetic information

For a ternary word of length $N\ge4$, let $H(N)$ be the sum of the numbers of unordered equal pairs in each sliding four-window, minus $2(N-3)$. Equivalently, if $A_h(N)$ counts agreements at lag $h$, then
$$
H(N)=3A_1(N)+2A_2(N)+A_3(N)-2(N-3)+O(1).
$$
For a target $d\in\{0,1,2\}$ put $r_i=d_i+d_{i+1}+d_{i+2}+d_{i+3}-2(3-d)$ for $i\ge1$. A window omitting $d$ with exactly two matching pairs has a balanced split and $r_i=0$. Every other window omitting $d$ costs at least one extra pair. Every four-window has at least one equal pair. Consequently
$$
\#\{1\le i\le N-3:r_i\ne0\}\le H(N)+8C_d(N).
$$
A position is in at most four windows. The bound allows the one-pair deficit and the nonzero residual on each contaminated window.

Now let the digits be those of $x=\sqrt2$ or $\varphi$. The rational combination on the left comes from a genuine orbit. In fact
$$
\sum_{i\ge1} r_i3^{-i}=40x-L,\quad
L=\sum_{h=0}^3\lfloor3^h x\rfloor+(3-d).
$$
For the square root add constant coefficient $L$ to obtain $40\sqrt2$. For the golden ratio double the series and insert $2L-40$ to obtain $40\sqrt5$. In [the fixed multiplier theorem](../C/Inert.md) take $(p,a)=(2,3)$ or $(5,1)$ respectively. Absorb the one constant coefficient. There is $c_x>0$ such that for every sufficiently large $N$, **simultaneously for all three targets**,
$$
H(N)+8C_d(N)\ge c_x N^{\alpha_x},\qquad
\alpha_{\sqrt2}=1/6,\quad\alpha_\varphi=1/10.
$$
This is an unconditional disjunction for the actual constants. In particular, $\liminf H(N)/N^{\alpha_x}\le0$ would prove all three trits recurrent. It would even give a power lower count on common unbounded cuts. Equivalently, omission of just one target forces a persistent positive excess of at least that order. The sign of this weighted excess at unbounded scales on the actual expansions remains **Open**. The criterion uses a one-sided upper bound, not an estimate of three absolute errors or a positive-density assumption. Large positive excess is compatible with full recurrence.

## 3. What first repetitions contribute

Having more than $2^r$ distinct length-$r$ ternary windows in a band forces the full alphabet. A collision-free test on $r+1$ windows cannot reach that level for $r\ge1$. For the stronger sparse collision test one must include the diagonal, and $M>2^r$ is necessary. On an admissible Euler band, if $2^r+1$ sampled residues of $s3^j P_k$ modulo $Q_k$ have pairwise circular spacing at least $Q_k(3^{-r}+3^{-h-1})$, the true phases are separated by at least $3^{-r}$. Indeed the two-cut error uses the same $y-z_k$ and the difference of the powers, costing less than $3^{-h-1}$. This is a sufficient finite certificate only. [Reference calculations](../Verification/reference.py) apply it without treating repeated appearances of one physical index as distinct evidence of recurrence.

The coordinator supplied the mixture correction, general minimax proof and weighted arithmetic test. The [lag audit](../Reviews/Lags.md) gives a separate check.
