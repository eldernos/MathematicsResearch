# Phase 93, blind review A-blind-2

Base commit: `2729126c93dd62330b8a0d5fc197c58bbbe244a7`.

Blindness: I did not open `docs/phase93-dispatch.md`, anything under `notes/phase93/`, or any other file under `reviews/phase93/`. I used only the definitions and the candidate rate in the task message. No network access.

Evidence label: **Paper proof** (this file), plus finite numerical checks. Nothing here is kernel-verified. This is a cross-model review, not independent human peer review.

## 1. Verdict

| Claim | Verdict |
| --- | --- |
| liminf (1/N) log B_x(N, ε) ≥ I(ε) a.e., and the same for B*_x | **CONFIRMED** |
| limsup (1/N) log B_x(N, ε) ≤ I(ε) a.e., and hence for B*_x | **CONFIRMED** |
| Same constant for star and extreme discrepancy | **CONFIRMED** |
| The infimum defining I(ε) is attained at p = (1 − ε)/2 | **REFUTED** |

The candidate theorem is true. No cross-base obstacle remains: an explicit large family of bases gives *exactly* uncorrelated test functions.

Notation: B*_x is the persistent version (all M ≥ N) of the **extreme** discrepancy, as in the task. The star-discrepancy analogues are written D*_M.

## 2. The rate function

Write KL(q‖p) = q log(q/p) + (1 − q) log((1 − q)/(1 − p)) and f(p) = KL(p + ε‖p) for 0 < p < 1 − ε.

**Basic properties.**

- Pinsker gives f(p) ≥ 2ε², so I(ε) ≥ 2ε² > 0.
- f is strictly convex: binary relative entropy is jointly convex, and it is linear in direction (1, 1) only where q = p.
- f′(p) = log[q(1 − p)/(p(1 − q))] − ε/(p(1 − p)), with q = p + ε. It tends to −∞ at 0 and to +∞ at 1 − ε. So there is a unique interior minimiser p*.
- I is convex (partial minimum of a jointly convex function), hence continuous on (0, 1).
- I is strictly increasing: if ε₁ < ε₂ and p₂ is the minimiser for ε₂, then I(ε₁) ≤ KL(p₂ + ε₁‖p₂) < I(ε₂).

**Closed form.** Put λ = ε/(p(1 − p)). Stationarity says logit q − logit p = λ, so q = p e^λ/(1 − p + p e^λ). Combining this with q − p = λ p(1 − p) gives p = 1/λ − 1/(e^λ − 1). With λ = 2t and L = coth t − 1/t:

```math
\varepsilon=\frac{t\,(1-L^2)}{2},\qquad p^*=\frac{1-L}{2},\qquad q^*=p^*+\varepsilon,
```

```math
I(\varepsilon)=t\coth t-\frac{t^2}{\sinh^2 t}-\log\frac{\sinh t}{t}.
```

Here t > 0 is the unique root of the first equation; ε(t) increases from 0 to 1. Also I′(ε) = 2t. This is the classical Vajda tight lower bound for relative entropy at total variation ε, in the parametric form of Fedotov, Harremoës and Topsøe (attribution from memory, not checked against the paper). The derivation above does not depend on it.

**The symmetric point is not the minimiser.** At p = (1 − ε)/2,

```math
f'(p)=4\left(\operatorname{artanh}\varepsilon-\frac{\varepsilon}{1-\varepsilon^2}\right)<0 .
```

So (1 − ε)/2 < p* < 1/2 for every ε. The value there, 2ε artanh ε = 2ε² + (2/3)ε⁴ + …, strictly exceeds I(ε). Any argument that uses it gets a wrong rate.

**Small ε.**

```math
I(\varepsilon)=2\varepsilon^2+\frac{4}{9}\varepsilon^4+\frac{32}{135}\varepsilon^6+\frac{7072}{42525}\varepsilon^8+O(\varepsilon^{10}),
\qquad
p^*=\frac12-\frac{\varepsilon}{3}-\frac{8}{135}\varepsilon^3+O(\varepsilon^5).
```

**ε ↑ 1.** I(ε) → ∞, with I(ε) < log(1/(1 − ε)). More precisely p* = 1 − ε up to exponentially small terms, t is close to 1/(2(1 − ε)), and

```math
\log\frac{1}{1-\varepsilon}-I(\varepsilon)\sim(2t-1)e^{-2t}\sim\frac{\varepsilon}{1-\varepsilon}\,e^{-1/(1-\varepsilon)} .
```

The symmetric-point value is larger than I(ε) by log 2 in this limit.

| ε | p* | (1 − ε)/2 | I(ε) | 2ε artanh ε − I(ε) |
| --- | --- | --- | --- | --- |
| 0.01 | 0.496667 | 0.495 | 0.000200004 | 2.2e-9 |
| 0.1 | 0.466607 | 0.45 | 0.02004468 | 0.000022 |
| 0.5 | 0.324620 | 0.25 | 0.53229791 | 0.0170 |
| 0.9 | 0.099604 | 0.05 | 2.30218288 | 0.3478 |

