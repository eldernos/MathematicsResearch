# Phase 45 Wave III · Stoneham windows, factorial reciprocal series and polynomial phases

For the classical Stoneham number `α₂,₃`, every observation radix `B = 5·2ᵖ` with `p ≥ 2` has strict upper discrepancy, with an explicit power-saving error in the bound for finite prefixes. More generally, a valuation window with residual modulus `uᵏ` gives a uniform component on intervals of shifts much shorter than `uᵏ`. Here `u > 1` means some prime divisor of `c` is absent from `B`. For a generalized Stoneham clock of rate `g`, Theorem 2 requires `1 < u < g²` and a positive asymptotic window length. This includes the classical case `g = u`. In base 3 the original number has a different reduction. Short rational orbit blocks reproduce its ternary digits up to Hamming density zero. Two counts of adjacent digit pairs then characterize strict upper discrepancy.

For bounded factorial shifts, an entirely rational test with adjustable lookahead characterizes rationality along sparse schedules. There are computable, algebraically independent examples of the everywhere-shifted factorial series whose shifts agree with Erdős #68 off a fixed sparse set. For polynomial phases, there is an exact digit order for infinitely many degrees and radices, including degree `p` in every odd prime radix `p`.

The theorems below carry **Paper proof**. The verifier supplies **Finite certificate** evidence for the indicated bounded checks. The sufficient conditions for a ternary discrepancy gap and for irrationality of the literal factorial series are **Conditional** until their count or corridor hypotheses are established for those exact inputs. No new Lean proof is supplied. Cross-provider AI review is not independent human peer review.

