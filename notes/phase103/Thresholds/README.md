# A common coefficient as fixed tolerances decrease

**Paper proof.** For every fixed 0<ε≤1/1000 the single coefficient **1600** suffices for all four sharp exponential rates. More precisely, for a Borel probability μ on the circle suppose the supremum T(H) of its integer Fourier coefficient magnitudes at |h|≥H is bounded eventually by

~~~math
C_\mu \exp(-1600\sqrt{\log H}).
~~~

The coefficient is chosen before ε, μ and every rate slack. Onsets and implicit error constants may depend on the fixed tolerance and measure. The conclusion holds simultaneously for any prescribed countable collection of injective lists of bases starting at trial one. For each fixed ε in this interval, for μ-almost every x simultaneously over the prescribed lists, log J divided by N converges to I(ε) for each of the four first failing trial indices J (instantaneous and persistent extreme and star). There is no assertion for a tolerance moving with N.

This proof compares **positive exponential moments**, charging selected coordinates in aggregate within dyadic blocks. A separate [factorial proof](Sparse.md) checks the alternative based on well-spread subsets, including the fourth moment. [Half-tolerance constants](Half.md) · [Loss ledger](Losses.md) · [Earlier analytic argument](../../phase102/Lower/README.md).

## Parameters and a baseline

Write I=inf D(v+ε‖v) over 0<v<1−ε, with D the Bernoulli relative entropy. The integral of (ε−s)/((v+s)(1−v−s)) over 0≤s≤ε gives D. It is strictly convex in v, with derivative of opposite signs at the two ends. Its minimum occurs at an interior p. The reciprocal variance is at least four and at v=1/2 at most 4/(1−4ε²) along this integral. Hence

~~~math
2\epsilon^2\le I\le 2\epsilon^2/(1-4\epsilon^2).
~~~

For p outside [1/4,3/4] the product in the denominator is at most (17/64)(47/64) throughout the integration range, contradicting the upper bound. Set q=p+ε, Z_v(t)=1+v(exp t−1), and τ=log(q(1−p)/(p(1−q))). Differentiation at the minimizer gives τ=ε/(p(1−p))≤16ε/3. As in GF-729, convexity in v gives

~~~math
\log Z_v(\tau)-\tau(v+\epsilon)\le-I\qquad(0\le v\le1).
~~~

For 0≤t≤8ε write α=exp t−1. Then α≤10ε, and at τ we have α≤6ε, using exp t≤1/(1−t).

