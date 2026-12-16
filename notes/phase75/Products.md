# Signed products on a subsequence of ternary cuts

**Kernel-verified implication.** The [formal proof](../../NormalityChecker/Phase75Product.lean) treats an arbitrary set of sampled positions. The arithmetic upper estimate for the Pell application is open.

Let *x* be irrational and let *s*ᵢ = sin(2π·3ⁱ*x*). For a set *A* of nonnegative integers, sample the pairs (*v*, *w*) = (*s*ₜ, *s*ₜ₊₁) with *t* ∈ *A* and *t* + 1 < *N*. Write *P* for the sum of 2*vw*, *Q* and *Q*₄ for the sums of *w*² and *w*⁴, and *B* for the number with *vw* < 0.

Assume each sufficiently late index has the form *t* + 1 + *r* for some *t* ∈ *A* and 0 ≤ *r* < *G*. Write *H* = (9ᴳ − 1)/8. If

```math
\liminf_{N\to\infty}\frac{P}{Q}
   < \frac23+\frac{2}{81H^2},
```

then both outer ternary digits of *x* recur. In fact there is a fixed positive constant times *Q* that bounds each digit count below for infinitely many *N*.

## Proof

The triple-angle formula gives *w* = 3*v* − 4*v*³, so |*w*| ≤ 3|*v*|. For *vw* ≥ 0,

```math
2vw-\frac23w^2=\frac83v^3w\ge\frac8{81}w^4.
```

When *vw* < 0, adding 224/81 on the left suffices since both absolute values are at most one. Summing gives (2/3)*Q* + (8/81)*Q*₄ ≤ *P* + (224/81)*B*.

Let *F* be the sum of the first *N* squared sines. Charging a late index to its covering second cut costs at most 9ʳ times the squared sine at that cut. For a fixed *t*, any offset is charged at most once. Thus *F* ≤ *H Q* + O(1). The [ternary energy theorem](../../NormalityChecker/Phase72Sine.lean) gives divergence of *F*, so *Q* tends to infinity. The inequality |*s*ᵢ₊₁| ≥ 3|*s*ᵢ| − 4*s*ᵢ² telescopes to bound the sum of the first *N* absolute sines by 1 + 2*F*. In particular the sampled sum of |*w*| is at most 2*H Q* + O(1).

For *a* = 1/(2*H*), the tangent bound *w*⁴ ≥ 3*a*²*w*² − 2*a*³|*w*| follows by factoring the difference as |*w*|(|*w*|−*a*)²(|*w*|+2*a*). Consequently *Q*₄ ≥ *Q*/(4*H*²) − O(1). Inserting this into the preceding sum makes *B* at least a fixed positive multiple of *Q* on a subsequence under the strict hypothesis. Opposite signs give switches between the two halves of the unit interval. In the full sequence their directions alternate. Each direction forces its own outer trit, so the smaller outer count is at least (*B*−1)/2.

The Pell version in `pell_ratio_test` has separate covering and row hypotheses. The fourth-root variant `pell_fourth_test` also requires two signed lower estimates of the form `DefectInput`. Their [paper source](../phase72/Defect.md) is GF-578. Neither implication supplies the missing upper estimate.
