# Moving windows in the cap-two field and reciprocal Lambert precision

Tracks J and K, based on `d4d98fd`. The two results below are **Paper proofs**. The cap-two proof uses Li's oscillatory estimate as **External input**. The script verifies the reciprocal calculation at six finite scales. Cross-model review is not independent human peer review.

## J. Rectangle discrepancy in moving windows

**Theorem.** A single computably presented real closed field can be selected with the paired generators of GF-152 and the sharp approximation properties of GF-102. For each tuple $y$ rational-linearly independent modulo the real algebraic numbers, each integer base $b\ge2$, and each fixed $0<\varepsilon\le1$, there is $C_{y,b,\varepsilon}$ such that the following holds. Take integers $T\ge2$, $u\ge0$ and $M\ge T^\varepsilon$ with $u+M\le T$. For every circular rectangle $A\subset\mathbb T^d$,

$$
\left|\#\{u\le n<u+M:b^n y\bmod 1\in A\}-M|A|\right|
\le C_{y,b,\varepsilon}\sqrt{M\bigl(1+\log(T/M)+\log\log(4T)\bigr)}.
$$

The logarithms are natural in the conclusion. Taking $M=T$ recovers the GF-152 prefix order. At $M$ of order $T^\varepsilon$ with $\varepsilon<1$, dividing by $M$ gives discrepancy $O_{y,b,\varepsilon}(\sqrt{(\log T)/M})$. This is a pointwise upper bound for a fresh selection. [GF-152 and its rectangle argument](../phase34/rectangle-followup.md) · [GF-150 and its type tests](../phase34/constructive-normality.md)

### Transfer and maximal moments within each block

Fix rational $0<\eta<1$. Write $H=2^j$, $R=H^4$, and $s_j=1+\lceil\log_2(j+1)\rceil$. Use all aligned dyadic blocks $B\subset[0,H)$ of lengths $L=2^k$ with $\lceil\eta j\rceil\le k\le j$. For each block, take all its prefixes and the endpoint grid of GF-152, with mesh $H^{-6}$. Let $M_{j,B}$ be the maximum of the absolute centered counts for these prefixes and smoothed anchored boxes on a matching chart. Center each summand by the reference Haar mean on the corresponding coset, as in GF-152. Set $P_{j,k}=s_j+j-k$.

Use the derivative seminorm, constant lattice and integer $G$ of GF-152 §1. In the grouping bound there, choose a moment cap $p_*=\lfloor j/E\rfloor$ with integer $E\ge16\log_2(G+2)/\eta$. Discard all $n<a_j$, where $a_j=(j+1)^3\lceil 2^{\eta j/4}\rceil$. For the products occurring in any $2p$th moment, $p\le p_*$, there are at most $2p_*$ frequencies with heights at most $R$. The grouping bound has parameter $W=O_G(j(G+2)^{2p_*})=O_G(j2^{\eta j/8})$. Thus the lower bound there on the nonconstant derivative norm is $b^{a_j-GW}/[2G(4p_*R)^G]$. The oscillatory bound makes each nonconstant chart integral at most $[1+4H(2R+1)^d]^{-2j}$ for all sufficiently large $j$. Constant frequencies match the reference exactly. The same coefficient sum bound as in GF-152, using the horizon $H$ for every block, gives an error at most one between the reference and chart moments. This applies to any deterministic time mask within $B$.

For a nonnegative ordered difference of two prefix-box parameters, write $L\rho$ for its total reference mean on the retained part of $B$. The proof of GF-152 §2 gives a reference $L^{2p}$ bound

$$
O_{Q,b,d}\bigl(\sqrt{pL}\,\rho^{1/4}+(j+1)^5\bigr),\qquad 1\le p\le p_*.
$$

Indeed the sum of variances in digit layer $m$ is bounded by $\min(2L\rho,C_Q Lb^{1-m})$, since only at most $L$ indices are active. Grouping indices into their $m$ residue classes gives the same Minkowski bound as in GF-152, with $L$ replacing $H$ in the square-root term. The digit truncation still uses $j$, so the remainder and additive term have the same upper bounds. Empty retained blocks contribute zero.