For comparison an explicit **64/ε** follows from the earlier full-coordinate method. For bases at least exp(ε²N/16), use the [fixed-tolerance extension](../../phase102/Upper/README.md#other-fixed-tolerances) with D=40 and initial level 5. The required flag threshold is below 40 since exp τ≤1.006, and 6+√40 ∑_{l≥5}2^(−l/2)<10. The two-row cost 20 log 2 is below 16, the available decay at that cutoff.

For smaller bases discard s=⌊εN/4⌋, round outwards on a fixed grid with 2/g<ε/4 and keep excess ε/2. Use the earlier Fejér majorant with tilt 2ε, enlargement ε/64 at each end and length K=⌈4096/ε²⌉. Leakage ≤1/(2K·ε/64)≤ε/128. The centered Bernoulli exponential mean after subtracting the excess is at most exp(−ε²/2), by the bound 1/4 on the tilted variance. Enlargement and leakage multiply it by at most 1+3ε·5ε/128. Thus the mean is ≤exp(−ε²/4). The absolute Fourier sum is below 2 since it is at most 1+3ε(2+(2/π)(1+log K)), using K≤4097/ε² and monotonicity of ε log(4097/ε²) here.

With z=log b and u=z+6 log N, split at ⌈4u/ε²⌉, absorbing a shorter remainder into the last block. Use a fixed step with effective base >2K+2 at the finitely many small bases. Above N²⁰, every block length m≤12z/ε² eventually. A nonzero layer ending at local position j≥1 costs at most 2ʲCμ exp(−(64/ε)√((s+j−2)z)). Since s≥2, j≤12z/ε² and u≤1.3z, this is Oμ(exp(−u)). For instance split the decay exponent equally, using √(jz)≥ε j/√12 for the j term and √(sz/2)≥z for the u term in this base range. Below N²⁰ a block has length Oε(log N), and √(s log b) dominates log N. Split constant rows cost at most exp(−u). An intact row costs exp(−ε²(N−s)/4), summable after charging all bases up to exp(ε²N/16). Fixed-step progressions eventually split. The harmonic sum with the N⁻⁶ factor absorbs the block and layer counts. This baseline is a direct quantitative use of GF-729. Its 1/ε loss arises from paying for every coordinate.

## A common local experiment

For a local length m use the n=m−2 retained positions i=2,…,m−1. The points in a row are fractional parts of b^(a+di)x, with integer start a≥0 and step d≥1. Only the one-row argument needs progressions. For pairs use ordinary consecutive times in both rows. The same x is used throughout. Put j=i−1. Use the finite [GF-729 noise](../../phase102/Lower/README.md#noise-and-positive-brackets) at radius δ=m⁻¹² independently in the coordinates, with bandwidth K′=m(m¹⁴−1). Except on an event of probability ≤6m¹⁵m^(−4m) the shift bounds hold in both rows. This follows by bounding the normalized length-m¹⁴ geometric sum below by 1/2 on |u|≤1/(6m¹⁴) and above by 1/(2m²) outside δ, before taking power 2m.

For each fixed half-open arc J of length v and t in [0,8ε], let S be the retained hit count. The desired comparison is

~~~math
\mathbb E_\mu e^{tS}=Z_v(t)^n(1+O_{\epsilon,\mu}(m^{-8})).
~~~

It holds for each row with d log b≥ε²m/5 and bᵈ≥m²⁰. For two good rows with bases at least H=⌈exp(ε²m)⌉ the same estimate holds for the product with reference Z_v(t)^(2n). Good means every nonzero frequency vector of bandwidth K′ with highest occupied position j has signed frequency of magnitude ≥Hʲ. A single row meets its required bound exp(ε²mj/5) because the leading power dominates lower powers by a factor at least two, and b^(a+d(j+1))/2≥b^(dj). All estimates below are uniform in v and t within these ranges.

Split j=1,…,n into disjoint dyadic blocks starting at L=1,2,4,… and ending before 2L. In a block of h≤L sites expand the positive weight exactly:

~~~math
\prod_i (1+\alpha 1_J(x_i))
=\sum_{U\subseteq [h]}\alpha^{|U|}\prod_{i\in U}1_J(x_i).
~~~

For each fixed U bracket the event of all its sites hitting J by the translated hats of GF-729 on **only those sites**. Use one translation for this arc avoiding both endpoints by more than δ at all grid levels through l_f=⌈10 log₂m⌉. The excluded translation mass is O(δ2^l_f)=o(1). At level 5 start with products of the triangular partition. Discard impossible boxes, accept certain ones, apply possible and certain labels at the final level, otherwise flag when more than 32(αLr+log m) selected coordinates are active at mesh r=2^(−l). On a flag use labels one and zero. On other unresolved branches refine all active coordinates. Each child integral ratio including the refinement scalar is 1/2, 1/4 or 1/4. Nonselected coordinates have factor one. For U empty retain the constant one in both brackets.

At any one flag level, complete the unused shifts of inactive sites as in the [center-path proof](../../phase102/Lower/README.md#flag-mass-under-independent-length). Discarded histories cannot increase the bound. Integrated weights are path probabilities, and deterministic-level centers are independent uniform points. On a flag every selected center is in the enlarged arc of grid probability w≤min(1,v+3r). The avoidance and invariance under one grid step remove both extra δ slivers. At most four centers are active. Both statements allow wrapping and clipping; empty and whole arcs are deterministic.

Sum the possible-hit masses **with** their subset weights. They total (1+αw)^h. After division by that mass each coordinate independently has an unselected alternative of weight one or a selected center in the enlargement of aggregate weight αw. Thus its selected-active probability is at most 4αr/(1+αw). This calculation concerns the unrestricted possible configurations, before imposing the flag. Dividing by Z_v(t)^h costs at most exp(3αLr). Exponential Markov bounds the relative flagged weight by

~~~math
m^{-32}\exp((3+4(e-1)-32)\alpha Lr)\le m^{-32}.
~~~

On unflagged terminal leaves all uncertain coordinates have enlarged diameter ≤4m⁻¹⁰. Inactive labels persist. Enlarging and eroding by that amount changes the aggregate product means by factors exp(±O(αh m⁻¹⁰)), even when v is tiny, because 1+αv≥1. Early stops obey the same inclusions. Both bracket means are therefore Z_v(t)^h times 1+O(αh m⁻¹⁰+m⁻³² log m). Both are at least one by the empty subset. Multiplying over blocks and rows costs relative O(m⁻⁹+m⁻³² log²m). Product length is used here. No independence of the unsmoothed coordinates is assumed.

## Paying for Fourier coefficients

The sum of absolute Fourier coefficients of each hat is one. The initial sum of scalar weights over the block is (1+32α)^h. Each refined coordinate doubles the scalar sum. Since refinement occurs only below the flag threshold, the log absolute Fourier sum of either block bracket is at most

~~~math
32\alpha L+32\log 2\sum_{l=5}^{l_f-1}
 (\alpha L2^{-l}+\log m)
\le 34\alpha L+O(\log^2m).
~~~

This follows by bounding the total scalar mass separately at every stage, including stopped branches unchanged. It does not multiply a worst-case subset cost by the number of subsets. Multiplying each Fourier factor by the noise coefficient of modulus at most one preserves the bound and enforces the finite bandwidth.

Group nonzero terms by the last occupied **dyadic block** in either row. Every later block contributes its zero coefficient exactly. Its value cancels against the reference bracket mean. Earlier and current block means are at least one. Since ∑_{L′≤L}L′<2L over powers of two, the relative cost of the remaining absolute sums is at most exp(68αL+O(log³m)) per row. Integrating a character uses μ̂ at the actual combined frequency, so the exponents available on one and two rows respectively are at least

~~~math
1600\epsilon\sqrt{mL/5},\qquad
1600\epsilon\sqrt{mL}.
~~~

For the single row at general tilt the required main term is ≤680εL, strictly below 1600ε√(mL/5). For a pair it is ≤1360εL. Uniformly in 1≤L≤m, the remaining margin absorbs log³m and gives a saving faster than every inverse power for fixed ε. The envelope onset is eventually reached even at L=1. On excessive noise the upper bracket or true weight is at most exp(16εm) for two rows: each subset bracket is in [0,1] before weighting. Leakage is negligible. This proves the stated moment comparisons on the original probability space.

## Lower transfer including all base sizes

If z=log b>ε²N use m=N. Otherwise set u=z+6 log N, d=⌈40 log N/z⌉ and m₀=⌈2u/ε²⌉. Partition by residues modulo d. Keep any progression of length ≤m₀ intact, and split each longer one into m₀-blocks with the remainder absorbed in the last full block. For d>1, uniformly z<40 log N, d=O(log N), m₀=Oε(log N), so every progression eventually splits. If d=1 an intact block is the whole sample. Every split length satisfies ε²m≤4u+2ε²≤5dz eventually since dz≥max(z,40 log N). This inequality also holds for an intact d=1 block by N≤m₀. In the split regime bᵈ≥N⁴⁰. The full large-base regime also has b≥N²⁰ eventually. The minimum block length tends uniformly to infinity at fixed ε.

Complement a deficit to a positive excess on a half-open circular arc. A global excess forces an excess on a block for the same arc, by the weighted average including every original observation. Round outward on that block's mesh 1/m and omit its first two sites only in the auxiliary test. The retained count must be at least m(v+ε)−4. Infeasible counts contribute zero. At most m² grid arcs occur. The supporting tilt and moment comparison bound each probability by O(exp(−mI)), including the factor exp(4τ) and using Z_v(τ)≥1. This covers all lengths without division by v.

Each split block costs exp(−4u) or less before the constant and the grid count. There are at most N blocks, so summing costs at most a constant times N³N⁻²⁴ ∑_{b≥2} b⁻⁴. For the intact and full-length cases union over the first ⌊exp(λN)⌋ trials for any 0<λ<I costs O(N²exp(−(I−λ)N)). Thus the lower probabilities are summable. This progression argument uses the original μ, not an asserted decay bound for an arbitrary translated measure.

## Upper transfer by a bounded weight

For λ>I choose t>τ close enough and a fixed band radius a>0 such that, writing q_t=p exp(t)/Z_p(t),

~~~math
q_t-a>p+\epsilon,\qquad \lambda'=t(q_t+a)-\log Z_p(t)<\lambda,\qquad t<8\epsilon.
~~~

These follow by continuity and strict increase of q_t. The choices depend on slack. Use the arc [0,p), m=N, n=N−2 and

~~~math
Y=\exp(tS) Z_p(t)^{-n}1_{\{|S/n-q_t|\le a\}}.
~~~

Its support forces strict star failure eventually at the original length. The missing normalized weighted mass is exponentially small: above the band multiply by exp(d(S−n(q_t+a))) and apply the single comparison at t+d. The exponent per site is log Z_p(t+d)−log Z_p(t)−d(q_t+a), negative for small fixed d>0 by differentiation. Below the band use t−d similarly, keeping both tilts in [0,8ε]. Hence EY=1+O(N⁻⁸). On good pairs omit both band restrictions for an upper bound 1+O(N⁻⁸). On bad pairs or the diagonal bound one factor by exp(nλ′) and use the other first moment.

Discard bases below H=⌈exp(ε²N)⌉ among the first ⌈exp(λN)⌉ trials. Since I≥2ε², injectivity leaves M asymptotic to exp(λN). The [ordered partner bound](../../../NormalityChecker/Phase102Partners.lean) gives O(M N²(K′)³) exceptions. The variance of the sum divided by its squared mean is bounded by O(N⁻⁸)+O(N²(K′)³ exp(nλ′)/M), summable. Chebyshev bounds the chance of no failure. As in [GF-729](../../phase102/Upper/README.md), intersect the resulting almost-sure assertions over rational slacks and the predetermined lists. Eventual increasing floor prefixes pass persistently. Instantaneous star is the largest index, persistent extreme the smallest. In natural order j tests j+1, so the first failure is the last passing endpoint, including 1 and infinity.

## What remains

[GF-689 §3.4](../../phase95/Critical/README.md) supplies natural-order lower-rate failures for each c<√(I/ε), with the tolerance fixed first. It therefore bounds both the lower and full thresholds from below, without giving the same statement for upper failure. The integral estimates give √(I/ε) ∼ √(2ε). At the last block the absolute-sum method can cost order εN, whereas a coefficient at the known floor would pay order ε^(3/2)N. This identifies the first unmatched loss. It does not prove the true threshold is bounded away from zero.

For a counterexample one could allow a signed correction to a mixture of normalized early bumps, imposing decay only on the final law. The negative-part restriction in [GF-733](../../phase102/Sharpness/README.md) still applies if early success and the small all-base negative part persist there. Dropping the latter avoids that contradiction but requires the correction to leave the sum nonnegative, preserve every previous event integral to summable accuracy and cancel all large modes at once. For a previous test with absolute coefficient sum L, a low-mode leakage budget η/L suffices for error η. The zero mode must be unchanged. No such correction was established. Individual positive stages or local cancellations do not imply a positive exceptional limsup mass for one limiting measure.

## Worked finite check

For eight sites with hit probability 2/5, choose three sites with at most one among the first three. This leaves 40 of the 56 subsets. The normalized all-hit average has mean one and its weighted count has law 3+Bin(5,2/5). Its fourth central moment is 474/125. Dividing by 56 instead would give mean 5/7. The [checker](check.py) enumerates all 256 binary patterns and also uses the independent binomial identity. It tests the numerical margins, clipped path weights and six invalid substitutions. Run `python3 -I -B check.py` and `python3 -I -B -O check.py` here and compare to [expected.txt](expected.txt). This small example illustrates the denominator and truncation calculation only.