## 3. Lower bound

Fix 0 < δ < I(ε). Choose η ∈ (0, ε) with I(ε − η) ≥ I(ε) − δ/2, then an integer K ≥ 4/η. Take any base b ≥ K. The digits d₁, …, d_M of x are independent and uniform on {0, …, b − 1}, and T_b^n x ∈ [d_{n+1}/b, (d_{n+1} + 1)/b).

Split the digits into coarse cells C_j = {a : a/b ∈ [j/K, (j+1)/K)}. For an interval [u, v):

- let A⁺ be the union of those C_j for which [j/K, (j+1)/K + 1/b) meets [u, v);
- let A⁻ be the union of those C_j for which that set lies inside [u, v).

Then d_{n+1} ∈ A⁻ implies T_b^n x ∈ [u, v), which implies d_{n+1} ∈ A⁺. Their probabilities satisfy P(A⁺) ≤ v − u + η and P(A⁻) ≥ v − u − η. There are at most K² distinct sets A^± as [u, v) varies, since each is a block of consecutive cells.

So D_M(x; b) > ε forces some block A to have digit frequency off P(A) by at least ε − η. The Chernoff bound for each tail is e^{−M I(ε−η)} (the lower tail is the upper tail of the complement). Hence

```math
\mathrm{Leb}\{x: D_M(x;b)>\varepsilon\}\le 2K^2e^{-M\,I(\varepsilon-\eta)}\qquad(b\ge K,\ M\ge1),
```

uniformly in b. Summing over K ≤ b ≤ e^{N(I(ε)−δ)} and all M ≥ N gives at most C e^{−Nδ/2}, which is summable in N. The finitely many bases b < K are handled by Borel's theorem: D_M(x; b) → 0 a.e. Therefore a.e. x has B*_x(N, ε) ≥ ⌊e^{N(I(ε)−δ)}⌋ for all large N. Since B_x ≥ B*_x, both lower bounds follow.

No cross-base independence is used. Boundary cells cost η, not a factor. The quantifier over M ≥ N costs one geometric series.

## 4. Upper bound

It is enough to make D*_N(x; b) > ε for some b ≤ e^{N(I(ε)+δ+o(1))}. This is stronger than the statement for D_N.

### 4.1 A trigonometric detector

Fix δ > 0. Choose η, θ > 0 with ε′ = ε + 2η + 2θ < 1 and I(ε′) ≤ I(ε) + δ/4. Let p = p*(ε′), ℓ = p + 2η < 1, J = [η, p + η) and

```math
G=\{z\in\mathbb T^N:\ \#\{n\le N: z_n\in J\}\ge N(p+\varepsilon')\}.
```

Let K_H be the Fejér kernel of degree H, let Z₁, …, Z_N be independent with density K_H, and set F(y) = Prob(y + Z ∈ G). This is 1_G convolved with a product kernel. So 0 ≤ F ≤ 1, F is a trigonometric polynomial with frequencies |h_n| ≤ H, and ∫F = |G| =: μ. By Cramér (or one binomial term),

```math
\mu=\mathrm{Prob}\big(\mathrm{Bin}(N,p)\ge N(p+\varepsilon')\big)\ge e^{-N(I(\varepsilon')+o(1))}.
```

**Detection.** Take y = (bx, b²x, …, b^N x) mod 1 and suppose D*_N(x; b) ≤ ε. Then at most N(ℓ + ε) of the indices 0 ≤ n < N visit [0, ℓ), so at most N(ℓ + ε + θ) of the indices 1 ≤ n ≤ N do (once θN ≥ 1). A point y_n ∉ [0, ℓ) reaches J only if ‖Z_n‖ ≥ η. So y + Z ∈ G forces at least θN indices with ‖Z_n‖ ≥ η.

For one coordinate, Prob(‖Z_n‖ ≥ η) ≤ ρ = 1/(4(H+1)η²). Hence F(y) ≤ (eρ/θ)^{θN} when eρ < θ. Put M₀ = I(ε′) + 1 and choose H, **independent of N**, with (eρ/θ)^θ ≤ e^{−M₀}. Then

```math
D_N^*(x;b)\le\varepsilon\ \Longrightarrow\ F(bx,\dots,b^Nx)\le\tau:=e^{-M_0N}\le\mu/2\quad(N\text{ large}).
```

The index n = 0 is deliberately excluded from y: the point x is shared by all bases and would correlate them.

### 4.2 Bases with no short relations

**Lemma.** Let H ≥ 1, N ≥ max(4H, 10) and B > max(6H, 40). Let b ≠ c be integers in [B, B(1 + N^{−2})] with |b − c| ≥ 4H. If |h_n|, |k_n| ≤ H and