Now use the cumulative-mean bins of GF-152 §3 within $B$, dividing each marginal mean sum and the prefix time count by $L$. An increment at level $\ell\ge1$ has $\rho\le(d+1)2^{1-\ell}$ and there are at most $2(2^\ell+1)^{d+1}$ distinct increments. Depth $j$ leaves a mean bracket width at most $(d+1)L/H\le d+1$ in the count. At level $\ell$ use moment order $p_\ell=\min(P_{j,k}+\ell,p_*)$. Write $q_{j,k}=\min(P_{j,k},p_*)$. The union factor from the increments at level $\ell$ raised to the power $1/(2p_\ell)$ is bounded in terms of $d,E$ alone. When uncapped, $p_\ell\ge1+\ell$. When capped, $p_*\ge j/(2E)$ for large $j$. Both chains start at the all-zero function. Summing their maximal increments in $L^{2q_{j,k}}$ uses

$$
\sum_{\ell\ge0}2^{-\ell/4}\sqrt{P_{j,k}+\ell}\ll\sqrt{P_{j,k}}.
$$

The chart transfer adds at most one to each increment norm. Together the additive costs are $O_{f,b,\eta}((j+1)^6)$. Restoring the discarded indices costs at most $a_j$. Since $L\ge H^\eta$, both costs are $o(\sqrt L)$, uniformly in these blocks. This proves $\|M_{j,B}\|_{2q_{j,k}}\ll_{f,b,\eta}\sqrt{LP_{j,k}}$.

### One test for all blocks and scales

There are $2^{j-k}$ aligned blocks of length $L$. Taking their maximum costs at most $2^{(j-k)/(2q_{j,k})}$ in $L^{2q_{j,k}}$, bounded in terms of $E$ by the same cap argument. For large $j$ one has $q_{j,k}\ge s_j$ at every retained scale. Taking the maximum over at most $j+1$ scales in $L^{2s_j}$ costs at most $(j+1)^{1/(2s_j)}$. Hence

$$
\left\|\max_{k,B}\frac{M_{j,B}}{\sqrt{2^k P_{j,k}}}\right\|_{2s_j}\ll_{f,b,\eta}1.
$$

