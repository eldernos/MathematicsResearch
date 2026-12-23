# Linear-depth 3-adic hits and Padé at π/(2e)

## F2a · The least-representative criterion

**Paper proof.** Let *a*ₙ = *n*!/(2*n*+1)!!, *F*(*z*) = Σ *a*ₙ*z*ⁿ, and *B*(*z*) = exp(−*z*) + (*z*−1)*T*(*z*) for a fixed rational polynomial *T*. Write *c*ₙ = [*z*ⁿ]*BF* and *S*ₙ = Σⱼ₌₀ⁿ *c*ⱼ. The undeformed sequences (*T* = 0) are denoted by *h*ₙ and *U*ₙ respectively. Their interpolation uses *D*ⱼ = *a*ⱼ for *h*ₙ and *D*ⱼ = Σᵢ₌₀ʲ *a*ᵢ for *U*ₙ. For *n* = ρ + *pm* put

~~~math
G_{p,\rho}(x)=\sum_{j\ge0}(-1)^j D_j\prod_{i=0}^{j-1}(\rho+px-i).
~~~

For nonnegative integer *m*, this is (−1)ⁿ*n*! times the corresponding undeformed sequence. As in [GF-604](../../phase81/Analytic/README.md#explicit-exceptional-residue-classes-at-2-and-3), the normalized series *p*⁻ᵋ*G*ₚ,ρ has integral coefficients tending to zero, where ε is its row's content valuation before normalization. Each listed root modulo *p* is simple. On a root class with lift ξ, the normalized value has valuation *v*ₚ(*m*−ξ), by factoring the difference from the root and reducing the quotient modulo *p*. Outside the root classes its valuation is zero. The four partial-sum branches at 3 give the exact relations below.

| *n* mod 9 | ρ | ξ mod 3 | ε | Least index modulo 3ᵏ, *k* ≥ 2 | Depth achieved there |
| --- | --- | --- | --- | --- | --- |
| 3 | 0 | 1 | 0 | 3[ξ]ₖ₋₁ | At least *k*−1 |
| 6 | 0 | 2 | 0 | 3[ξ]ₖ₋₁ | At least *k*−1 |
| 7 | 1 | 2 | −1 | 1+3[ξ]ₖ₋₁ | At least *k*−2 |
| 8 | 2 | 2 | −1 | 2+3[ξ]ₖ₋₁ | At least *k*−2 |

Here [ξ]ⱼ is the least nonnegative representative of ξ modulo 3ʲ, and depth means the unnormalized valuation *v*₃(*n*!*U*ₙ). Write α = ρ+3ξ and *r*ₖ = [α]ₖ ∈ [0,3ᵏ). Then the depth on that branch is exactly ε−1+*v*₃(*n*−α). For fixed *c* > 0 and any *k* ≥ 2, simultaneous inequalities *v*₃(*n*−α) ≥ *k* and *cn* ≤ *k*+ε−1 have a nonnegative integer solution precisely when

~~~math
r_k\le\left\lfloor\frac{k+\varepsilon-1}{c}\right\rfloor.
~~~

Indeed the solutions are the terms *r*ₖ+ℓ·3ᵏ for integers ℓ ≥ 0 up to the displayed cutoff. Thus to exclude *v*₃(*n*!*U*ₙ) ≥ *cn* for all sufficiently large *n*, the exact requirement on each branch is the eventual strict reverse inequality. In the variable *m* modulo 3ʲ, the same requirement is ρ+3[ξ]ⱼ > ⌊(*j*+ε)/*c*⌋. For the normalized depth *v*₃(*m*−ξ) use ε = 0 in the cutoff, including on the 7 and 8 branches.

For the necessity of the eventual inequality, *U*ₙ = Σⱼ₌₀ⁿ *a*ⱼ*E*ₙ₋ⱼ > 0, where *E*ᵢ = Σₗ₌₀ⁱ (−1)ˡ/*l*! is nonnegative and *E*₀ = 1. Hence α is no nonnegative integer. The sequence *r*ₖ is nondecreasing and unbounded, since a bounded sequence would stabilize to such an integer. Infinitely many failing depths then furnish unbounded indices. Conversely, an unbounded sequence of hits has unbounded valuation, and its exact depth supplies a failing *k* at every hit. To exclude every positive linear slope, the equivalent growth condition is *r*ₖ/*k* → ∞. A positive power of 3ᵏ is sufficient, and growth arbitrarily slower than any such power can also suffice. On a plateau of *r*ₖ it suffices to test its last depth, where the cutoff is largest.

**Paper proof · Why spacing leaves a gap.** Two hits in one branch differ by a multiple of 3 to the smaller depth. A ternary integer with digits 1 at positions *b*₁ ≥ 2, *b*₂, … and zero elsewhere illustrates why spacing alone is insufficient. Recursively choose *b*ᵢ₊₁ > *b*ᵢ with *b*ᵢ₊₁ ≥ 2+⌈*c*Σⱼ₌₁ⁱ 3ᵇʲ⌉. Its truncations at those positions have exact depth *b*ᵢ₊₁ in the index variable and satisfy the linear-hit inequality with either ε = 0 or ε = −1. Adding an initial fixed residue modulo 9 works as well by including it in the cutoff. This is a control for the spacing argument.

## Coefficients, sums, and the first missing estimate

**Paper proof.** The polynomial parts of *c*ₙ and *S*ₙ are [*z*ⁿ](*z*−1)*TF* and −[*z*ⁿ]*TF* respectively. Let *d* clear the denominators of *T*. By the odd double factorial, all *a*ⱼ are 2-integral, so the normalized correction at 2 has valuation at least *v*₂(*n*!)−*v*₂(*d*). The two partial-sum rows have ε = 0 and reduction 1. Thus *v*₂(den(*S*ₙ)) = *v*₂(*n*!) whenever *v*₂(*n*!) > *v*₂(*d*). This late exact factor is a **partial-sum** result. The odd coefficient row already has ε = 1 and a root; the even coefficient row has ε = 0 and no root. The coefficient rows at 3 likewise differ from the partial-sum rows.

At 3 the normalized polynomial correction to either row has valuation at least *v*₃(*n*!)−*v*₃(*d*)−⌊log₃(2*n*+1)⌋, by the factorial-floor bound on each *a*ⱼ. This is *n*/2−O(log *n*). Below the correction valuation the undeformed valuation persists. At equality the correction can cancel, so a deep valuation of the full sum is used to force a deep valuation of the undeformed part only below the correction bound.

**Conditional.** An eventual strict reverse inequality for one fixed 0 < *c* < 1/2 on all four branches forces *v*₃(*n*!*S*ₙ) < *cn* at every sufficiently large index of any fixed deformation. The 2-factor and 3-factor of the reduced denominator then give *q* ≥ 2ⁿ·3⁽¹ᐟ²⁻ᶜ⁾ⁿ divided by a polynomial in *n*. The [GF-604 real error asymptotic](../../phase81/Analytic/README.md#every-fixed-exponential-and-the-remaining-approximation-gap) has size 2⁻ⁿ times a fixed power of *n*, so the reduced denominator times the absolute error would diverge along all indices in that deformation. The same argument applies to the doubled sums. The exact slope 1/2 test alone leaves the range *n*/2−O(log *n*) from GF-604 undecided.

**Open.** The first missing estimate is an all-depth lower bound on *r*ₖ on each actual branch, even the eventual strict cutoff for a single fixed *c* < 1/2. As one sufficient arithmetic input, if a root α were shown algebraic over ℚ, its integer minimal polynomial *P* has *P*(*n*) ≠ 0 for every nonnegative *n*. The factorization of *P*(*n*)−*P*(α) by *n*−α has 3-integral cofactor since α ∈ ℤ₃. Thus *v*₃(*n*−α) ≤ *v*₃(*P*(*n*)) ≤ log₃|*P*(*n*)| = O(log(*n*+2)). This is conditional on algebraicity of the actual interpolation root. A structural expression for the root or its defining series with an effective lower bound for its distance from ordinary integers would be an alternative input. A transcendence classification by itself gives no such quantitative bound.

## Lift and valuation certificate

**Finite certificate.** The checker reproduces the ten reductions and the roots at precision *p*²⁸ from GF-604, then lifts the four partial-sum branches through 3¹²⁷ in *m*, hence through 3¹²⁸ in *n*. For a stop at *j* = *pb* the omitted summands before normalization have valuations at least ⌊*j*/*p*⌋−⌊logₚ(2*j*+1)⌋. To certify precision *p*ᴸ after normalization by *p*⁻ᵋ it checks *p*ᵇ⁻ᴸ⁻ᵋ⁺¹ > 2*p*(*b*+1)−1. This inequality propagates to larger *b*, so the omitted normalized coefficients vanish modulo *p*ᴸ. Each digit is computed using the unit derivative and checked against all possible next digits. The [output](expected_output.txt) gives the full low-to-high ternary prefixes, sampled exact representatives and the lists of failing depths at slopes 1/2, 1/4 and 1/10.

For the unnormalized valuation, *n* = 3 is the only qualifying index at slopes 1/2 and 1/4, and *n* = 3 and 6 are the only ones at slope 1/10, over the whole range 1 ≤ *n* < *R*, where *R* = 2833509226200330599497523396283205338268453918561028500097495 is the least final representative across the four branches. Depths from 2 through 128 were checked, including all integer representatives within each cutoff. At depths above 128 the representatives are at least *R*. Outside the four branches the unnormalized valuation is at most zero. Across the four prefixes the longest observed zero increments are 5, 4, 4 and 3, respectively. The valuation controls compare exact convolution, interpolation and reduced denominators at both primes through *n* = 128 for the undeformed sequence and three deformations. These include a denominator divisible by 8, a denominator divisible by 9, and cases with strict cancellation when valuations tie.

**Open.** A finite prefix by itself permits a continuation with eventual strict inequalities or one with infinitely many long zero blocks satisfying the hit criterion. The actual roots have prescribed digits, so either extrapolation needs an estimate from their defining series. The next test is to bound the position of the next nonzero ternary digit by the current least representative. For slope 1/4 the precise bound at the end of every sufficiently late plateau is *k*+ε−1 < *r*ₖ/4. Checking longer prefixes only extends *R*.

## F2b · Direct and split Padé at the same endpoint

**Paper proof.** By the Wallis integral, *F*(1) = π/2, and every chosen multiplier has *B*(1) = exp(−1). Set *f* = *F* exp(−*z*) for the undeformed test. Its [*m*/*m*] Padé approximant has numerator and denominator of degree at most *m*, the denominator normalized by *Q*ₘ(0) = 1. Solve the *m* linear equations [*z*ⁿ](*Q*ₘ*f*) = 0 for *m* < *n* ≤ 2*m* and take the lower *m* + 1 coefficients of *Q*ₘ*f* for the numerator. Evaluate the rational function at *z* = 1 before reducing. The split alternative solves the same equations for *F* and exp(−*z*) separately and multiplies their rational functions. The product matches *f* through degree 2*m* and uses up to degree 2*m* in each polynomial. The two rational baselines are *U*₂ₘ and the product of the Wallis partial sum Σⱼ₌₀²ᵐ *a*ⱼ with *E*₂ₘ. Both approximate the identical target π/(2*e*).

For an enclosure, Machin's identity gives π = 16 arctan(1/5) − 4 arctan(1/239). To verify it, double the tangent of arctan(1/5) twice, then subtract the angle arctan(1/239) by the tangent subtraction formula to obtain tangent 1. The resulting angle is positive and less than 4/5, so it equals π/4. Alternating Taylor bounds for the two arctangents and exp(−1) give rational lower and upper bounds for π/(2*e*). The independent Wallis enclosure uses *a*ⱼ ≤ 2⁻ʲ and the same exponential bounds. The checker tests the two reference enclosures for overlap and certifies error signs and comparisons using the Machin interval in exact rational arithmetic. The displayed bounds round outward, and the checker verifies both decimal endpoints as rationals.

**Finite certificate.** The Padé orders are 1, 2, 4, 8, 12, 16, 20 and 24. Each solve has full rank, exact numerator and denominator degree *m*, a nonzero degree-(2*m*+1) residual, and no denominator zero at 1. The exact reduced *q* and certified error intervals for every endpoint value are in the [output](expected_output.txt). The direct Padé scaled error exceeds both partial-sum baselines at all eight orders. The split Padé scaled error beats both baselines at seven orders, with *m* = 2 the exception, but exceeds 1 at every tested order. At *m* = 2 both partial-sum scaled errors are below 1. At *m* = 24 the direct error lies in [5.63389297550, 5.63389297551]·10⁻³⁵ and its scaled error exceeds 3.25·10⁸¹⁸. The split error lies in [2.97676998331, 2.97676998332]·10⁻³⁸ and its scaled error exceeds 2.51·10⁴¹.

**Open.** The split test uses separate rational approximants for the two factors. The infinite monodromy of their limiting product remains the one in [GF-599 and BA-318](../../phase80/Analytic/README.md#why-the-displayed-pairs-fail-definition-4). The finite error comparisons leave open a denominator theorem for either Padé sequence and the existence of a different finite-monodromy representation at that endpoint. A next Padé test is to isolate the cross-factor gcd in the split endpoint value and compare an analytic error estimate with a denominator bound valid in *m*. The experiment yields no arithmetic classification of π/e.

**External input.** No independent arithmetic input about π/e or the four roots is used.

## Hail replay

**Finite certificate.** On Hail (Python 3.14.4), both invocations and all three byte comparisons exited 0. The output had 14,059 LF bytes. The checker has zero Python assert statements. The starting commit was 464dd94ba8af0211262d246bb9f5babe14c28a72 and its tree was 2dd2e96fe4ac168cc94969c15735370463f939a2. Cross-model review is not independent human peer review.

From this directory in a shell supporting binary pipes, the replay is

~~~sh
tar -cf - check.py inputs.json expected_output.txt | ssh -o BatchMode=yes hail '
set -eu
work=$(mktemp -d /tmp/phase82-f2.XXXXXXXX)
cleanup() {
  rm -f -- "$work/check.py" "$work/inputs.json" "$work/expected_output.txt" "$work/plain" "$work/opt"
  rmdir -- "$work"
}
trap cleanup EXIT
cd "$work"
tar -xf - check.py inputs.json expected_output.txt
hostname
python3 --version
python3 -I -B check.py > plain
python3 -I -B -O check.py > opt
cmp expected_output.txt plain
cmp expected_output.txt opt
cmp plain opt
sha256sum check.py inputs.json expected_output.txt plain opt
cd /tmp
cleanup
trap - EXIT
test ! -e "$work"
'
~~~

| File | SHA-256 of LF bytes |
| --- | --- |
| [check.py](check.py) | 9df7fc2740507802f62ac471c5844cc74a755e4adcf71047f7ebebf8488eadd6 |
| [inputs.json](inputs.json) | 94e8eb9043fe809999aa61df2dd89aa9e9430aabb9d481bf1fcdb04711836026 |
| [expected_output.txt](expected_output.txt), plain, opt | 7056a393f9df1143d0754b0365207b2a3c2b9e9725184fd45ecc188986c4c815 |
