# Phase 41 Wave I · Stoneham products, cubic signs and classical denominators

Campaign VII, Tracks M, O and P (`W1-MOP-Sol`). Base commit `00f764897eaef5185b944621fa8a4efed9649efa`.

## 0. Structured research header (§8 fields)

- **Exact mathematical target.** Extend parameter-two Stoneham polynomial normality in infinitely many degrees. Determine what the integer-prefix criterion gives for the mixed product at $4/11$. Resolve the phases needed for fixed-start reciprocal sums. Convert cubic-sign cancellation to ordinary averages, test the depth-weighted gaps for $C_1(3)^3$, and derive denominator and distribution statements for the classical benchmarks.
- **Established inputs.** The dyadic mass automaton and cyclic descent (ST-31/ST-32), the empirical-cycle law and integer-prefix criterion (ST-35), the reciprocal packet and return estimates (GF-187/GF-226), the cubic depth plateau (GF-74), the cubic sign and gap reductions (GF-242), and the repaired Adegoke rows and synchronized heads (GF-243, BA-116). [Phase 17 Stoneham proofs](../phase17/README.md) · [Phase 40 handoff](../phase40/w1-cyclotomic-classical-sol.md)
- **Current decisive obstruction.** Zero-slack needs control of comparable shells at growing local depth. Reciprocal cancellation needs an estimate at an explicitly prescribed rational start. The cubic gap test needs depth and real tail control on the same cuts. Projected BBP estimates need a cutoff compatible with the tail of the full values.
- **Proposed method.** Close finite dyadic orbits and descend through odd-prime rotations. Count exceptional Stoneham shells on a logarithmic clock. Invert the full ternary lacunary power series for reciprocal packets. Apply the unweighted multiplicative correlation theorem to the actual cubic signs. Isolate prime bands by residue and by support.
- **Independent alternative.** In the cubic problem, a direct weighted first-arrival bound can bypass growing-shift factorial moments. For the mixed product, a bound for integer prefixes alone suffices. In the classical quotient, a direct Weyl estimate for the full constants can bypass the rational approximants.
- **Weakest sufficient new theorem.** For the mixed product, exclude an excess of integer mass from earlier comparable shells when the primary plateau is near its optimum. For the reciprocal, prove $o(t)$ at each rational prefix proportion in the three-step packet starting at $3t$. For the cube, exhibit unbounded cuts with $3^{e_M}\tau_M\to0$. For joint BBP transfer, prove the projected eight-dimensional Weyl estimate along one tail-compatible diagonal.
- **Evidence classification.** **Paper proof** labels the analytic deductions. **Lean-supported paper proof** labels the Stoneham normality and mixture conclusions and the fixed-cutoff head law that use the existing fixed-support orbit theorem. **Finite certificate** labels the exact replay and finite residue closures. **External input** identifies published analytic and polylogarithm theorems used in the deductions. **Open** labels the remaining asymptotic statements. Cross-model review is not independent human peer review.

## 1. M1 · New infinite degrees and a third-order obstruction

Let $X=\sum_{j\ge1}2^{-j}b^{-2^j}$ with odd $b\ge3$. Write $M_d(t)$ for the mass on the Kraft budget $t$, with weight $2^{\sum v_i}$ and constraint $\sum 2^{-v_i}\le t$ on the nonnegative deficits.