The maximum is finite and computably continuous on the chart. Its evaluation uses the fixed endpoint grid and finite Fourier projections, with no decisions on the cumulative means used in the proof. Use this normalized maximum in the GF-152 strategy, guessing a positive integer multiplier $C$ and the first tested level $J_0$, then raising its ratio to $C$ to power $2s_j$. With valid guesses its expected summand is at most $(j+1)^{-2}$ for $j\ge J_0$. The deterministic tail cutoff $\max(J_0,2^{s+v})$ for target error $2^{-s}$ under a prescribed prefix of length $v$ is total for every guess. Include these tests for all rational $\eta$, along with the existing field, type and recurrence tests. The fair selection gives the pointwise bound simultaneously at each chart in the new tower. [Fair selection, GF-101 D5](../phase31/cap-two-fields.md#d5-fair-selection-including-unknown-zero-cylinder-masses)

At the tower step keep the projected counts of GF-152 §4 for every tuple, including dependent ones, with the new supremum over block prefixes. For a circle rectangle the rounding error in a centered block count is $O_d(LRH^{-6})=O_d(H^{-1})$, followed by a bounded number of anchored pieces. The chart lattice $L_f$ and a specialization $z=f(t_0)$ satisfy $L_0(y)=L_f\cap L_0(z)$ by the same algebraic level-set argument. The old-stage term is its projected count for $z$, averaged over translates by the annihilator of $L_f$. As both block and prefix are kept fixed by translation, the uniform old-stage estimate passes through the average with exactly the same normalization. Starting at the real algebraic field, where the projected count vanishes, proves the estimate for every stage. For eligible tuples the projection subtracts volume. Expand and contract the intervals by $H^{-1}$ as in GF-152 §5 to pass from the Fejér smoothing to the ordinary indicator. The count bracketing costs $O_d(L/H+LH^{-3})=O_d(1)$.

Finally, use $H=2^{\lceil\log_2 T\rceil}$ and $L=2^{\lceil\log_2 M\rceil}$. For any fixed rational $0<\eta<\varepsilon$ the scale is tested whenever $T$ is sufficiently large. The window meets at most two aligned $L$-blocks, and its portion in each is a difference of at most two block prefixes. Here $L<2M$ and $P_{j,k}\ll1+\log(T/M)+\log\log(4T)$. The remaining finite horizons can be absorbed in the constant. The proof gives no matching lower bound, numerical onset or practical evaluation cost. GF-151's explicit all-prime schedules concern a separate construction. In its fixed-degree argument, moving to consecutive clock ratios tending to one would require quantitative protected-depth control for the moving anchor in the upward-closed sets. [GF-151, explicit clocks](../phase34/constructive-normality.md#6-polynomial-images-with-a-prime-at-every-term)

## K. Exact geometric contact at powers of three

**Theorem.** Use $h_n$ and $H_r$ for the normalized reciprocal Stoneham and Lambert coefficients at $c=3$. Let $K\lambda^r$ denote the compatible $3$-adic geometric tail of $h_r$ in GF-67. Then, for $r=3^s$, $s\ge1$,

$$
v_3(H_r+K\lambda^r)=2r/3+3.
$$

Thus $t=2r/3+3$ is the exact precision of the geometric formula $H_r\equiv-K\lambda^r\pmod{3^t}$ at these indices. For $r\ge9$ the class has exactly $2\cdot3^{r/3-3}$ representatives in $[-3^r,3^r]$, half of each sign. Even if one also uses the first nonzero error digit, for $r\ge27$ there are $2\cdot3^{r/3-4}$ representatives. [GF-67 in Lean](../../NormalityChecker/ReciprocalPeriodicity.lean) · [GF-67 and GF-71, lifted root and Lambert transfer](../phase28/reciprocal-stoneham-periodicity.md) · [GF-155, uniform-precision ambiguity](../phase34/reciprocal-modular.md)

**Proof.** Put $d_i=(3^i-1)/2$, $w_i=d_i-i$, and write $\mathcal A(X)=\sum_{i\ge0}3^{w_i}X^{d_i}$. This is $A(3X)$ in GF-67's notation, with constant and linear terms $1+X$. At each finite precision use its unique root $\zeta$ reducing to $-1$ and $\lambda=\zeta^{-1}$. Factor $\mathcal A=(1-\lambda X)B$ there, and write $C=B^{-1}=\sum_{k\ge0}(1-B)^k$, where the summation terminates modulo the chosen power of three. Then $K=C(\zeta)$ and

$$
h_r-K\lambda^r=-\lambda^r\sum_{d>r}[X^d]C\,\zeta^d.
$$

This is coefficient extraction from $C/(1-\lambda X)$. The additional identity $K=-\lambda/\mathcal A'(\zeta)$ follows by differentiating the factorization at $\zeta$. All formulas can be read in the finite ring, with enough lags retained for the working precision.

For a factor of $1-B$ from lag $i\ge2$, the term of degree $a$, $1\le a\le d_i-1$, is $3^{w_i}\zeta^{d_i-a}X^a$. Assign each such term weight $w_i$, an even integer. For a product monomial of total weight $w$ and degree $d$, one has $3w-2d\ge0$. If any factor has $i\ge3$, then $3w-2d\ge6$, since the defect contributed by that factor is at least $d_i-3i+2\ge6$. Put $r=3m$ and work modulo $3^{2m+4}$. A term with $d>3m$ must have $3w\ge6m+2$, hence even weight $w\ge2m+2$. The only weight in that range surviving the modulus is $2m+2$. There can be no lag $i\ge3$, since at that weight and $d>3m$ the defect is at most $4$. The surviving products use exactly $m+1$ factors from lag $2$, whose exponents are $1,2,3$.

After multiplying each coefficient by $\zeta^d$, every ordered choice of those exponents contributes exactly $3^{2m+2}\zeta^{4(m+1)}$. To have degree $>3m$, the total deficit from maximal degree $3(m+1)$ is $0,1,$ or $2$. The number of choices is $1+2(m+1)+\binom{m+1}{2}=(m+2)(m+3)/2$. It follows that

$$
h_{3m}-K\lambda^{3m}
\equiv-3^{2m+2}\zeta^{m+4}\frac{(m+2)(m+3)}2\pmod{3^{2m+4}}.
$$

When $m=3^{s-1}$, the factor $(m+2)(m+3)/2$ has valuation one. For $m=1$ this follows from $m+2=3$. For $m=3$ it follows from $m+3=6$, and for $9\mid m$ from $m+3\equiv3\pmod9$. By the exact divisor transfer $H_{3^s}=-h_{3^s}$, so the displayed congruence proves the theorem and gives the first nonzero error digit. Each asserted representative count follows because the working modulus divides $3^r$ in the stated range and the class is nonzero modulo $3$. At $r=9$ the first error digit in fact determines the coefficient within the size bound, since $3^{t+1}>2\cdot3^r$ there.

**Bounded attempt and stop.** The proof uses the first defect beyond the uniform geometric onset. Weight parity removes the next weight and makes the surviving contribution computable by a single count of exponent choices. The finite replay lifts the root and computes the geometric term via the derivative identity, separately from the integer lag recurrence and divisor sum. The resulting modulus, even with the error digit, still leaves exponentially many integer choices of both signs at arbitrarily large powers of three. This is an obstruction to recovering the coefficient from those residues and the inherited bound $|H_r|\le3^r$. The full recurrence determines the integer coefficient by a different computation. A real approximation argument for the summed value would still need to control the carries or supply small evaluated linear forms. The inventory's separation of coefficient periodicity, reciprocal orbit arithmetic and real digit laws applies here. GF-108's compensated approximation and GF-125/GF-154's moving-modulus identities concern $1/\alpha(2,3)$, while GF-109's depth drops concern $C_1(3)^3$. Irrationality of $C_{3,2}$ and fixed-frequency cancellation for the Stoneham reciprocal remain **Open**, as do the separate Euler-square sign-gap question and the cubic irrationality question. [Constraint inventory](../phase29/distributional-constraint-synthesis.md) · [GF-108 and GF-109](../phase31/lambert-reciprocal.md) · [GF-125](../phase33/reciprocal.md) · [GF-154 and Euler-square gap mass](../phase34/reciprocal-modular.md)

**Finite certificate.** On Hail, `python3 -B scripts/phase35_lambert_contact.py` verified the contact and the first error digit at $r=3,9,27,81,243,729$, and the two representative counts in their stated ranges. The inherited rectangle replay also passed its 1,548 mixed-frequency and 1,176 cumulative-mean bracket checks. [Exact Lambert script](../../scripts/phase35_lambert_contact.py) · [Inherited rectangle checks](../../scripts/phase34_rectangle_followup.py)

## Future Paper XVI upgrade

- In Part I of Paper XVI v2, update the abstract, Theorem D and its proof to state the GF-152 rate $O_{y,b}(\sqrt{(1+\log\log(4N))/N})$ on a new selected tower. Keep the eligibility definition, the algebraic starting field and the original paired shift for the simultaneous sharp recurrence claim. The GF-150 harmonic bound can serve as a shorter intermediate result. GF-152's proof of D replaces the weighted harmonic summation and its Erdős–Turán–Koksma step with mixed-frequency grouping, Haar coset moments, cumulative-mean bracketing, total candidate tails and projection through the field tower. The moving-window result above can be stated as an extension of that machinery.
- In the linear-form and height-test sections of Part I, record GF-150's algorithm returning rational $c>0$ and integer $A$ from names of a tuple in the selected tower so that $|h\cdot y|\ge c(1+\|h\|_\infty)^{-A}$ for each nonzero form value. Distinguish this output from numerical Fourier calibration. GF-150 gives conditional numerical rate constants for its harmonic bound given one valid integer calibration of Li's estimate for the fixed measure. GF-152's rectangle proof uses guesses and total cutoffs. Its stated result leaves numerical constants and a uniform effective onset undetermined. Preserve Theorem E's arbitrary coefficient-field obstruction and the separate scope of the certified analytic-vector and separated-subshift variants.
- Update the claim ledger and verification map when revising Part I. Label the strengthened discrepancy theorem **Paper proof** with **External input** and its arithmetic replays **Finite certificate**. The existing Lean support for finite selection and qualitative Weyl transfer covers those ingredients. A matching lower bound or a priority claim for the new rate would require additional evidence. [Paper XVI v2 source](../../papers/16-computable-badly-approx-normality-v2/paper.tex) · [Claim ledger](../../papers/16-computable-badly-approx-normality-v2/LEDGER.md) · [Verification map](../../papers/16-computable-badly-approx-normality-v2/VERIFICATION.md)