[Wave I open problems](w1-o1-open-problems-sol.md#8-o11--ranked-wave-iii-targets) · [Factorial Lambert constructions](w1-fg-partitions-lambert-sol.md) · [Polynomial phases and chains](w1-hj-phases-chains-sol.md) · [Exact verifier](../../scripts/phase45_w3_escalation_sol.py)

## 1. Effective uniform components in cross-radix Stoneham orbits

For `x_n = {Bⁿx}`, let `D_N(x; B)` be the extreme discrepancy over half-open intervals in `[0,1)` of the points with `0 ≤ n < N`. Write `D⁺` for its limit superior and `D⁻` for its limit inferior.

### 1.1 A bound for incomplete multiplicative cycles

**Lemma 1 (Paper proof).** Let `Q = uᵏ`, `u > 1`, and let `B` be coprime to `u`. There is a fixed divisor `d` of all sufficiently large `Q` such that the following holds for those `Q`. For any unit `r` modulo `Q`, any integer starting shift `a ≥ 0`, any `M ≥ 0` and any half-open interval `I ⊆ [0,1)`, put `y_i = (r Bⁱ mod Q)/Q`. With `K_u = ∏_{p | u}(1 − p⁻¹ᐟ²)⁻¹`,

$$
\left|\#\{a\le i<a+M:y_i\in I\}-M|I|\right|
\le \frac{d^2 M}{Q}+2K_u\sqrt Q(2+\log Q)^2 .
\tag{1}
$$

Choose a positive integer `t` with `Bᵗ ≡ 1 mod p` for each odd prime `p | u` and modulo 4 if `2 | u`. Put `d = ∏_{p | u} p^{v_p(Bᵗ−1)}`. At an odd prime, raising a number congruent to 1 modulo `p` to the `p`th power increases the valuation of its difference from 1 by one. The binomial expansion gives this also for `p = 2` once the original valuation is at least two. Raising to an exponent prime to `p` preserves the valuation, by the geometric factorization. Thus `Bᵗ` generates the kernel of reduction modulo `p^{v_p(Bᵗ−1)}` in each local unit group. The local kernel orders are powers of distinct primes. By the Chinese remainder theorem, `Bᵗ` generates their product, the kernel of reduction modulo `d`.

Let `H = ⟨B⟩` modulo `Q` and `P = |H|`. The coset `rH` is a union of at most `d` grids of spacing `d/Q`, with `P ≥ Q/d`. Each grid's interval count differs from its expected count by at most one. The full-cycle mean therefore differs from `|I|` by at most `d²/Q`.

For a character `χ` on `H`, set `G_χ(h) = Σ_{v∈H} χ(v)e(hrv/Q)` with `e(x) = exp(2πix)`. Additive orthogonality gives `Σ_h |G_χ(h)|² = QP`. For `h ≠ 0 mod Q` and `g₀ = gcd(h,Q)`, the value `|G_χ(h)|` is unchanged on the orbit `hH`. This orbit has at least `φ(Q/g₀)P/φ(Q)` elements because reduction of units modulo `Q/g₀` is onto and the index of the image of `H` is at most `φ(Q)/P`. Since `φ(Q)/φ(Q/g₀) ≤ g₀`, we get `|G_χ(h)| ≤ √(Qg₀)`.

Use the discrete Fourier expansion of the indicator of `I` on the residue grid, with Fourier coefficients divided by `Q`. At frequency `h ≠ 0`, its coefficient is at most `1/(2 min(h,Q−h))` in absolute value, by the geometric sum and `sin(πx) ≥ 2x` on `[0,1/2]`. Summing these bounds with weight `√g₀` costs at most `K_u(1+log Q)`. Indeed, pair the frequencies `h` and `Q−h`, majorize `√gcd(h,Q)` by `Σ_{j | gcd(h,Q)} √j`, and sum `1/h` over multiples of `j`. The resulting divisor sum `Σ_{j | Q} j⁻¹ᐟ²` is at most `K_u`.

Subtract the cycle mean from the indicator along the orbit. For a nonzero frequency modulo `P` the unnormalized time Fourier coefficient is bounded by `K_u√Q(1+log Q)` by the bound for `G_χ`. Remove the full cycles from the sum over the observation interval. The remaining shifts form a cyclic interval of length less than `P`. Its normalized time Fourier coefficients have absolute sum at most `2+log P`, by the same geometric sum bound and the harmonic sum estimate. Since `P ≤ Q`, their product is at most `K_u√Q(2+log Q)²`, within the `2K_u` allowance in (1). Restoring the cycle mean costs at most `d²M/Q`. This argument applies to any starting shift.

### 1.2 A family with a power-saving bound

**Theorem 2 (Paper proof).** Let `b,c,g ≥ 2`, `s ≥ 1` be integers, `gcd(b,c)=1`, and let every prime of `b` divide `B`. Set

$$
d_k=c^k b^{s g^k},\qquad X=\sum_{k\ge1}\frac1{d_k},\qquad
\lambda=s\max_{p\mid b}\frac{v_p(b)}{v_p(B)},\qquad
\theta=s\log_B b.
$$

Let `u` be the part of `c` supported on primes outside `B`, including their full exponents. Suppose `1 < u < g²` and `λ < gθ`. Put

$$
\rho=\frac{g\theta-\lambda}{(g-1)\lambda},\qquad
\sigma=\frac{g\theta-\lambda}{(g-1)\theta},\qquad
\eta=\min\bigl(\log_g u,\ 1-\tfrac12\log_g u\bigr)>0.
$$

Then

$$
D_N(X;B)\le 1-\rho+O_{b,c,g,s,B}\bigl(N^{-\eta}(1+\log N)^2\bigr).
\tag{2}
$$

Every word of length `L ≥ 1` has lower frequency at least `ρ/Bᴸ` and upper frequency at least `σ/Bᴸ`. The uniform component comes from the windows specified below. Within them, every consecutive segment of length `M ≫ u^{k/2}(1+k)^2` in the sense that the ratio tends to infinity is uniformly distributed with error tending to zero, uniformly in the starting shift and the interval tested.

Write `P_k = A_k/d_k = Σ_{j≤k} 1/d_j`. The recurrence `A_{k+1}=1+(d_{k+1}/d_k)A_k` shows that each prefix is reduced, since the ratio is divisible by every prime of `bc`. Let `a_k` be the least shift that clears all radix-supported factors of `d_k`. Counting valuations gives

$$
a_k=\max_{p\mid B}\left\lceil
\frac{v_p(d_k)}{v_p(B)}
\right\rceil=\lambda g^k+O(k).
$$

For `n ≥ a_k`, the shifted prefix has denominator exactly `Q_k = uᵏ`. Use the disjoint windows `W_k = [a_k,z_k) ∩ ℤ` with

$$
z_k=\min\bigl(a_{k+1},\lfloor\log_B(d_{k+1}/Q_k)\rfloor\bigr).
$$

Summing the valuations of `b` against `log p` gives `λ ≥ θ`, so `z_k = gθgᵏ + O(k)` even when `λ = θ`. These windows are eventually nonempty. The successive denominator ratios are at least two, so `0 < X−P_k ≤ 2/d_{k+1}`. For `n ∈ W_k`, the scaled tail is at most `2/(B Q_k) ≤ 1/Q_k`. Moving a rational orbit point by at most `1/Q_k` in circle distance changes an interval count only if it was within that distance of an endpoint. The two boundary neighborhoods have total length at most `4/Q_k` and can be covered by at most four half-open real intervals, with arbitrarily small enlargement in case of equality. By (1), every segment in `W_k` of length `M` contributes `M|I|` with absolute error at most

$$
(5d^2+4)M/Q_k+10 K_u\sqrt{Q_k}(2+\log Q_k)^2 .
\tag{3}
$$

The bound adds one copy of (1) for `I` and at most four for the boundary intervals, whose total expected count is at most `4M/Q_k` in the limit of vanishing enlargement. In particular (3) applies to the possibly incomplete window in any prefix.

Let `R(N)` be the number of selected shifts below `N`. The window lengths are `(gθ−λ)gᵏ+O(k)`. At `N=a_k` the geometric sum gives `R(N)/N = ρ+O((1+log N)²/N)`. At `N=z_k` the same calculation gives `σ` with that error. Between those endpoints the ratio is nondecreasing inside a window and nonincreasing in a gap. This proves the lower bound for every prefix and the upper-frequency subsequence assertion. If `a_K ≤ N < a_{K+1}`, the sum of (3) through `K` is bounded by a constant times

$$
\sum_{k\le K}(g/u)^k + (1+K)^2 u^{K/2}.
$$

Here `N` is comparable to `g^K`, and fixed early windows can be absorbed into the constant. Dividing by `N` gives the error in (2), including when `u=g`. Thus the selected shifts contribute `R(N)|I|/N` to every interval up to this uniform error. The other shifts can contribute anywhere between zero and `1−R(N)/N`. This gives (2). Applying the lower contribution bound to each cylinder, first at every prefix and then at the endpoints `z_k`, gives the two word-frequency bounds.

**Classical instances.** For `g=c`, `s=1`, write the series as `α_{b,c}`. For any fixed `b,c ≥ 2` with `gcd(b,c)=1` and any prime `r ∤ bc`, take `B=bᵖr` for any positive integer `p` satisfying `r < b^{p(c−1)}`. Then `u=c`, `λ=1/p`, `η=1/2`, and

$$
D^+(\alpha_{b,c};b^p r)\le\frac{c}{c-1}\log_{b^p r}r<1.
$$

For `α₂,₃` and `r=5` this holds for every `p ≥ 2`. For `α₃,₅` and `B=6` the bound is `(5/4)log₆2 < 1/2` because `2⁵ < 6²` implies `log₆2 < 2/5`. In these families every prime of `c` is absent from `B`, including from every positive power of `B`. Each such `B` is multiplicatively independent of `b` because of the prime `r`. Theorem 2 of Bailey–Borwein requires `c | B`. The Wave I strict limit bound is recovered on the classical windows. The new conclusions there are the power saving for all prefixes and uniformity on shorter segments. On generalized clocks the new range includes `b=3,c=5,g=3,s=1,B=6`, with `D⁺ ≤ (3/2)log₆2 < 3/5`. Its residual modulus `5ᵏ` grows faster than the window length, which is of order `3ᵏ`. The proof leaves the preclearance gaps and normality in the displayed cross-radices open. [Bailey–Borwein, Theorem 2](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf) · [Wave I, §2](w1-o1-open-problems-sol.md#2-o5--valuation-windows-across-radices)

## 2. Ternary digits of the binary Stoneham number

**Theorem 3 (Paper proof).** The separation estimate from `ST-10` relies on the Schmidt–Schlickewei Subspace Theorem as **External input**. For `α = α₂,₃`, set `d_k=3ᵏ2^{3ᵏ}`, `P_k=Σ_{j≤k} 1/d_j`, and `r_k=⌊log₃ d_k⌋`. Form a ternary digit sequence by using the digits of `P_k` at positions `r_k+1,…,r_{k+1}` and assign any digits to the finite initial segment. This sequence and `α` differ in `o(N)` of their first `N` digits. Thus the difference of their counts of each fixed word through `N` is `o(N)`, and the equivalence holds for simple normality as well as normality.

Set `m=r_{k+1}` and `U=⌊3ᵐP_k⌋`. For large `k`, the denominator of `3ᵐP_{k+1}` divides `2^{3^{k+1}}`, since `m≥k+1`. The omitted positive tail is less than `2^{-3^{k+1}}`. Indeed its upper bound is `2d_{k+1}/d_{k+2}`, using `3ᵐ ≤ d_{k+1}`, which is smaller than that grid spacing. The floor of `3ᵐα` therefore equals the floor of `3ᵐP_{k+1}`. The addition of the single term `3ᵐ/d_{k+1}` gives `U+C`, with `C ∈ {0,1}`. The condition for `C=1` is exactly `{3ᵐP_k}+3ᵐ/d_{k+1}≥1`.

If there is a carry, the last `v₃(U+1)` digits of the old integer are twos and become zeros. At most one other digit changes. The final zero run of the actual prefix of length `m` has length `o(m)`. To see this, use the pure-power separation bound of ST-10, namely `‖3ⁿα‖ > 3^{-εn}` eventually for every `ε>0`. If arbitrarily large prefixes ended with at least `δm` zeros for some `0<δ<1`, take `n=m−⌊δm⌋` and `ε=δ/2`. The final zeros would give `‖3ⁿα‖ ≤ 3^{-⌊δm⌋}`, a contradiction. Thus the Hamming error is `o(r_{k+1})` on each block. Summing the errors on the blocks, including the whole final block as an upper bound for a partial one, gives `o(N)` since `r_k ∼ 3ᵏlog₃2`. For any fixed `L`, each changed digit affects at most `L` word starts. [ST-10, pure-power separation](../ternary-stoneham-complexity.md#separation-of-shifts)

**Corollary 4 (Paper proof).** For each `N`, let `e_N⁰` be the fraction of the first `N` adjacent pairs outside `{00,22}` in the stitched sequence, and let `e_N¹` be the fraction different from `11`. Then

$$
D^+(\alpha;3)\le
1-\min\{1/30,\liminf_N e_N^0,\liminf_N e_N^1\}.
\tag{4}
$$

Strict upper discrepancy holds if and only if both limit inferiors are positive. In particular the exact test uses two integer counts on the specified short dyadic-orbit blocks. Across each join one may either use the actual stitched pair or discard the one crossing pair, since there are only `O(log N)` joins.

Use Theorem 3 to replace the fractions by actual ternary counts with error `o(1)`. If discrepancy exceeds `1−ε` with `0<ε<1/30`, either a witnessing interval or its circle complement is an arc of length less than `ε` containing more than `(1−ε)N` sampled points, counted with multiplicity. For large `N` there are consecutive sampled shifts in that arc. For the first point `z` of this pair, `‖2z‖=‖3z−z‖<ε`, so it is within `ε/2` of a fixed point of tripling, either 0 or `1/2`. All points in the arc are within `3ε/2` of that same fixed point. The corresponding pairs belong to `{00,22}` near 0 or to `{11}` near `1/2`. This proves (4) by taking limits. Conversely if one bad-pair count has lower density zero, choose a subsequence with that density tending to zero. For any fixed `L≥2`, all but a vanishing fraction of the length-`L` words on this subsequence have all their adjacent pairs allowed. They are either `0ᴸ, 2ᴸ` in the first test or `1ᴸ` in the second. Thus nearly all the empirical mass lies on a circle arc of length at most `2·3⁻ᴸ` about the corresponding fixed point. The interval containing it, or the complement if it wraps, gives discrepancy at least `1−2·3⁻ᴸ−o(1)`. Let `L` tend to infinity.

**Conditional.** A positive lower bound for both defect densities gives a ternary discrepancy gap via (4). Neither such a bound nor single-digit limiting frequencies are established here. The missing construction prime 2 makes the residual denominator `2^{3ᵏ}`, outside Theorem 2. The dyadic full period has length `2^{3ᵏ−2}`, whereas these blocks have length of order `3ᵏ`. The reduction controls digit carries even if a block orbit approaches a cylinder endpoint. It still requires estimates on the order in which the residues occur. [Wave I, §1](w1-o1-open-problems-sol.md#1-o4--the-ternary-orbit-of-the-binary-stoneham-constant)

## 3. Factorial reciprocal series

Write `q_n=n!` and fix a bound `C≥1`. Let `b_n` be integer shifts with `|b_n|≤C` and `q_n+b_n≠0`. Use `S=Σ_{n≥2}1/(q_n+b_n)` and finite sums `S_N`. The large-index estimates allow either sign and allow zeros among the shifts. Finitely many changes add a rational number. The literal #68 uses `b_n=−1` on this entire index range. The factorial branch of #264 requires all shifts nonzero and uses natural indices in Formal Conjectures, including the duplicate factorial at 0 and 1. Filling those two indices with positive shifts gives the direct implication from that branch to #68. The published negative answer for powers of two and the results for sequences asymptotic to factorials have different hypotheses. [Formal Conjectures #68](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/68.lean) · [Formal Conjectures #264](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/264.lean) · [Kovač–Tao, §2.1 and §6](https://arxiv.org/html/2406.17593v4)

### 3.1 A rational corridor with adjustable lookahead

**Theorem 5 (Paper proof).** For `H≥N>2` with `q_N≥2C`, use the three quantities below.

$$
Z_N=\lfloor q_NS_N\rfloor+1,\qquad
Y_H=S_H+\sum_{j=H+1}^{3H}\frac1{q_j},\qquad
R_H=\frac{2C+1}{q_H^2((H+1)^2-1)} .
$$

Say the test at `(N,H)` succeeds if `|Y_H−Z_N/q_N|≤R_H`. A rational `S` passes at every sufficiently large `N` for all `H≥N`. If the tests at `(N,H)` and `(M,J)` succeed with `N<M` and

$$
2q_M(R_H+R_J)<1,
\tag{5}
$$

then `Z_N/q_N=Z_M/q_M`. Consequently, for any fixed real `κ≥1` and any increasing sequence `N_i` with `limsup N_{i+1}/N_i<2κ`, rationality is equivalent to eventual success at `(N_i,⌈κN_i⌉)`. On an arbitrary increasing schedule `N_i` the equivalence still holds if one chooses `H_i≥N_i` with `4q_{N_{i+1}}R_{H_i}<1`.

To prove the enclosure, for `n>H` use

$$
\left|\frac1{q_n+b_n}-\frac1{q_n}\right|\le\frac{2C}{q_n^2},\qquad
\sum_{n>H}q_n^{-2}\le\frac1{q_H^2((H+1)^2-1)}.
$$

The second bound follows from the consecutive factorial ratios. The omitted unshifted tail beyond `3H` is at most `1/(3H q_{3H})`. Since `q_{2H}≥q_H²` and `q_{3H}/q_{2H}≥(2H+1)^H`, this last tail is at most `1/[q_H²((H+1)²−1)]`. It follows that `|S−Y_H|≤R_H`. Also `0<q_N(S−S_N)≤2/N<1`, by the same factorial ratios and the bound `1/(q_n+b_n)≤2/q_n` for `n>N`. For rational `S`, its denominator divides `q_N` eventually. Then `q_NS=Z_N`, which forces success.

A successful test gives `|S−Z_N/q_N|≤2R_H`. Multiplying the two approximation errors by `q_M` and subtracting gives the integer `Z_M−(q_M/q_N)Z_N` with absolute value at most the left side of (5). If successive tests on a tail satisfy (5), the common successor fractions converge to `S` and hence equal it. For `H=⌈κN⌉` and `M≤(2κ−ε)N`, Stirling's estimate gives `log(q_M/q_H²)≤−εN log N+O_κ(N)`. The other ratio `q_M R_J` tends to zero since `J≥M`. This proves the fixed-ratio claim. The arbitrary-schedule rule makes the first summand in (5) less than `1/2`, and the second tends to zero as before.

**Conditional.** For the literal #68, infinitely many failures along any one such schedule would prove irrationality. The test uses finite rational arithmetic, even though the unperturbed infinite tail involves `e`. Larger gaps are paid for by additional shifted denominators up to `H`. The proof gives no infinite sequence of failures for the literal shifts. Cook's strict-successor test handles consecutive factorial positions, and Wave I obtains sparse propagation up to a limiting ratio below two on its original single-level corridor. The new enclosure gives a signed rational test and quantifies the extra lookahead needed on longer schedules. [Cook, Theorem 4.1 and Proposition 4.2](https://wcook04.github.io/practical-formal-verification/papers/erdos68-factorial-reasoning-surface.pdf) · [Wave I, §3–4](w1-o1-open-problems-sol.md#3-o6--erdős-68-and-factorial-carries)

### 3.2 Computable transcendental examples

**Theorem 6 (Paper proof).** Fix `n_j=2^{2^{j-1}}` for `j≥1`. There is a computable sequence of shifts `b_{i,n}∈{−1,1}`, indexed by `i≥1, n≥2`, such that the numbers

$$
S_i=\sum_{n\ge2}\frac1{n!+b_{i,n}}
$$

are algebraically independent over `ℚ`. One may prescribe a finite sign prefix for each of finitely many sequences. Each shift sequence agrees with `−1` outside `{n_j:j≥1}` and its prescribed prefix, if any. Every pair of different values has Liouville difference. Thus the family of transcendental examples is dense in the value set of the `{−1,1}` shifts.

At an allowed index `n`, changing the sign changes the sum by `Δ_n=2/(q_n²−1)` in absolute value. The ratio `Δ_{n+1}/Δ_n` is at most `1/(n+1)²≤1/9`. If two completions of any finite prescription first differ at `n`, all later changes together can cancel at most `Δ_n/8`. Every finite prescription of the allowed indices therefore leaves infinitely many distinct values. For any finite list of variables the compatible values form the product of their separate infinite sets. A nonzero polynomial over `ℚ` cannot vanish on such a product. For one variable use the finite root bound. In more variables express the polynomial in the last variable, apply induction to a nonzero coefficient on the other sets, then choose the last variable outside the finite set of roots.

Enumerate all nonzero integer polynomials in finitely many variables with a reproducible ordering, for example by total degree plus coefficient height plus the largest variable index. At each stage, search all finite extensions of the current sign prescriptions for the variables of the next polynomial. The search can process more allowed indices in each variable simultaneously, in increasing order of cutoff, and use lexicographic order at each cutoff. The earlier choices and all fixed shifts through cutoff `N` give rational partial sums `Q_i`. Every completion lies within `2/(Nq_N)` of each `Q_i`, by the factorial tail bound. All values and partial sums lie in `[0,2]`, since `Σ_{n≥2}2/q_n≤3/2`. For a polynomial `P=Σ_e a_e X^e`, each box of completions is certified to avoid zero when

$$
|P(Q_1,\ldots,Q_m)|>
\frac{2}{Nq_N}\sum_{|e|\ge1}|a_e|\,|e|\,2^{|e|-1}.
\tag{6}
$$

This follows by integrating the derivative along the straight segment from the partial sums to a completion. There is a compatible tuple at which the polynomial is nonzero, by the product argument. Taking longer prefixes of that tuple makes the right side tend to zero and the left side tend to a positive value. Thus the finite-extension search terminates at every stage. Retain the certified choices. At stage `j` also extend the prescriptions for variables `1,…,j` through at least the first `j` allowed indices, filling any undecided entries with `−1`. Then every requested sign is computable from finitely many stages, and each earlier certificate is preserved under extension. Prescribe the first variable's signs through `N` to match any target sequence. The target and the constructed value share the same partial sum, with each tail in `[0,2/(Nq_N)]`, so their distance tends to zero as `N` grows.

Distinct constructed sequences must disagree infinitely often, since a rational difference contradicts algebraic independence. For a pair of sequences truncate the difference through a differing index `n_j`. The denominator divides the product of `(q_n−1)(q_n+1)` over the disagreements through that point, with logarithm at most `2j log(q_{n_j})` in the fixed-schedule version. Finite extra disagreements multiply this denominator bound by a constant. The first omitted differing index is at least `n_{j+1}=n_j²`, so the tail has absolute value `O(q_{n_{j+1}}^{-2})` and is nonzero by first-difference separation. Since `log(q_{n_j²})/(j log(q_{n_j}))→∞`, the rational approximations satisfy the Liouville inequalities for every exponent. The approximants have unbounded reduced denominators because they converge to an irrational limit. This proves the assertion. Each individual sum has full factorial support, while the Liouville argument applies to the differences.

**Corollary 7 (Paper proof).** There is a computable `b_n∈{0,−1}` whose perturbed index set has lower natural density zero and upper natural density one, for which `S` is transcendental and the factorial digit 1 has upper frequency one.

Use the scalar version of the polynomial avoidance procedure with choices `0,−1`. Their difference in the reciprocal is `1/[q_n(q_n−1)]` and also decreases by a factor at most `1/(n+1)^2`, so the same argument certifies avoidance. At stage `j≥2`, after each certificate, extend by all `−1` far enough to have perturbed proportion at least `1−1/j`. Call the endpoint `T`. Define `A` as the maximum of `T,3` and the product of the shifted denominators through `T`. Extend from `T+1` to `M=jA` by zeros. Every denominator through `N` divides `q_N` for `A≤N≤M`, since the shifted denominators divide the product, and the others are ordinary factorials. For these `N` the bound `0<q_N(S−S_N)<1` gives `⌊q_NS⌋=q_NS_N`. For `A<N≤M`, subtraction of `N⌊q_{N-1}S⌋` gives factorial digit one. Thus both the perturbed proportion and the deficit of ones are at most `A/M=1/j` at this endpoint. The forced extensions preserve every avoidance certificate. The factorial-position conclusion extends the irrational construction of Wave I F4. Zero shifts in this corollary are permitted on long intervals. The everywhere-nonzero family in Theorem 6 meets the pointwise shift restriction of #264, whose universal assertion remains open. [Wave I F4](w1-fg-partitions-lambert-sol.md#f4--shifted-factorial-reciprocals-and-finite-prime-supply)

## 4. An exact order family for polynomial phase digits

For a real polynomial `Q`, make the digits `d_n=⌊b{Q(n)}⌋`. Exact order `k` means every length-`k` word has frequency `b^{-k}` and some length-`(k+1)` word fails that test. Counts use overlapping starts.

**Theorem 8 (Paper proof).** Let `p` be an odd prime and `s≥1` with `s+1 | p−1`. If `Q` has degree `d=ps` with irrational leading coefficient, its phase digits in base `p` have exact order

$$
d+\frac{d+1}{s+1}-1.
\tag{7}
$$

For `s=1` this is `(3p−1)/2`, including the cubic result from Wave I. At `p=5,s=3` it gives degree 15 and exact order 18. At `p=7,s=2` it gives degree 14 and exact order 18.

Write `r=(d+1)/(s+1)`, an integer because `ps+1≡1−p mod (s+1)`. We have `1≤r≤p`. For consecutive positions in a word of length `L`, an integral Fourier frequency vector `h=(h_j)` can survive in the limiting phase law only if `Σ_j h_j j^i=0` for all `0≤i<d`. In fact, if the first nonzero moment is at `i<d`, the leading term of the resulting nonconstant phase polynomial in `n` is a nonzero integer multiple of the irrational leading coefficient. Weyl's polynomial equidistribution theorem then gives a zero mean. These moment equations are equivalent to `(X−1)^d | Σ_j h_j X^j` in `ℤ[X]`, by using derivatives at 1 and the monic divisor. For `L≤d` the only surviving vector is zero. For `d<L<d+r`, reduce modulo `p` to write the frequency polynomial as `(X^p−1)^s` times a polynomial of degree less than `L−d`. Its reduction has at most `(s+1)(L−d) < d+1` nonzero entries. A nonzero rational relation requires at least `d+1` nonzero entries, by the rank of a Vandermonde matrix on distinct nodes. Some nonzero entry is therefore divisible by `p`. The Fourier integral of an individual digit interval at that frequency is zero. Product Fejér approximation of the digit box now gives exactly the Lebesgue box probability. Indeed the one-coordinate phase marginals are uniform by Weyl, which controls the approximation errors at every digit boundary. This proves uniformity through length `d+r−1`.

For length `d+r`, retain the offsets

$$
T=\{ip+j:0\le i\le s,\ 0\le j<r\}.
$$

There are exactly `(s+1)r=d+1` of them. Taking the degree-`d` coefficient in Lagrange interpolation gives a primitive integral relation `h_t` proportional to `1/∏_{v∈T\setminus\{t\}}(t−v)`. It spans the relation space, and `Σ_t h_t t^d≠0`. Each denominator product has valuation exactly `s` at `p`. For `t=ip+j`, the `s` other nodes with that same `j` have differences `(i-i')p` of valuation one, since `s<p`. All other differences are units. On clearing denominators and taking the primitive relation, all its entries are therefore prime to `p`.

For completeness, the one-relation test for these offsets follows by taking the limit measure on the torus slice `h·y=β mod 1`, with `β=αΣ_t h_t t^d` and `α` the leading coefficient. Primitivity identifies the slice with a translate of a torus of codimension one. Its character integrals match the polynomial Weyl limits. Its individual coordinates have uniform marginals, and digit boxes are continuity sets. To compute their masses, condition Haar measure on the full torus on such a box `w`. There `p y_t=w_t+U_t`, with independent uniform `U_t∈[0,1]`. Reflect coordinates with negative coefficient. If `f` is the density of `Σ_t |h_t|U_t`, the conditional density of `h·y mod 1` at `β` is `p Σ_{m∈ℤ} f(pβ−h·w−C_-+pm)`, where `C_- = Σ_{h_t<0} h_t`. The unconditioned density of `h·y mod 1` is one, so the box mass on the slice is this conditional density times its full-torus mass `p^{−(d+1)}`. Disintegration gives the identity almost everywhere, and continuity extends it to every slice. The residues `h·w` run through all residues modulo `p`.

Decompose a uniform on `[0,|h_t|]` as uniform on `{0,…,|h_t|−1}` plus an independent uniform on `[0,1]`. The list of the sampled densities is then the circular convolution of a discrete sum law modulo `p` and the samples of the density of a sum of `m_0=d+1` unit uniforms. At `ζ=exp(2πi/p)` the discrete factor is a product of nonzero geometric sums, since `p∤h_t`. The unit-uniform factor, up to a translation and the factor `1/(m_0−1)!`, is `E_{m_0−1}(ζ,v)`, with `v={pβ}` in `(0,1)` and

$$
E_j(z,v)=(1-z)^{j+1}\sum_{k\ge0}(k+v)^j z^k.
$$

To see the formula, inclusion-exclusion on the unit cube gives the density at `x` as `1/(m_0−1)!` times `Σ_{k=0}^{m_0} (−1)^k binom(m_0,k)(x−k)_+^{m_0−1}`. Multiplying the generating series for samples at `x=l+v` gives exactly `E_{m_0−1}`. The recursion

$$
E_{j+1}=[v+(j+1-v)z]E_j+z(1-z)\partial_z E_j
$$

follows by differentiating the series and starts at `E_0=1`. For fixed `0<v<1`, all its roots are simple and negative. The constant and leading terms stay positive. At each root of `E_j`, the value of `E_{j+1}` has the sign of the negative of `E_j'` there. These signs alternate. They also give a sign change on the leftmost exterior interval, using the positive leading coefficient and degree `j+1`, and on the rightmost exterior interval up to zero, using the positive constant term. Induction starting with `E_1=v+(1−v)z` proves the root claim. Since `p` is odd, `ζ` is nonreal, so the unit-uniform factor is nonzero. The sampled masses are nonconstant. The marginal at the offsets in `T` would be uniform if the whole length-`(d+r)` word were uniform. Its failure proves (7). [Wave I polynomial-phase criterion](w1-hj-phases-chains-sol.md#1-polynomial-phases-and-quasipolynomial-constructions) · [GF-341 one-relation test](../phase44/w1-wildcard-sol.md#2-the-one-relation-divisibility-test)

Every digit has frequency `1/p`, so the expansion of the resulting real is canonical. The proof works with arbitrary lower real coefficients. The exact Markov discrepancy and logarithmic wrap constants from the other tracks concern different measures or orbits. The bounds for `ln 2`, ordinary `E(4)` and `E*(2)` stay at their previous values. [Wave I Markov discrepancy](w1-wildcard-sol.md) · [Wave I logarithm wrap analysis](w1-ab-wrap-recurrence-sol.md)

## 5. External status and formal statements

No EOP status change is warranted by these proofs. The literal ternary question `EOP-01` and literal #68 `EOP-03` stay **Open**. The radix classification `EOP-02` stays **Partially resolved**. Theorem 2 concerns actual classical Stoneham orbits in new quantitative scope and implies disjunctivity there. The normality verdict in the new observation radices remains open. The fixed-family powers-of-two result and open universal factorial claim retain **Partially resolved** for `EOP-04`. The other **Open** entries are `EOP-05`, `EOP-06` and `EOP-09`. The **Internal analogue only** entries remain `EOP-07`, `EOP-08` and `EOP-10`. The other **Partially resolved** entries are `EOP-11` and `EOP-12`. The vocabulary also permits **Conditional**, **Resolved with formal proof** and **Resolved in written proof**. None of those labels is warranted for these entries by this work. In particular the conditional implications in this note are criteria for properties of the named inputs. The same work warrants no BC or BF status change. The new bounds and proof notes are candidates for scoped quantitative evidence on registration. The factorial examples use selected shifts, and the phase result concerns a constructed family. Neither changes the fixed benchmark roster or answers a benchmark's open assertion. [EOP registry](../../docs/benchmarks/open-problems.toml) · [EOP schema](../../docs/benchmarks/OP-SCHEMA.md) · [BC and BF schema](../../docs/benchmarks/SCHEMA.md)

The following propositions are stated as Lean 4 formalization targets. They use the literal real-valued reciprocal and floor expressions, with integer shifts cast before addition. For #68 take terms `1 / (((n+2).factorial : ℝ) − 1)`. For #264 allow `b : ℕ → ℤ`, code boundedness by `∃ C : ℕ, ∀ n, (b n).natAbs ≤ C`, and impose `b n ≠ 0` and `(n.factorial : ℤ) + b n ≠ 0` separately before taking the real `tsum`. Start at `n+2` where the corridor theorem uses that index, and use the finite rational shift lemma to reattach any omitted terms.

1. **Rational enclosure and propagation.** For `C≥1`, admissible `b`, `H≥N>2` and `2C≤N!`, prove `|S−Y_H|≤R_H`. For a second test `J≥M>N`, under the two hit inequalities and (5), prove `Z_N * M! = Z_M * N!` in `ℤ`. If `S` is rational, prove that all sufficiently large `N` satisfy the hit inequality for every `H≥N`.
2. **Sparse full-support transcendence.** Existentially quantify `b : ℕ → ℕ → ℤ`. Require each `b i n ∈ {−1,1}`, with `b i n=−1` for `n≥2` outside the displayed schedule. For each `i` use the literal #264 real tsum, filling the first two shifts with 1. State `AlgebraicIndependent ℚ S` for the resulting family `S : ℕ → ℝ`. A computable witness can be formalized independently of the algebraic predicate. Adding rational initial terms preserves algebraic independence by translation of polynomials.
3. **Ternary stitching.** Define `r_k` by the unique power inequality `3^r≤d_k<3^(r+1)`. Let `D(n,x)=⌊3^(n+1)x⌋−3⌊3^n x⌋`. With `P_k` as above, assert convergence to zero of `N⁻¹·#{n<N : D(n,α)≠D(n,P_{k(n)})}`, where `r_{k(n)}≤n<r_{k(n)+1}` away from a finite initial range. Isolate the pure-power separation proposition as a hypothesis for the transfer lemma.
4. **Rational orbit window.** Prove (1) first from the finite hypothesis that reduction modulo `d` has kernel contained in `⟨B⟩⊆(ZMod Q)ˣ`; use `Q` divisible by `d` with the same prime support. Then apply it to Theorem 2 to prove the two bounds on the limit inferior and limit superior of counts in a base-`B` cylinder.
5. **Prime phase order.** For `Nat.Prime p`, `p>2`, `1≤s`, `s+1 ∣ p−1` and `Q : Polynomial ℝ` of degree `p*s` with irrational leading coefficient, express box frequencies as a `Tendsto` of word counts divided by `N`. Assert frequency `p^(-k)` for every length-`k` word with `k=p*s+(p*s+1)/(s+1)−1`, and existence of a length-`(k+1)` word whose limiting frequency differs from the uniform value. The finite moment and valuation lemmas can be formalized separately from Weyl and the torus slice argument.

**Finite certificate.** The companion script checks reduced Stoneham prefixes and window endpoints. Its orbit checks cover kernels, frequency-orbit sizes and full-cycle grids, along with exact minimum and maximum interval counts over all starting shifts for sampled single-grid cycles. It certifies the ternary floors and replays seven block Hamming counts. It also checks the dyadic periods, numerator classes and the pair criterion on sampled rational orbits. For the factorial series it checks enclosures, the lookahead inequality, an integrality cutoff and concrete polynomial-avoidance bounds. For the sampled prime phases it checks primitive moment relations, compares the Euler–Frobenius recursion coefficient by coefficient with the defining series, and checks the resulting values for nonvanishing at a primitive root. Both Python modes use exact integer and rational arithmetic. Limiting claims rely on the proofs above.