**Lean-supported paper proof.** Every rational polynomial of degree $3\cdot2731^r$, $4\cdot43691^r$, or $4\cdot262657^r$, for $r\ge0$, has a normal value at $X$ in base $b$. In particular there are two additional even families at unbounded degrees. The analytic transfer is the existing one from zero-free leading mass. For $r\ge1$, rotate the $e$ blocks of length $p^r$ simultaneously in dimension $ep^r$. Modulo $p$ each nonfixed orbit contributes zero to the generating function by total deficit. A fixed tuple repeats each free coordinate $p^r$ times, so the fixed budget is $t/p^r$, and the fixed weight parameter is $2^{p^r}\equiv2\bmod p$. This computation can be made on the rational orthant numerator, whose denominator is a product of $1-z$ factors and is a unit at $z=2\bmod p$. Repeated rescaling by two brings $t/p^r$ into $[1,2)$ with a unit multiplier. The zero-free closed orbits below therefore give nonvanishing in every degree in the three families. For fixed degree $d$, the mass is unchanged on truncating a cut after its $d$th binary one. The resulting words, with at most $d-1$ fractional ones, form a compact space and never encode the excluded endpoint $2$. Each live automaton transition carries a factor of two, so the mass modulo $2^L$ is continuous on this space for each $L$. Compactness gives a uniform finite loss when the mass is zero-free. The shell values feed the leading dyadic denominator in the existing transfer. [Cyclic descent and mass transfer](../phase17/dyadic-stoneham-classification.md) · [Kernel-checked orbit estimate](../../NormalityChecker/SmoothOrbit.lean#L207)

**Finite certificate.** The reachable coefficient rows modulo the respective primes number $1270,67643,42454$. From a live state $M_a(n+f)$ the next binary digit $c$ sends the term for $m$ zero deficits to $M_{a-m}(2(n-m)+c+f')$ with weight $\binom am2^{a-m}$. A state above the full Kraft budget absorbs to $(-1)^{a-m}$. Every reachable row has nonzero evaluation at $f=0$, including the initial row. This checks the entire real shell because any Kraft sum of $e$ powers of two has binary weight at most $e$. A nondyadic cut eventually has more than $e$ ones in its prefix, so it has the value at some dyadic left endpoint. A dyadic cut is already a finite word. The script also certifies the primes by trial division.

**Paper proof.** For $e=2$ the first-order descent has a zero residue for every odd $p$, since $M_2(y)=0$ for $3/2\le y<2$. At third order the Phase 17 descent theorem gives, for every $r\ge4$, a zero residue modulo $27$ for $M_{2\cdot3^r}$. Choose the cut $t\in[1,2)$ so that a power of two times $t/3^{r-2}$ equals $131/128$. The twisted mass in degree $18$ at that normalized cut vanishes modulo $27$, with twist $2^9$. The twist's denominator is a unit modulo $27$. [Higher-order cyclic descent](../phase17/dyadic-stoneham-classification.md#a16-the-p-adic-cyclic-descent-hierarchy-theorem-4-and-its-failure-at-second-order)

**Finite certificate.** The zero-count recurrence with absorption value $(1-2^9)^{-a}$ checks that residue at $131/128$.

**Open.** The residue obstruction does not give an actual zero in $\mathbb Z_2$. The all-degree classification, including $2^r$ for $r\ge8$ and the remaining $2p^r$, is open here.

## 2. M2 · Discrepancy near zero for the actual mixed product

**Lean-supported paper proof.** Write $\alpha(2,p)=\sum_{i\ge1}p^{-i}2^{-p^i}$ and put $x=\alpha(2,3)\alpha(2,5)$. Let $D_N$ be the extreme interval discrepancy of $\{2^n x\}$ for $0\le n<N$, with $D^-,D^+$ its limit inferior and superior. Then $D^-(x;2)=0$, and the cluster set of $D_N$ is $[0,D^+(x;2)]$. More quantitatively, for every fixed $\epsilon>0$,

$$
\sum_{\substack{N\le X\\D_N\ge\epsilon}}\frac1N
=O_\epsilon(1+\log^*\log X).
$$

Here $\log^* y$ is the number of iterated natural logarithms required to reach $1$ from $y>1$, and is zero for $y\le1$.

**Phase 17 inputs.** At position $n$ put $P=3^K$ and $Q=5^L$, the largest powers on their axes at most $n$. The shifted prefix is $R_n=\sum_{3^i+5^j\le n}2^{n-3^i-5^j}/(3^i5^j)$, with $i,j\ge1$. A plateau is an interval of positions in one shell $(K,L)$ with the same included pairs. Its denominator $m$ is constant and divides $3^K5^L$. The rectangle has $P+Q\le n$. Otherwise the shape deficits are $a=L-\#\{j\ge1:P+5^j\le n\}$ and $d=K-\#\{i\ge1:3^i+Q\le n\}$, both positive. For a fixed denominator cap $M$, form the mixture that gives each plateau of denominator at most $M$ its share of $[0,N)$ times its rational doubling-cycle measure, and gives all remaining mass to Lebesgue measure. Phase 17 D1 shows that, for every prescribed error, one can choose a fixed $M$ so that the mixture discrepancy differs from $D_N$ by less than that error for all sufficiently large $N$. [Phase 17 D1](../phase17/mixed-product-orbits.md#d1-empirical-measures-and-rational-cycles)

**Local lemma.** At the ternary place define $x_j=5^{-j}2^{-5^j}$ and $S_m=\sum_{j=1}^m x_j$. For a fixed nonrectangular shape, set $G_{a,d}(L)=S_{L-a}+3(S_{L-1}-S_{L-a})+3^d x_L$. Phase 17 D4 gives the exact lost ternary depth $\min(K,v_3(G_{a,d}(L)))$, using $S_L$ on rectangles. The one-sheet lift in D4 requires a block length $u$ that preserves the torsion powers of $2$ and has $5^u\equiv1\bmod3$, with all proper nonempty block prefix sums units and $v_3(S_u)=1$. Here $u=2$: the torsion order is two, $5^2\equiv1\bmod3$, and $(S_1,S_2)\equiv(4,6)\bmod9$. Consequently any positive ternary loss forces $L\equiv a\bmod2$. On that sheet the map $z\mapsto G_{a,d}(a+2z)/3$ is an onto isometry of $\mathbb Z_3$. Its single zero is $\zeta_{3,a,d}$, and $\alpha_3(a,d)=a+2\zeta_{3,a,d}$ is the fixed 3-adic integer called the local zero in D2. Since $2$ is a ternary unit, $v_3(G_{a,d}(L))=1+v_3(L-\alpha_3(a,d))$. Thus any plateau of denominator $3^r5^s$ with $K>r$ lies on this sheet and has $v_3(L-\alpha_3(a,d))\ge K-r-1$. The rectangular lift has sheet $L\equiv0\bmod2$ and zero $0$, so its ternary loss is at most $1+\lfloor\log_3 L\rfloor$ for $L\ge1$. Since $K\asymp L$ in active shells, rectangular denominators tend to infinity. [Phase 17 D2](../phase17/mixed-product-orbits.md#d2-the-three-place-problem) · [Phase 17 D4](../phase17/mixed-product-orbits.md#d4-an-infinite-family)

**Registered scope.** ST-35 records the mixture law and the binary $4/11$ equivalence. It gives $D^-=0$, logarithmic equidistribution, power-tower spacing and logarithmic scale sparsity for radices satisfying the one-sheet simple-zero hypotheses. The theorem here explicitly specializes the spacing argument to $(2,3,5)$. It uses the ternary simple-zero lift alone. The quinary hypotheses also hold for this triple: with the axes interchanged, the torsion order and block length are both $4$, $3^4\equiv1\bmod20$, and the block prefix sums are $(24,21,17,15)\bmod25$. The first three are units modulo $5$ and the last has valuation one. This verifies the hypotheses on both axes for this specialization. The $4/11$ equivalence remains a criterion on upper integer-prefix density. [ST-35](../../docs/results.md#st-35) · [Phase 17 D3](../phase17/mixed-product-orbits.md#d3-shape-co-occurrence-and-the-exact-411-bound)

Choose the cap $M$ for discrepancy error $\epsilon/4$. Since each rational cycle contributes arc error at most its weight, $D_N\ge\epsilon$ forces a proportion at least $3\epsilon/4$ of positions in plateaus of denominator at most $M$. Discard $n<\delta N$ with $0<\delta<\epsilon/4$. In the remaining window, $\delta N/3<P\le N$ and $\delta N/5<Q\le N$, so the number of shells is bounded in terms of $\delta$. Within each shell discard positions within $\eta N$ of either axis power. The discarded count is $O_\delta(\eta N+1)$, so a sufficiently small $\eta$ leaves a bounded-denominator position. At large $N$ it lies in a nonrectangle by the local lemma. Every opposite-axis power at most $\eta N$ is included in the top row or column there. Because $P,Q\le N$, the deficits can take only finitely many values depending on $\eta$.

Write $R=\lfloor\log_3 M\rfloor$. A retained shell of fixed shape satisfies

$$
v_3(L-\alpha_3(a,d))\ge K-R-1,\qquad
K=\frac{\log5}{\log3}L+O(1).
$$

Two such shells with distinct $L<L'$ use the same parity sheet and the same local zero. Ultrametricity gives $v_3(L'-L)\ge\min(K,K')-R-1$, hence $L'-L\ge3^{\min(K,K')-R-1}$ once the exponent is nonnegative. The real overlap condition follows from $n\in[P,3P)\cap[Q,5Q)$, so $K=(\log5/\log3)L+O(1)$ and there are $O(1)$ choices of $K$ per $L$. For some fixed $c>0$, successive retained indices eventually satisfy $L'\ge\exp(cL)$. With $y=cL/2$, this gives $y'\ge e^y$ for sufficiently large $L$, so there are $O(1+\log^* Y)$ indices up to $Y$. Each retained shell can contribute only to cutoffs in $[3^K,3^{K+1}/\delta]$, a set of bounded harmonic mass. Summing over the finite shape grid and $L\le\log_5 X$ gives the claimed estimate. Since this weight is $o(\log X)$, arbitrarily late cutoffs have discrepancy below each $\epsilon$. Changing $N$ to $N+1$ changes every empirical arc mass by at most $1/(N+1)$, so crossings between subsequences approaching the two endpoints give every intermediate limit.

**Open.** The endpoint $D^+$ remains undetermined. The logarithmic sparsity estimate permits arbitrarily large exceptional $N$ with substantial plateau mass. The ST-35 equivalence with the integer-prefix upper density still governs $4/11$. To improve this endpoint by the local-root method it is the co-occurrence of *distinct* shapes near a primary $(1,1)$ shell that needs to be controlled. The same-shape separation above leaves that question intact.

## 3. M3 · Full reciprocal phases at each fixed packet order

**Paper proof.** Let $x=1/\alpha(2,3)$, $t=3^k$, $B=2^t$, $a=U/(tB)$ the $k$th truncation of $\alpha(2,3)$, and $z=B^{-3}$. Define the coefficients $c_j$ by the power series at zero

$$
\left(a+\frac1t\sum_{\ell\ge0}3^{-\ell-1}Z^{3^\ell}\right)^{-1}
=\sum_{j\ge0}c_jZ^j.
$$

Define the prescribed rational start $Q_j=B^{3j}\sum_{i=0}^j c_i z^i$. For every fixed $j\ge0$ and fixed nonzero integer $h$, with $e(u)=\exp(2\pi i u)$, the actual Weyl sums obey

$$
\sup_{0\le m\le3t}
\left|\sum_{u<m}e(h2^{3jt+u}x)-\sum_{u<m}e(h2^uQ_j)\right|
=O_{j,h}(t^{-1}).
$$

Indeed the Stoneham remainder is exactly the lacunary series evaluated at $z$. On a fixed small complex circle its norm is $O(t^{-1})$. Since $a\ge1/24$, the reciprocal minus $1/a$ is bounded by $O(t^{-1})$ on that circle for large $t$. Cauchy's bound gives a remainder $O_j(t^{-1}z^{j+1})$. Summing the geometric amplification $2^{3jt+u}$ proves the formula. The starts $Q_1,Q_2$ recover the two Phase 40 halves. The next coefficient is $c_3=-1/(9ta^2)-1/(27t^3a^4)$, so the next Stoneham term enters at the same radix position as the cubic power in the geometric expansion.

For a fixed $j$, the reduced denominator of $Q_j$ is $U^{j+1}$ once $k\ge j$. In the coefficient of $Z^i$, a term from $m\le i$ factors has denominator $a^{m+1}t^m$ times a power of three at most $3^i$, because each factor exponent $3^\ell$ is at least $\ell+1$. Replacing $a$ by $U/(tB)$ and multiplying by $B^{3(j-i)}$ clears the powers of three for $k\ge j$. Among all terms the only one of depth $j+1$ at $U$ uses $j$ copies of $Z/(3t)$. Its numerator is a unit at every prime dividing $U$, since $\gcd(U,6)=1$.

There is a sharp scale for the first phase discrepancy after deleting the top term. For $j>0$ write $j=\sum_\ell d_\ell3^\ell$ with ternary digits $d_\ell$, and $s=\sum_\ell d_\ell$. Then

$$
c_j=
\frac{(-1)^s s!}{a^{s+1}t^s\prod_\ell (d_\ell!\,3^{(\ell+1)d_\ell})}
+O_j(t^{-s-2}).
$$

Combining three equal powers of three into the next one reduces the number of factors by two. Thus the shortest list is the ternary digit multiset and all other lists use at least $s+2$ terms. On deleting $c_j$, the per-term phase difference is $h2^u c_j$. It reaches angular size $1/4$ at $u=s\log_2 t+O_{j,h}(1)$. The first magnitude in $[1/4,1/2)$ is either at least $1/3$ or its double lies in $[1/2,2/3)$. One summand differs by at least $\sqrt3$ in modulus. One of its two adjacent prefixes differs by at least $\sqrt3/2$. The real comparison incurs $O_{j,h}(t^{-1})$. This holds for the actual fixed-start sums at every fixed positive order.

An average-start estimate follows separately. On residues modulo $U^{j+1}$, the square mean for a subset of up to $3t$ terms is $O_h$ of its size. Orthogonality allows cross terms only at lags $v$ with $U^{j+1}\mid h(2^v-1)$. For $t>24$, $U=atB\ge tB/24>B=2^t$. Thus the least such lag is at least $\log_2(U^{j+1}/|h|)>(j+1)t-\log_2|h|$, which exceeds $3t/2$ for $j\ge1$ and all sufficiently large $t$. For $j=0$ the bound is $t-\log_2|h|$. Any two occurrences of the same residue of $h2^u$ must be at least this far apart, so each residue occurs a bounded number of times. Taking a dyadic decomposition of prefixes gives a maximal square mean $O_h(t(1+\log t)^2)$. [Phase 36 fixed-start return estimates](../phase36/w1-cap2-reciprocal-sol.md#k1-distinct-residues-in-the-actual-stoneham-packet)

**Open.** Binary normality needs $o(t)$ at the prescribed starts, already for the two packets $j=1,2$ that partition $[3t,9t)$. The finite rational prefix-proportion test suffices only with arbitrarily fine fixed meshes: for each rational $\theta\in[0,1]$, bound the prefix through $\lfloor3\theta t\rfloor$, then use that every summand has modulus one to pass to all proportions. The absolute-error obstruction above is compatible with $o(t)$ cancellation.

## 4. O1 and O2 · Cubic character averages and exact depth bands

### O1. Ordinary cancellation at almost all logarithmic scales

**External input.** Tao–Teräväinen's unweighted correlation theorem, Corollary 1.8, gives ordinary-mean cancellation at fixed shifts outside a logarithmic-density-zero set of scales if the product of the multiplicative factors weakly pretends to no $n\mapsto\chi(n)n^{i\theta}$ with $\chi,\theta$ fixed. Use also the prime number theorem in fixed progressions. [Tao–Teräväinen, Corollary 1.8](https://msp.org/ant/2019/13-9/ant-v13-n9-p06-s.pdf#page=5)

**Paper proof.** The true signed correlations in GF-242 converge to zero in ordinary mean outside one logarithmic-density-zero set of scales, simultaneously for all fixed shift vectors, all fixed reduced residue conditions and fixed systems of split-count constraints, uniformly in the integer right sides of the constraints. Keep the cubic conductor fixed. Expand the anchor sign into odd sixth-root phases, then introduce Fourier variables for the split counts and Dirichlet characters for the residue conditions as in GF-242. The product of multiplicative factors is constant on each reduced prime class of the common modulus. Against any Dirichlet character the real mean at $\theta=0$ is at most $2/3$ by the Phase 40 phase calculation. For fixed $\theta\ne0$, partial summation in the prime number theorem in progressions shows that its character twist times $p^{-i\theta}$ has bounded sum with weight $1/p$, over all primes up to $X$. The main term is a multiple of the bounded integral of $e^{-i\theta v}/v$ from $v=\log 2$ to $\log X$. The fixed-modulus prime-number-theorem error is integrable after partial summation. Thus the real part of the prime sum divided by $\log\log X$ at every fixed nonzero $\theta$ tends to zero. These tests verify nonpretence in the stated theorem for each point of the Fourier torus.

For each fixed vector of Fourier variables let $C_X$ be the ordinary normalized twisted correlation. Boundedness and the exceptional-set conclusion imply $(\log Y)^{-1}\sum_{X\le Y}|C_X|/X\to0$. Integrate this over the Fourier torus by dominated convergence. Fourier inversion bounds the supremum over all right sides by $\int|C_X|$, also after the finite phase and character sums. Markov's inequality and diagonalization now give the single exceptional set. In detail, enumerate the fixed problems and choose increasing cutoffs so that past cutoff $j$ the set where any of the first $j$ bounds exceeds $1/j$ has logarithmic mass at most $2^{-j}\log Y$ through each $Y$ past that cutoff. Use bound $1/j$ on the $j$th cutoff interval. Summing the exceptional weights in the tail intervals gives density zero. The same construction permits a sufficiently slowly growing shift range and any preassigned accuracy indexed by that range, without an explicit growth rate. For a fixed rational $0<\lambda<1$ it gives cancellation on $(\lambda X,X]$ by subtracting the two ordinary prefixes. The preimage of an exceptional set under $X\mapsto\lfloor\lambda X\rfloor$ still has logarithmic density zero. [Phase 40 sign and character decomposition](../phase40/w1-cyclotomic-classical-sol.md#l4-all-orders-of-fixed-shift-logarithmic-signed-correlations)

**Paper proof of a conversion barrier.** The logarithmic correlation statements and ordinary one-site balance alone cannot give all-scale ordinary two-point cancellation. Take independent fair bits $I_n$, use them for support, take the split count identically zero, and set

$$
\sigma_n=(-1)^{\lfloor\log_2 n\rfloor} I_n(2I_{n+1}-1).
$$

For any fixed distinct competitor offsets the expected signed product is zero unless a competitor is at $n+1$, and then it is the alternating shell sign times $2^{-r-1}$ for $r$ competitors. On any fixed arithmetic progression the harmonic mass of successive dyadic shells is constant up to a summable error. The harmonic average of the expectations therefore vanishes, even on logarithmic intervals with growing ratios. The centered products have finite dependence. Splitting into finitely many progressions with step greater than the range of dependence gives independent bounded centered variables, so their harmonic series converges almost surely (the variances are summable) and their ordinary averages tend to zero. There are only countably many fixed progressions and offset patterns, so one deterministic realization satisfies them all. Its one-site ordinary average vanishes, but at $X=2^m-1$ the ordinary mean of $\sigma_n I_{n+1}$ has limits $\pm1/12$, by the geometric sum of the alternating shell lengths. This model addresses the logical conversion from the averages alone.

**Open.** The fixed-window-proportion law gives no short windows with a specified vanishing relative length. The growing shift range required for the cubic signed factorial moments comes with a specific speed and a summable error over shift vectors. All-scale versions of those bounds and the signed first-arrival law remain open. [Phase 39 required growth and normalization](../phase39/w1-classical-general-sol.md#m3-actual-cubic-signs-conditioned-on-the-split-prime-count)

### O2. Exact depth on multiplicatively long bands

**Paper proof.** For the positive ordered-triple coefficients $c_m$ of $Y=C_1(3)^3=\sum_m c_m4^{-m}$, write $R_M=\sum_{m\le M} c_m4^{M-m}$ and $3^{e_M}=\operatorname{den}(R_M)$. The plateau $e_M=3a$ on $[3\cdot27^a,29\cdot27^a)$ is the depth plateau in GF-74. The additions here are the exact thresholds for the maximal term depth and the one-layer saving whenever that depth is not divisible by three. [GF-74](../../docs/results.md#gf-74)

Let $E(M)$ be the largest $v_3(xyz)$ over positive triples with $x^3+y^3+z^3\le M$. Its increases occur exactly at

$$
(3a,\;3\cdot27^a),\qquad
(3a+1,\;29\cdot27^a),\qquad
(3a+2,\;55\cdot27^a)
\quad(a\ge0),
$$

where each pair gives the depth and its first cut. For a prescribed sum of depths the smallest coordinate cubes are powers of $27$. Replacing two depths $u,v$ with $u-1,v+1$ when $u\ge v+2$ strictly decreases their sum of powers, which proves the balanced minimum and the thresholds. The finite replay covers $a\le2$; the exchange argument supplies the thresholds for $a\ge3$.

Cyclically permuting the three coordinates gives a congruence for the numerator of the full prefix. Modulo $3$ the contributions of all maximal-depth triples cancel in orbits of size three except the diagonals. Terms of smaller depth already vanish modulo $3$ after multiplication by $3^{E(M)}$. On a diagonal the radix factor is $1\bmod3$, so the numerator reduces to the number of diagonals of maximal depth. In particular

$$
e_M=3a\quad(3\cdot27^a\le M<29\cdot27^a),\qquad
e_M\le E(M)-1\quad(3\nmid E(M)).
$$

In the first range the diagonal count is one or two. Its coordinate is $3^a$ or $2\cdot3^a$ with $3n^3\le M$, and $3\cdot27^a$ is the lower bound for $M$. Thus in these full-depth bands $3^{e_M}$ is comparable to $M$. A uniform $o(M)$ height bound at all cuts is impossible.

**External input.** Ghidelli's quantitative gaps for sums of three nonnegative cubes apply to the positive support by inclusion. The cited lower bound is sublogarithmic in the search horizon. [Ghidelli's gap theorem](https://arxiv.org/abs/1910.05070)

**Open.** To complete denominator exclusion, choose the gap and the numerator loss together. With $g$ the distance to the next supported site and $\tau_M=\sum_{j>0}c_{M+j}4^{-j}$, the necessary test for this method is $3^{e_M}c_{M+g}4^{-g}\to0$. The sufficient test from the known growth bound is $3^{e_M}(M+g)^{1/3+\delta}4^{-g}\to0$ for some fixed $\delta>0$. The full-depth intervals show where a depth saving cannot supply that sufficient condition. The gaps and the one-layer saving above do not prove the required unbounded sequence, and irrationality of $Y$ remains open here. [Phase 39 coefficient bound and tail criterion](../phase39/w1-classical-general-sol.md#m2-structural-limits-and-known-unbounded-gaps-for-the-weighted-cube)

## 5. P1 and P2 · Four prime bands for $\pi^2$, order three, and the BBP quotient

**External input.** Use Adegoke's dilogarithm identities (5.1), (5.7) and (5.15), the trilogarithm identity (6.16), and the Borwein–Bradley row for $672\zeta(3)$. The prime-band asymptotics use the prime number theorem and Nagura's prime in $(y,6y/5)$ for $y\ge25$. [Adegoke](https://arxiv.org/html/1603.05810) · [Borwein–Bradley, p. 6](https://carmamaths.org/resources/jon/Preprints/Papers/Published-InPress/Zeta21/z21.pdf#page=6) · [Nagura](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_article/-char/en) · [Bertrand's postulate](https://www.renyi.hu/~p_erdos/1932-01.pdf)

**Paper proof.** Lift the Phase 40 rows $A,B,C',E',F'$ to period 120 by taking five consecutive period-24 blocks with geometric weight $4096^{-v}$ in copy $v$. Use base $2^{60}$ on the lifted rows. The order-$s$ row of $\Re\operatorname{Li}_s(w)$ at stride $d$ is zero off multiples of $d$, and its slot $dk$ is $d^s\Re(w^k)$ for $1\le dk\le120$, with geometric weight $2^{-60}$ per block when $w^{120/d}=2^{-60}$. Write $I,J,K$ for the order-two rows at $(w,d)=(i/2,2),((1+i)/4,3),((1+i)/8,5)$. Let $E_1$ be the row for $\operatorname{Li}_2(1/2)$ at stride two.

Equation (5.7) reads $\pi^2/32-\log^2(2)/8=2C_2(I)+2C_2(J)-C_2(K)$, where $C_s$ evaluates the row. Substituting $\log^2(2)=\pi^2/6-2C_2(E_1)$ yields the additional row

$$
D=192I+192J-96K-24E_1,\qquad C_2(D)=\pi^2.
$$

At an odd site prime to $30$, the coefficients of $D,B$ vanish and $C'$ is $9A/10$. Any combination of $A,B,C'$ that vanishes there also vanishes at $5p$ for primes $p>5$, by the same $C'/A$ equality at odd sites prime to 6. The $K$ component makes $D$ nonzero there. Thus $A,B,C',D$ are independent and the value fibre in their span is an affine three-dimensional space.

With $E'=10C'-9A$, define

$$
G=10B-6E'-3D,\qquad C_2(G)=\pi^2.
$$

For primes $p>5$, strip the common factor $2^{-\lfloor kp/2\rfloor}$ from the coefficient of the site $kp$. At $2p$ the normalized coefficients of $B,E',D$ are $144,288,-96$, and at $4p$ they are $-432,-288,-864$. At $3p$ the $B$ coefficient is zero and the $D$ coefficient is minus twice the $E'$ coefficient, since the canceled $A,C'$ terms leave only the $J$ component. All three rows vanish at $p$. These identities make the first four multiples vanish term by term for $G$. At $5p$ its normalized coefficient is $\pm3600$.

For order three let $T$ be the Borwein–Bradley row of value $672\zeta(3)$ and $V$ the row of the same value from Adegoke (6.16), using the stride and argument pairs $(5,(1+i)/8),(1,(1+i)/2),(3,(1+i)/4),(2,i/2)$ with weights $1536,3072,-4608,-8832$. At $p>5$ the normalized coefficient of $T$ is $\pm2048$, with $V$'s coefficient $3/4$ times it. At $2p$, $V$ is zero and $T$ is $-22528$ after normalization. Hence $W=4V-3T$, still of value $672\zeta(3)$, removes the entire first band and has normalized coefficient $67584$ at $2p$.

There are exact asymptotics for the odd parts of the three reduced denominators at native cut $X=120N$. They are

$$
\log\operatorname{den}_{\rm odd}(G_X)=(2/5+o(1))X,\quad
\log\operatorname{den}_{\rm odd}(T_X)=(3+o(1))X,\quad
\log\operatorname{den}_{\rm odd}(W_X)=(3/2+o(1))X.
$$

Here $R_X$ denotes the order-appropriate BBP sum of row $R$ through site $X$. To see this, for a row let $a_i$ be its coefficient at slot $i$ and $d_i=2^{\lfloor i/2\rfloor}a_i$ extended periodically modulo 120. At primes in any fixed band $(X/(H+1),X/H]$, multiplying $R_X$ by $p^s$ gives the residue of the rational number

$$
\sum_{k=1}^H\frac{d_{kr}\varepsilon^k}{2^{\lfloor k/2\rfloor} k^s},
\qquad r=p\bmod120,\qquad \varepsilon=(2/p).
$$

This follows from $\lfloor kp/2\rfloor=k(p-1)/2+\lfloor k/2\rfloor$. For $G$ and $H\ge150$, a prime $q\in(H/6,H/5)$ from Nagura has only one surviving multiple $5q$ in the sum with a $q$-pole. Its numerator is $\pm3600$, a unit at $q>25$. For $W$ and $H\ge75$, take $q\in(H/3,H/2)$ by the same theorem. Only $2q$ has a $q$-pole because $67584=33\cdot2^{11}$ is a unit there. For $T$ and $H\ge13$, apply Bertrand's postulate at $\lfloor H/2\rfloor$ to choose a prime $q\in(H/2,H]$. Then $q>5$, so $qr$ is a unit coefficient class modulo $120$ and its numerator is $\pm2048$. In each test $q$ is an auxiliary prime depending on $H$, distinct from the large shell prime $p$. Thus the shell rational is nonzero. The small shells are checked below for every unit $r$ and both signs. Each nonzero rational shell value certifies full order $s$ at all sufficiently large $p$ in that band. Sum finitely many bands and use the prime number theorem, then increase the number of bands without bound for the lower asymptotic. For the upper asymptotic $p^2>X$ allows at most order $s$, and $p>X/d$ with $d=5,1,2$ respectively has no contribution by the termwise zeros. The $p\le\sqrt X$ contribution is $O(\sqrt X\log X)$ outside the fixed coefficient primes. The odd coefficient denominators have bounded valuations independent of $X$, for a contribution of $O(\log X)$.

**Finite certificate.** The verifier checks $G,T,W$ at all unit coefficient classes and both signs through shell depths $149,12,74$, respectively, including the vanished shells.

**Enclosure consistency.** Exact rational intervals for the first two blocks and the remaining geometric tails overlap the independent Machin interval for $\pi^2$ in the case of $G$, and the independent $672\zeta(3)$ interval in the cases of $T,W$. For the latter interval, integrate $1/(1+xyz)$ over the unit cube to get $\eta(3)=3\zeta(3)/4$. Expand the integrand as $\sum_{j\ge0}(1-xyz)^j/2^{j+1}$. Each integrated numerator is between zero and one, so the first 64 terms bound the remaining error in $672\zeta(3)=896\eta(3)$ by $896\cdot2^{-64}$. The value identities follow from the analytic formulas above.

**Lean-supported paper proof.** For the ten synchronized heads of Phase 40 let $P$ retain coordinates $1,\dots,7,10$. Let $I$ embed an eight-tuple by repeating its seventh coordinate in slots $8,9$. Thus $PI$ is the identity and $I(\mathbb T^8)$ is the subtorus with equal $\pi^2$ coordinates. The difference characters $e_8-e_7,e_9-e_7$ generate exactly the annihilator of that subtorus. The retained rational row functionals are independent at fixed head cutoff by the Phase 40 last-pole argument. For every sufficiently large fixed ray cutoff the projected heads are jointly uniform, also after applying $I$ to get the diagonal law $I_*\lambda_8$ of the projected and re-embedded heads. In that law each common length-$\ell$ radix cylinder tuple has mass $b^{-8\ell}$ when the three $\pi^2$ words agree and mass zero otherwise. The nonrepeated coordinates are independent uniform coordinates. [Fixed-support orbit theorem](../../NormalityChecker/SmoothOrbit.lean#L207) · [Synchronized ten-head input](../phase40/w1-cyclotomic-classical-sol.md#m2-synchronized-ten-head-law-and-the-full-limit-constraint)

**Paper proof.** For the actual full-value tuple the Fourier test at $h\in\mathbb Z^{10}$ reduces exactly to its eight-coordinate test with frequency

$$
I^*h=(h_1,\ldots,h_6,h_7+h_8+h_9,h_{10}).
$$

At $I^*h=0$ the Fourier value is identically one. On any diagonal head cutoff with $b^N\|\mathbf x-\mathbf H\|_\infty\to0$, all first $N$ iterates of the projected heads and the projected full tuple differ by $o(1)$, uniformly, and the two head difference coordinates also vanish uniformly. Thus full-value convergence to $I_*\lambda_8$ is equivalent on such a diagonal to vanishing at each nonzero projected frequency. This gives the explicit dependence and removes both forced difference coordinates from the transfer criterion.

**Open.** The fixed-cutoff projected head theorem gives no rate at a tail-compatible diagonal. The full-value joint law and the individual normality statements are open here. The odd-height asymptotics describe native rational representations. The fixed-prime powers and the orbit length relative to the real tail still enter any digit transfer.

## 6. P3 and P4 · Euler's constant, Padé digit events and Cahen packets

### Euler's constant

**Paper proof.** Fix $d$ and a rational $w>1$ so close to 1 that $|1-w^j|\le\rho<1$ for $0\le j\le d+1$. Given any rational moments $m_1,\ldots,m_d$, choose a polynomial $P(X)=\sum_j q_jX^j$ of degree at most $d+1$ by $P(1)=P'(1)=0$ and

$$
\sum_{\ell=0}^k(-1)^\ell\binom k\ell P(w^\ell)=m_k\quad(1\le k\le d).
$$

The triangular equations specify $P(w^k)$. Interpolate at the distinct points, then correct the derivative by adding a multiple of $\prod_{j=0}^d(X-w^j)$, whose derivative at 1 is nonzero. Set $M_k=\sum_j q_j(1-w^j)^k$. The infinite log sum $\sum_{k\ge1}M_k/k=-P'(1)\log w$ is zero. All $q_j$ depend rational-linearly on the input moments and have fixed denominator support when those moments are integers.

For the generalized Vacca prefix $V_b(X)=\sum_{n=2}^X(-1+b\,\mathbf1_{b\mid n})\lfloor\log_b n\rfloor/n$ and $X=b^m-1$, telescoping gives $V_b(X)=mH_{\lfloor X/b\rfloor}-(m-1)H_X$. Choose $m_k=m-1-mb\,\mathbf1_{b\mid k}$, and add the zero-log carrier truncated at $X$. For every sufficiently large prime $p>X/(d+1)$ outside the fixed support the two polar parts at $p$ cancel: with $H=\lfloor X/p\rfloor$, the rational prefix multiplied by $p$ reduces to $mH_{\lfloor H/b\rfloor}-(m-1)H_H$ and the carrier gives its negative by Frobenius. Here $p^2>X$. The carrier error is $O_d(m\rho^X/X)$ and the Vacca prefix retains its $O_b(m/b^m)$ approximation to $\gamma$. A natural consecutive Vacca shell $[b^m,b^{m+1})$ itself has an off-radix pole for every large $m$. Take a prime in the top half, with $p\ge b^m$. Its only multiple in the shell is $p$, whose coefficient is $-m$, a unit at $p$. Thus ordinary shell summation retains this prime under every radix dilation. [Vacca–Addison endpoint identity and error](../phase38/w1-classical-scan-sonnet.md#4-f3--eulers-γ-exploratory-outside-bc-01bc-50)

**External input.** The Brent–McMillan quotient approximates $\gamma+\log n$ when its Bessel sums are truncated at $K=8n$. Use the error estimate and the Sondow identity from the cited papers. [Brent–Johansson](https://arxiv.org/abs/1312.0039) · [Sondow](https://arxiv.org/abs/math/0209070)

**Paper proof.** In the Brent–McMillan quotient write $B=\sum_{k=0}^K n^{2k}(K!/k!)^2$ and $A=\sum_{k=0}^K n^{2k}(K!/k!)^2 H_k$. For every fixed $d$ and all large $n$, at $p>K/(d+1)$ with $p\nmid B$, put $j=\lfloor K/p\rfloor$. All weights with $k<jp$ vanish modulo $p$. For $k\ge jp$, $pH_k\equiv H_j\bmod p$, since $p^2>K$. Therefore $pA/B\equiv H_j\bmod p$, extending the Phase 40 calculation from $j=1$ to all the first $d$ bands. On $n=b^m$, subtract the Phase 40 log approximant with first $d$ moments one. This removes each such pole outside the fixed support with $|G_n-\gamma|=\Theta(e^{-4n})$ as before, since $\rho<1/2$ makes the geometric remainder smaller at $K=8n$. The Sondow cancellation there uses the local unit $pZ_n$ in the zero-log carrier. For any fixed $J\ge2$, choose the least nonnegative CRT coefficient $c_n$ with $c_n\equiv p(A_n-T_n)(pZ_n)^{-1}\bmod p^J$ for all $n<p\le2n$, using the Sondow rational term $A_n$ and matched log prefix $T_n$ of Phase 40. Here $p(A_n-T_n)$ is locally integral and $pZ_n$ is a unit, so $A_n-T_n-c_nZ_n\in p^{J-1}\mathbb Z_p$. The binomial normalization has valuation one at each such prime. The CRT bound is $c_n<\prod_{n<p\le2n}p^J=\exp((J+o(1))n)$. Take atom moduli at most $\rho(J)=\exp(-(J+\log16+1)/2)$. The Phase 40 factor construction permits this bound with a positive lower bound on each factor increment and an absolute log coefficient sum at most a polynomial in $n$ times $4^n$. The fixed zero-log carrier can use $w=1+2^{-h}$ with $h$ large enough for the same bound, retaining its local unit at all sufficiently large primes. The truncation errors at $2n$, including the CRT coefficient on the carrier, are bounded by a polynomial times $(4^n+\exp((J+o(1))n))\rho(J)^{2n}$. This is $O(16^{-n}e^{-n/2})$ for all sufficiently large $n$, preserving the Sondow error scale. [Phase 40 carriers, Sondow CRT and error comparison](../phase40/w1-cyclotomic-classical-sol.md#m4-matched-harmonic-divisor-and-brentmcmillan-approximants-for-γ)

**Open.** The Bessel denominator primes dividing $B$, the Sondow coefficient heights, and the denominator powers at the fixed support can dominate the error scales. None of these representations supplies denominator exclusion for the full $\gamma$.

### Exponential Padé digit events

**Paper proof.** Fix $b\ge2$ and $x\in\{-1,1,2\}$. On the Phase 40 arithmetic progressions, the reduced Padé approximation $p_n/q_n$ has $\gcd(q_n,b)=1$, $q_n\to\infty$, and $|e^x-p_n/q_n|\le C_x/(nq_n^2)$. There is an explicit obstruction to short eventually periodic descriptions of an actual prefix. Take $L=\lfloor\log_b(c_x n q_n)\rfloor$ with $c_xC_x<1/2$. Every radix shift up to $L$ of $p_n/q_n$ is at distance at least $1/q_n$ from an integer, so the first $L$ digits coincide with those of $e^x$. If those digits agree with a rational of preperiod $u$ and period $d\ge1$ with

$$
b^{u+d}<\min(q_n,b^L/q_n),
$$

its denominator divides $b^u(b^d-1)$, so it differs from the Padé row by at least $1/(q_n b^{u+d})>b^{-L}$. Agreement of the $L$ digits, after subtracting the respective integer parts, would give a difference less than $b^{-L}$. The same separation applies to fractional parts because the Padé denominator is retained. Hence for unbounded $L$ this forbids all $u+d\le\log_b n-O_{b,x}(1)$. In the residue escape itself one can avoid every prime in any prescribed finite set by taking progressions for their product. Along each such progression, every large denominator has a prime outside the set. [Phase 40 residue progressions and Padé error](../phase40/w1-cyclotomic-classical-sol.md#m5-prescribed-radix-padé-residues-and-cahens-period-congruences)

**Open.** These are prefix exclusions for $e,1/e,e^2$ and progressions of approximant indices. Digit frequencies at positive-density positions remain open.

### Cahen's constant

**Paper proof.** Let $s_0=2$, $s_{j+1}=1+\prod_{i=0}^j s_i$ be the Sylvester terms. Then $1/(s_j-1)-1/(s_{j+1}-1)=1/s_j$, so the positive Egyptian form of Cahen's constant is $C=\sum_{j\ {\rm even}}1/s_j$. For every finite set of selected terms the reduced denominator of their sum is *exactly* their product. Indeed the Sylvester denominators are pairwise coprime, and modulo each individual denominator the numerator over the product is the product of the others, a unit. In particular every positive partition of the Egyptian terms into finite packets has at most finitely many packets integral after any power of a fixed radix. The terms with $b$-smooth denominators are finite because of pairwise coprimality. This excludes natural radix resets by regrouping these positive terms and applies to interleaved as well as consecutive packets.

There is a positive-prefix digit transfer at twice the logarithmic height. Write $P/Q$ for an initial even-index Egyptian sum in lowest terms and let $R$ be the product of the odd-index terms preceding the next even term. That next even term is $1+QR$. If $Q$ ends at $s_{2j}$ and $R$ ends at $s_{2j+1}$, then $s_{2j+1}=1+Q(R/s_{2j+1})$, so $R>Q$. More precisely $R\asymp Q^2$, as follows by setting $D_k=\prod_{i<k,\ k-i\ {\rm odd}}s_i$ and $r_k=D_{k+1}/D_k^2$. The recurrence $r_{k+1}=(1+1/(D_kD_{k+1}))/r_k$ makes $\log r_k$ bounded, since the sum of the positive logarithmic corrections converges. Here $Q=D_{2j+1}$, $R=D_{2j+2}$. The positive tail is thus $O(Q^{-3})$. The $b$-part of $Q$ eventually stabilizes by pairwise coprimality, and its off-radix part tends to infinity. Every shift $b^u P/Q$ eventually has distance at least $1/Q$ from any integer (once $Q$ is large), so the rational Egyptian prefix agrees with the first $\lfloor2\log_b Q-O(1)\rfloor$ radix digits of $C$. [Cahen's explicit continued fraction and Sylvester form](https://doi.org/10.1007/BF01332350)

**Open.** The full radix period of these approximants may exceed the digit transfer length. Finite packet regrouping and the exact prefix comparison do not control the actual digit law, including positive-density events or normality.

## 7. P5 · Reverse applicability to the fixed benchmarks

### BC-42. Full quadratic log height for reciprocal Fibonacci prefixes

**External input.** Use the Matiyasevich–Guy asymptotic $\log\operatorname{lcm}(F_1,\ldots,F_N)\sim (3\log\phi/\pi^2)N^2$. [Original paper](https://doi.org/10.2307/2322322) · [Statement in Sanna's work](https://arxiv.org/abs/2007.13330)

**Paper proof.** For $\psi_N=\sum_{n\le N}1/F_n$ one has

$$
\log\operatorname{den}(\psi_N)\sim \frac{3\log\phi}{\pi^2}N^2.
$$

Fix $H$. Let $r$ be the first Fibonacci index divisible by a prime $p$, and assume $r>N/H$. The strong divisibility identity gives $p\mid F_j$ exactly when $r\mid j$. The Euclidean algorithm on the indices follows from the Fibonacci addition rule and coprimality of consecutive terms. Let $h=\lfloor N/r\rfloor$. With $A=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ one has $A^r=F_{r-1}\mathrm{Id}+F_r A$. Expanding its $\ell$th power gives

$$
F_{\ell r}/F_r\equiv \ell F_{r-1}^{\ell-1}\pmod{F_r}.
$$

For $p>H$ all $\ell\le h$ are units, and hence all the $p$-divisible terms in the prefix have valuation $v_p(F_r)$ in their denominator. The reduction of $F_r\psi_N$ is $\sum_{\ell=1}^h F_{r-1}^{1-\ell}/\ell\bmod p$. Cassini's identity gives $F_{r-1}^2\equiv(-1)^r\bmod p$. For any complex $u$ with $u^4=1$, the polynomial $S_h(u)=\sum_{\ell=1}^h u^{\ell-1}/\ell$ is nonzero. At $u=1$ the terms are positive, at $u=-1$ the alternating sum is positive, and at $u=\pm i$ its real part is the positive odd-denominator alternating sum. The resultant with $u^4-1$ after clearing the denominators is a nonzero integer. Thus only finitely many primes, depending on $H$, can lose the full pole in these bands.

For $L_N=\operatorname{lcm}(F_1,\ldots,F_N)$, the loss $\log L_N-\log\operatorname{den}(\psi_N)$ can include primes of rank at most $N/H$ to valuations larger than those in $L_{\lfloor N/H\rfloor}$. Control that difference as follows. The matrix expansion above modulo $p$ after dividing by $F_r$ gives equality of valuations when $\ell$ is a $p$-unit. For odd $p$, multiplying the index by $p$ then increases the valuation by exactly one: divide the binomial expansion of $A^{rp}$ by $pF_r$ in its off-diagonal entry and all terms beyond the linear term vanish modulo $p$. For the intermediate binomial terms use $p\mid\binom{p}{j}$, and for the last term use $v_p(F_r^{p-1}/p)\ge p-2\ge1$. Iteration gives $v_p(F_{\ell r})=v_p(F_r)+v_p(\ell)$. Thus any additional log loss from small ranks outside the fixed prime exclusions is bounded by $\sum_{p\le N}\lfloor\log_p N\rfloor\log p=O(N\log N)$. The finitely many excluded primes cost $O_H(N)$ since each valuation is bounded by $\log F_N$ after multiplying by $\log p$. The total loss is at most $\log L_{\lfloor N/H\rfloor}+O_H(N\log N)$. Now let $N\to\infty$ and then $H\to\infty$.

The real tail of the reciprocal Fibonacci series is $\Theta(\phi^{-N})$, from Binet's formula. The exact prefix height is quadratic on the log scale against a linear tail exponent. This quantifies why the native prefix and fixed-support orbit route has a severe scale mismatch. The Lambert coefficients in algebraic radix $\phi$ are also explicit: expanding $1/(1-(-1)^n\phi^{-2n})$ gives $\psi/\sqrt5=\sum_{m\ge1}a_m\phi^{-m}$ with $a_m=\sum_{d\mid m}\chi_4(d)$ for odd $m$ and $a_m=\sum_{d\mid m,\ d\ {\rm odd}}1$ for even $m$. The integer-radix transfer would need a new argument at this algebraic radix.

### BC-01–07. A quantitative repetition obstruction

**External input.** Ridout's $S$-adic approximation theorem gives a lower bound $c_{\alpha,b,\epsilon}Q^{-2-\epsilon}\prod_{p\mid b}|Q|_p^{-1}$ for $|\alpha-A/Q|$ with $\alpha$ algebraic irrational and $A/Q$ reduced. [Ridout](https://doi.org/10.1112/S0025579300001182)

**Paper proof.** If a length-$L$ radix block starting after $u$ digits has period $d\le L$, repeat its first $d$ digits indefinitely after that prefix to get a rational with denominator dividing $b^u(b^d-1)$ and error at most $b^{-(u+L)}$. Its reduced factors supported on and off the radix are bounded by $b^u$ and $b^d$ respectively. The lower bound becomes $c_{\alpha,b,\epsilon}b^{-(1+\epsilon)u-(2+\epsilon)d}$. Consequently

$$
L\le (2+\epsilon)d+\epsilon u+O_{\alpha,b,\epsilon}(1).
$$

For bounded periods this gives $o(u)$ limits on the length of repetitions, including constant blocks, for every one of BC-01–07. For instance it excludes a bounded-cycle approximant with an almost exact positive-proportion digit reset at arbitrarily large positions. The bound leaves the frequency of shorter runs unresolved. [Fixed algebraic roster](../../docs/benchmarks/classical-constants.toml)

### BC-22 and BC-23–26. Different denominators through polylogarithms and quadratic logs

**Paper proof.** For BC-22 the two native height formulas in §5 show that changing representation cuts the odd-height exponent from $3X$ to $3X/2$ at the same site count. BC-23–26 admit matched log carrier constructions in four quadratic fields. In $K=\mathbb Q(\sqrt d)$ with $d=-1,-3,2,3$, write the target respectively as

$$
\frac{\log i}{2i},\qquad
\frac{\log((1+\sqrt{-3})/2)}{\sqrt{-3}},\qquad
\frac{\log((1+\sqrt2)^2)}{2\sqrt2},\qquad
\frac{\log(2+\sqrt3)}{\sqrt3}.
$$

In each case the argument is a norm-one element $w(t)=(1+t\sqrt d)/(1-t\sqrt d)$ on the parameter path from $0$ to $1,1/3,1/2,1/3$, respectively. Subdivide with rational parameters and use successive ratios $w_\ell$. They have norm one, can be made arbitrarily close to 1 in both embeddings, and their logs add to the indicated principal log (the real path is positive and the imaginary paths have total angle at most $\pi/2$).

For a fixed number $D$ of desired zero moments and a factor $w_\ell\ne1$, put

$$
R(X)=\prod_{j=1}^D(X-w_\ell^j)(X-\bar w_\ell^{\,j}),
\qquad P(X)=R(X)(1-X)/R(1).
$$

By sufficiently fine subdivision all these $w_\ell^j$ differ from 1, so $R(1)\ne0$. This polynomial has rational coefficients, $P(1)=0$ and $P'(1)=-1$. Its coefficients $q_j$ give $\log w_\ell=\sum_j q_j\operatorname{Li}_1(1-w_\ell^j)$ with first $D$ moments zero by binomial expansion. Take the difference between the embeddings and divide by $2\sqrt d$ (and apply the target's rational factor). Each series coefficient is then rational. At any odd prime outside the field discriminant and the fixed denominators, Frobenius either fixes or conjugates each argument, hence preserves the vanishing of the first $D$ moments at the indices $kp$, $1\le k\le D$. For $p>X/(D+1)$ and $p^2>X$, these indices are the only possible contributing multiples of $p$. The resulting rational approximants omit the first $D$ prime bands and have a geometric tail bound. This covers the real quadratic Dirichlet values as well as the two imaginary quadratic ones.

**Open.** None of the height results supplies a new radix digit-law status on the benchmark roster. In particular for BC-42 a transfer across the true arithmetic radix, and for BC-22–26 an orbit estimate at the tail-compatible height, remain open.

## 8. Exact replay

**Finite certificate.** Run `python -B scripts/phase41_stoneham_classical_sol.py`. The source AST audit reports zero floating-point or complex literals, true divisions and inexact calls. The replay uses integers or `Fraction`. It checks the three closed dyadic orbits and the third-order zero residue, verifies the one-sheet arithmetic inputs for both axes in §2, and checks 30 reciprocal starts and 21,138 cube cuts, including 19,682 at full depth. There are 15,040 exact BBP shell evaluations (9,536 for $G$, 768 for $T$, 4,736 for $W$), 83 Vacca shell cancellations with 151 Frobenius moment checks, 26 Bessel shell checks, and 18 radix-coprime Padé cases with exact digit agreement. It also checks 486 Fibonacci rank congruences with 164 full-pole instances, and four quadratic log endpoints with 12 zero moments.

**Arithmetic sanity checks.** The replay evaluates the one local sign-moment identity on the 64 distinct subsets of offsets $1,\ldots,6$, including the empty set. It checks the Sylvester denominator identity on the 255 distinct nonempty subsets of the first eight terms and the three BBP enclosure overlaps in §5. The spacing, asymptotic transfers and value identities follow from the written proofs and cited inputs.