```math
\sum_{n=1}^N h_nb^n=\sum_{n=1}^N k_nc^n,
```

then all h_n and k_n vanish.

*Proof.* Suppose not, and let d be the largest index with (h_d, k_d) ≠ (0, 0). Since (1 + N^{−2})^N ≤ e^{1/N}, the terms of degree below d contribute less than 3H B^{d−1} in total to h_d b^d − k_d c^d.

- If h_d = k_d ≠ 0, then |h_d (b^d − c^d)| ≥ |b − c| d B^{d−1} ≥ 4H B^{d−1}. Contradiction.
- If h_d ≠ k_d, then |h_d b^d − k_d c^d| ≥ b^d − H |b^d − c^d|. Here |b^d − c^d| ≤ b^d ((1 + N^{−2})^d − 1) ≤ 2b^d/N, so the left side is at least B^d/2. Then B < 6H. Contradiction. ∎

### 4.3 Second moment

Let B = ⌈e^{N(I(ε)+δ)}⌉ and S = {B + 4Hj : 0 ≤ j ≤ B/(4HN²)}. Then |S| ≥ B/(4HN²) and max S ≤ 2B. Write F_b(x) = F(bx, …, b^N x).

Expand in Fourier series. The integral of F_b is F̂(0) = μ, because Σ h_n b^n = 0 with |h_n| ≤ H forces h = 0. For distinct b, c ∈ S, the only surviving term in the integral of F_b F_c is h = k = 0, by the lemma. Therefore

```math
\int_0^1F_bF_c\,dx=\mu^2\qquad(b\ne c\in S).
```

The covariance is exactly zero; there is no error term. Since 0 ≤ F_b ≤ 1, Var F_b ≤ μ. So Var(Σ_{b∈S} F_b) ≤ |S| μ, and Chebyshev gives

```math
\mathrm{Leb}\Big\{x:\sum_{b\in S}F_b(x)\le |S|\,\tau\Big\}\le\frac{4}{|S|\,\mu}\le e^{-N\delta/2}\quad(N\text{ large}).
```

This is summable. So a.e. x has, for all large N, some b ∈ S with F_b(x) > τ, hence D*_N(x; b) > ε by 4.1. Thus B_x(N, ε) < b ≤ 2B. Letting δ ↓ 0 along a countable sequence gives limsup (1/N) log B_x ≤ I(ε). Finally B*_x ≤ B_x. ∎

## 5. Star versus extreme discrepancy

The four quantities (extreme or star, at time N or persistently for all M ≥ N) all have the same exponential rate I(ε) a.e. The lower bound is proved for the extreme discrepancy, the larger one. The upper bound is proved for the star discrepancy at the single time N.

The reason is that the large-deviation cost of an interval depends on its length, and [0, ℓ) realises every length. The extra freedom of arcs buys only polynomially many effective choices.

The crude comparison D ≤ 2D* must not be used for the lower bound: it yields only I(ε/2), which is about a quarter of I(ε) for small ε.

The same two arguments give a single-interval statement. For fixed ℓ ∈ (0, 1 − ε), the first base at which the frequency of [0, ℓ) exceeds ℓ + ε by time N grows at the a.e. rate KL(ℓ + ε‖ℓ). (In 4.1 use J = [η, ℓ − η).) Minimising over ℓ recovers I(ε), with optimal interval length p*.

## 6. Points to check in the proposed proof

1. It must not place the minimiser at p = (1 − ε)/2 (section 2).
2. It must not claim independence across all bases. For example, T_{b²}^n = T_b^{2n}. Sections 4.2 and 4.3 need only a subfamily of size e^{N(I+δ−o(1))} with pairwise orthogonality.
3. With a generic family such as all bases up to B, integer relations have to be counted. A crude count of (2H+1)^{2N} coefficient pairs does not close. The short window in 4.2 removes all relations instead.
4. Truncating an indicator directly is not one-sided. If the degree H grows exponentially in N, the spacing 4H destroys the count of bases. The Fejér-noise detector in 4.1 keeps H constant.
5. The shared point n = 0 has to be removed or it breaks exact orthogonality.

## 7. Numerical checks (finite, not part of the proof)

- Direct minimisation of f agrees with the closed form to better than 10⁻⁵⁸ at seven values of ε from 0.01 to 0.95, and the minimiser agrees to better than 10⁻²⁹.
- Series residuals are of the stated orders at ε = 0.01 and 0.02. The boundary ratio is 1.000007 at ε = 0.95. I′(ε) = 2t was checked at ε = 0.3 and 0.7.
- A pruned exhaustive search over all coefficient vectors found no relation for (H, N, B) = (1, 10, 1000), (2, 10, 1600), (3, 12, 2000), (5, 20, 20000) and (8, 32, 100000), on a sample of bases from the set S. A control pair violating the hypotheses did find one.
