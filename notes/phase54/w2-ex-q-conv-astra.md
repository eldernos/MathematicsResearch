# Phase 54 Wave II — Quadratic convolution, higher orders and compact Lean certificates

**Paper proof.** Write σ for Lebesgue measure on [0,1]. Let βₕ be the infimum of $\mu([0,1])^h$ over finite positive measures supported on [0,1] with $\mu^{*h}\ge\sigma$. Then

$$
\beta_2>\frac{117}{100},\qquad
\beta_3>\frac{231}{200},\qquad
\beta_4>\frac{117}{100},\qquad
\inf_{h\ge5}\beta_h\ \ge\ \frac{5667}{5000}\ >\ \frac{17}{15}.
$$

In fact each individual βₕ for h ≥ 5 strictly exceeds 5667/5000. Every even degree inherits the quadratic bound. The 406-row quadratic result raises the Wave I threshold by 7/1000. Uniformity in h follows from a finite cover of an interval of exponents and a separate check of the small degrees.

**Finite certificate.** The quadratic witnesses, the higher-order rows, all three compact families and the proposed Hail search are in the [portable manifest](manifests/q-jensen-shell-hail-spec.json). The [exact verifier](../../scripts/phase54_w2_ex_q_astra.py) reads the manifest locally. The new bounds have paper proofs using these finite certificates. The **Kernel-verified** benchmark in the existing Lean development is 111/100. The **Lean-supported paper proof** label does not apply to these increases. The digit application uses an **External input** specified below. **Conditional** applies to the approximate-domination implication for atomic measures in §5. Optimality and the next quadratic targets are **Open**. This work was self-reviewed. Cross-model review is not independent human peer review.

## 1. A joint shell inequality for every order

**Paper proof.** Suppose a feasible μ has mass power at most B = 1+d. Multiplying μ by a constant ≥ 1 preserves domination and gives mass exactly M = B^{1/h}. Write ν = μ^{*h} = σ+ρ. Then ρ is positive of mass d. Choose 1 ≤ k ≤ h/2, put q = 2k/h and write λ = M^{2k-h} = B^{q-1}. On a product of h copies of [0,1] put

$$
t=\sum_{i=1}^h x_i,\qquad
u=\sum_{i=1}^k x_i-\sum_{i=k+1}^{2k}x_i .
$$

We have |u| ≤ min(k,t,h−t). The last bound follows by replacing each xᵢ by 1−xᵢ, which changes the sign of u. If w is an even cosine polynomial and w(u)+a(t) ≥ 0 pointwise, integration against μ^{⊗h} and division by M^{h-2k} give

$$
0\le\int w\,d(\mu^{*k}*\widetilde{\mu^{*k}})+\lambda\int a\,d\nu .
$$

This λ accounts for the coordinates outside the two blocks. For the convention $\widehat\nu(f)=\int e^{i\pi ft}\,d\nu(t)$, integrating $\cos(\pi f u)$ against the difference measure gives $|\widehat\nu(f)|^q$.

For k = 1 take $a_j\ge\sup_{0\le u\le j/H}(-w(u))$ and use it on the shell where $\min(1,t,h-t)$ is between $(j-1)/H$ and $j/H$. Each shell on [0,1] contributes $a_j/H$ to the σ integral. Shells at a common endpoint are both included when bounding the residual. The signed numbers $a_j$ are allowed. If termwise Fourier estimates give $\int w\le J+\int V\,d\rho$, each row excludes its sector when

$$
J+\lambda\,\frac1H\sum_{j=1}^H a_j+
d\max\bigl(0,\sup_t[V(t)+\lambda a(t)]\bigr)<0 .
\tag{1}
$$

For arbitrary k in the uniform family, w has integer frequencies, is even and has period two. Since the nested maxima obey $a_1\le\cdots\le a_H$, on sums t ≤ 1 the same shell inequality holds since |u| ≤ t, and on t > 1 we use $a_H$ globally by periodicity. For the residual part the verifier uses the global $a_H$ everywhere, together with $\sup_{[0,2]}V$. It retains the finer shell average for σ.

At a non-even frequency write $\widehat\sigma(f)=s e^{i\theta}=z$. With $g_f(t)=(|z+d e^{i\pi ft}|-s)/d$, convexity of the norm gives $|\widehat\nu(f)|\le s+\int g_f\,d\rho$. Concavity of the scalar power then gives

$$
|\widehat\nu(f)|^q\le s^q+q s^{q-1}\int g_f\,d\rho .
\tag{2}
$$

This order of the two inequalities matters when q < 1. A lower term uses the increasing chord below $r^q$ on $[\max(0,s-d),s+d]$, followed by a rotated lower projection for r. At an even frequency use a cap $d^q$ or the tangent at d with a sector secant. The selected projection has nonnegative integral, which permits rounding its coefficient upwards. The two boundary half-plane projections are also nonnegative on that sector. Kind 8 in the compact family gives the lower bound $|\widehat\nu(f)|\ge\Re(e^{-i\theta}\widehat\rho(f))$ at an even frequency and q = 1, with arbitrary θ. Full term conventions appear at the start of the manifest. [Wave I Jensen and two-coordinate proof](w1-q-quadratic-sol.md) · [Phase 52 power bounds](../phase52/w2-ex-q-sectors-degree-d-sol.md)

**Strictness.** The Abel measure of density $t^{1/h-1}/\Gamma(1/h)$ on (0,1] is feasible by the beta integral, so the infimum is finite. A minimizing sequence has bounded mass on a compact interval and a weakly convergent subsequence. Products converge weakly by uniform approximation with finite sums of products of continuous functions. Testing the pushforward by addition against nonnegative continuous functions preserves domination in the limit. Testing against 1 preserves mass. Consequently the infimum is attained, and excluding the closed hypothesis gives a strict inequality for each degree.

## 2. Quadratic search and controls

**Finite certificate.** In units of π/32 a prefix entry (c,h) denotes the closed arc with center c and half-width h at consecutive frequencies 2,4,6,… . Replaying Wave I at d = 163/1000 puts the three controlling rows at

- −151 millionths on ((16,4),(24,4),(32,4),(46,2)).
- −337 millionths on ((16,4),(24,4),(24,4),(32,4)).
- −563 millionths on ((16,4),(24,4),(32,4),(50,2)).

The initial 139 sectors comprise the 95 new Wave I rows and 44 disjoint legacy sectors. At d = 17/100 the in-memory HiGHS search reweighted each prefix before refining it. It halved individual arcs or appended a quadrant-split mode. Discovery on 96 intervals per unit used H = 16, quarter-frequency numerators through 64 and 2,073 LPs before exact repair. Five rows received a finer search on 256 intervals per unit with numerators through 80. Row 268 illustrates the distinction between discovery and certification. Its first exact upper ceiling was +11 millionths. Its replacement gives −1,348 millionths.

The final 406 rows cover all $64^7=4{,}398{,}046{,}511{,}104$ elementary product cells. At each coordinate the verifier checks all 64 one-dimensional cells, groups those with identical surviving rows, and counts every suffix with its multiplicity. It rejects any missing or multiply covered interior. Closed arcs include the adjacent boundary rays, and a zero Fourier coefficient satisfies any selected sector. A separate self-check verified pairwise disjoint interiors and summed rectangular volumes. The worst exact upper ceiling is −631 millionths at zero-based row 341. Its seven entries are ((14,2),(26,2),(34,2),(50,2),(0,8),(16,8),(16,8)).

With all row-341 coefficients fixed, replacing Jensen by the older quadratic tangent gives +19,440 millionths. On row 161 the three exact enclosures for H = 1, 8, 16 are +465, −1,356, −1,481 millionths. Across the full cover H = 1 leaves two rows with nonnegative enclosures. H = 8 also suffices with these new angular splits, giving a worst ceiling of −624 millionths. The extra eight shells provide additional margin. [Wave I controlling-sector diagnostics](w1-hail-engine-sol.md) · [Ranked sectors, search bounds and integer rows](manifests/q-jensen-shell-hail-spec.json)

**Open.** The manifest proposes d = 7/40 and 9/50, shell counts 16, 24 and 32, discovery meshes 192 and 384 and replay meshes 1536 and 3072. Each proposed stage has a 20,000-LP cap and an explicit resume key. Re-evaluate the complete cover at the new d, then prioritize its failing leaves. The handoff records the twelve worst exact leaves at the proved d. These higher targets have no certified cover here. The manifest is a portable mathematical search specification for W2-Hail. Launching it requires a worker implementing this dictionary.

## 3. Cubic, quartic and uniform bounds

**Finite certificate.** Direct k = 1, H = 16 certificates have the following row counts and worst ceilings in millionths.

- h = 3 at B = 231/200 uses 64 rows through depth four, with ceiling −2,883.
- h = 4 at B = 287/250 uses 15 rows through depth two, with ceiling −5,885.
- h = 5, 7, 11, 13 at B = 57/50 each uses eight depth-one rows. Their ceilings are −33,992, −50,346, −5,270 and −6,573, respectively.

**Paper proof.** If h = rℓ, let $\eta=\mu^{*r}|_{[0,1]}$. Discarding the mass above 1 preserves $\eta^{*\ell}$ on [0,1], because all summands are nonnegative. Thus $\eta^{*\ell}\ge\sigma$ and $\mu([0,1])^h\ge\eta([0,1])^\ell\ge\beta_\ell$. In particular β₄ ≥ β₂ > 117/100. This gives a stronger quartic conclusion than the direct power-one-half rows.

For h ≥ 16 take k = ⌊h/16⌋. Then $16k\le h\le16k+15\le32k$, so $1/16\le q\le1/8$. The five integer-frequency dictionaries cover all 512 exponent cells $[j/8192,(j+1)/8192]$, 512 ≤ j < 1024. For a cell $[l,u]$ use l in the caps at d < 1 and u in both chord endpoints, whose arguments are checked to lie in [0,1]. Bound λ in $[B^l/B,B^u/B]$ and select its endpoint according to the sign of each shell contribution. This proves (1) uniformly in the cell. At B = 5667/5000 the worst upper ceiling is −88 millionths, in the last cell. Among 5 ≤ h ≤ 15 the degrees outside the multiples of two and three are precisely 5, 7, 11 and 13. This yields the stated uniform bound, with the strict common comparison to 17/15 coming from the positive rational reserve $5667/5000-17/15=1/15000$.

## 4. Digits and unrestricted nonnegative bases

**Paper proof with Finite certificate and External input.** For x equal to √2 or φ and either binary digit e, let $C_e(N;x)$ count its occurrences among the first N fractional digits. The monic quadratic interval inequality for the support has coefficient 2. Scaling each occupied position i to i/N with atom weight $(2N)^{-1/2}$ on a finite-liminf subsequence gives a limit whose square dominates σ. Consequently

$$
\liminf_{N\to\infty}\frac{C_e(N;x)}{\sqrt N}
\ \ge\ \sqrt{2\beta_2}\ >\ \sqrt{\frac{117}{50}}.
$$

The external input inherited by the interval theorem is Ridout's finiteness for dyadic-denominator approximations at exponent $1+\varepsilon$. This excludes multiplicatively large support gaps. [Phase 51 interval transfer](../phase51/w2-exchange-quadratics-degree-d-astra.md) · [Ridout](https://doi.org/10.1112/S0025579300001182)

**Paper proof with Finite certificate.** Let $n_h(k)$ be the largest endpoint covered by h summands with repetition from k nonnegative integers, including zero. For $N=n+1$ retain the elements at most n and put atoms of weight $(h!N)^{-1/h}$ at $(a+1/(2h))/N$. Each represented column with distinct summands supplies all h! orderings at the target midpoint. At most $\binom h2 k^{h-1}$ columns need correction on the convolution side. On a subsequence with positive limiting $n/k^h$ (finiteness $\tau<\infty$ follows from the count of unordered $h$-sums as in `paper.tex`), the correcting mass tends to zero, midpoint measures converge to σ and a weak limit gives $\limsup n_h(k)/k^h\le 1/(h!\beta_h)$. The zero-limsup case is immediate. In particular the strict upper bounds are 50/117 for h = 2, 100/693 for h = 3 and 25/702 for h = 4. For every h ≥ 5 one obtains $5000/(5667\,h!)$, and in particular the simpler $15/(17\,h!)$. The even-degree and other divisor bounds above are also available individually. [Candidate Q conventions and transfer](../../papers/candidate-q-additive-bases-v1/paper.tex)

## 5. Compact certificates for the Lean port

**Finite certificate.** Run the verifier with `--lean` to emit both complete `QuadraticRow` functions, with the selecting quadrant prefix on every row. The seven-row output uses the existing `compactIndex` order. Both exports have exactly the existing cap/secant/lower field types, weight units 1/1000, π/8 phases and quarter-frequency numerators at most 48. Both use the 1/256 grid. The verifier reproduces the eight floored trigonometric doublings and the 1.415 secant in Lean, all L·256+2 samples including the extra endpoint, the 66/10⁶ per-unit trigonometric allowance, the interpolation allowance and the 2/10000 lower quadrature allowance. These checks include the negative residual envelope, the cap-total ceiling, the amplitude and Lipschitz bounds and the auxiliary error inequality for the finite transfer.

- **A7** proves the atomic implication at B = 1112129/1000000. It uses 125 terms on the original seven quadrant prefixes through two modes. After the carrier's 100-unit slack reserve, the minimum remaining scaled slack is 115271/100000.
- **A16** gives B = 1118609/1000000 in 16 prefixes through four modes, using 286 terms. The minimum remaining scaled slack after the same reserve is 109309/200000. Both families have at most 19 terms per row. Their three mesh checks take 1,286 mesh indices per row. Kernel timing awaits formalization.

For each row with difference envelope A, residual envelope U, cap total C and integral lower bound L (Lean's integer scale), the checker verifies $(1+d)A+d(C+U)+100<L$, $2C+U+1500000\le4(A+C+U)$, $U,C\le10^6$ and $\sup(-V)\le1500000$. The claimed thresholds are the largest on the millionth grid for these stored integer fields with the existing 100-unit reserve. The LP and integer searches have no global optimality guarantee.

**Conditional, paper proof for the atomic carrier.** For a finite atomic measure on [0,1] with nonnegative weights, assume every globally nonnegative continuous test with sup norm and Lipschitz constant ≤ 10⁹ satisfies $\int f\,d\sigma\le\int f\,d(\mu*\mu)+\epsilon$, where $\epsilon=10^{-6}$. The existing seven-row argument with the new checked fields excludes squared mass ≤ B in A7 or A16. For the separate 18-row certificate take $B=229/200$, $d'=B-1+\epsilon$, H = 1, and mesh 1/512. Exact domination gives ceiling −599 millionths. Approximate domination gives −596 millionths including all Jensen test errors.

Here ρ = μ*μ−σ can be signed. Write δ for its mass and suppose δ ≤ B−1; testing the constant function 1 gives $\delta\ge-\epsilon$, so $\delta\in[-\epsilon,B-1]$ and $\delta+\epsilon\in[0,d']$. The test $1-\Re(\bar v e^{i\pi ft})$ gives $|\widehat\rho(f)|\le\delta+\epsilon\le d'$ for a unit v chosen in the Fourier direction. To use a Jensen term, take a unit v supporting $z+\widehat\rho(f)$ and test the nonnegative function

$$
G(t)=\frac{|z+d'e^{i\pi ft}|-\Re\bigl(\bar v(z+d'e^{i\pi ft})\bigr)}{d'}.
$$

Its supremum is ≤ $2(s+d')/d'$ and its Lipschitz constant is ≤ $2\pi f$. The hypothesis gives $\int G\,d\rho\ge-\epsilon$. Rearranging and using $\delta/d'\le1$ and $s-\Re(\bar v z)\ge0$ gives $|z+\widehat\rho(f)|\le s+\int g_f\,d\rho+\epsilon$, with $g_f$ computed at d′. Thus each positive Jensen weight w costs wε. The secants, half-planes and lower projections use linear identities valid for signed ρ. With constant shell A and nonnegative $b\ge\sup(A+V)$, apply the approximate hypothesis once more to $b-A-V(\operatorname{clamp}_{[0,2]}t)$. This costs ε and gives $\int(A+V)\,d\rho\le b\delta+\epsilon\le b d'+\epsilon$. The verifier bounds the global amplitude and Lipschitz constant of both kinds of test and charges precisely $\epsilon(1+\sum w_{\rm Jensen})$. This argument uses the Lipschitz continuity of the complex norm even where its argument vanishes.

**Lean changes required by MJ-1.**

1. Preserve the atomic support, weight and test hypotheses above. Replace or parameterize the private `compactColumn_le_bound` threshold and row cardinality, and use the exported fields in the difference, residual, negative-residual, quadrature, positivity, regularity and slack checks. A7 reuses `compactQuadrant`, both selected modes, all six cap modes, `compactIndex` and the current mesh. Its theorem and any desired corollaries still need new declarations and proofs.
2. A16 additionally needs a selector for the listed depth-four prefixes at F = 8, 16, 24, 32 and a sector-membership proof for each selected secant. The four quadrant coordinates determine the selector, including ties via `compactQuadrant`. The cap-mode range, phase unit, mesh and analytic inequality kinds stay within the existing carrier. The finite-transfer proof can use its current error coefficient 4 in both A families.
3. For the 18-row family, use the manifest's 18 distinct boxes on three modes. Prove membership and exhaust the 64³ elementary cells, or implement an equivalent selector on the closed arcs. Allow wrapped boundaries, zero coefficients, and the actual non-quadrant centers and half-widths. Replace the fixed 1.415 by a certified secant for each width and prove both nonnegative half-plane projections. Extend cap coverage through the used even frequencies, lower projections to even modes and frequencies through F = 80, and the angle/rotation representation to π/32 units. The listed 501 terms include 134 Jensen terms and 25 even lower projections. Each row has at most 33 terms.
4. Extend the 18-row carrier with constants for the non-even σ modulus, the normalized Jensen shape, its signed-test lemma above, and its weight-dependent ε debit. Extend mesh tests to 1/512 and certified upper square roots or equivalent squared inequalities. Supply the rational trigonometric, phase and coefficient enclosures and the convex interpolation lemma in §6. The current `quadratureWaveApprox` allowance alone does not establish the reported new mesh bounds. Recheck the clamped residual tests at the chosen normalization, including any rescaling of ε if integer-valued polynomials are passed directly. This atomic implication has an explicit ε budget. A quantitative finite-transfer theorem with additional exceptional mass e needs its own e-dependent bound for these extended tests.
5. Verify the port with Lean and standalone kernel checking before attaching the **Kernel-verified** label. The emitted literals and certificates are Python replays. [Existing Lean carrier](../../NormalityChecker/ClassicalDigitObstructions.lean) · [R1-Q, MJ-1 and §4](r1-q-review-opus.md)

## 6. Exact replay and provenance

**Finite certificate.** The angular and spatial grids represent whole cells. Machin's identity and alternating arctangent sums bracket π. The folded cosine uses a degree-22 Taylor recurrence at scale 10¹². The argument error is below two units at that scale. From the second recurrence multiplication onward the factor is at most $(8/5)^2/12<1/4$, so the accumulated effect of the eleven floored recurrence steps in the sum is below 16 units. The first omitted term is below one unit. The verifier allows 100 units. A cosine wave of numerator F on the 1/G grid has interpolation error at most $10F^2/(128G^2)$. For a Jensen term interpolate the complex exponential first. The norm of its deviation from the chord is bounded by the same second-derivative interpolation estimate, and convexity bounds the norm on the chord by its endpoint values. This avoids differentiating the square root. The verifier uses an upper cosine and integer square root at each endpoint, accounts for the σ-modulus interval by the triangle inequality, and encloses signed coefficient errors bilaterally. Rational powers use integer powering and bisection, or directed repeated square roots and rounded integer multiplication for dyadic exponents.

Base revision `7e0812e972c416fdc47b9e98d7b6292c8d66d113`, with Wave I inputs in the shared working tree. Discovery used NumPy 2.4.6 and SciPy 1.18.0 on Windows. The verifier uses only the Python standard library. Self-checks included all certificate covers by a second pairwise-intersection and volume algorithm, eight folded cosine values using separate exact alternating rational polynomials, and ten source mutations covering inexact literals, constructors, division, assertions and negative or unguarded powers.

The two commands below ran from the repository root on Windows 11 AMD64 under Anaconda CPython 3.13.13. Timings are concurrent wall times. No Hail or Lean build was part of this replay.

```text
python -I -B scripts/phase54_w2_ex_q_astra.py      exit 0, 31.99 s
python -I -B -O scripts/phase54_w2_ex_q_astra.py   exit 0, 32.11 s
```

Both runs emitted 1,305 identical stdout bytes, 14 LF and zero CR, with empty stderr. The verifier and manifest hashes agreed before and after both executions.

- Verifier SHA-256 `d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35`.
- Manifest SHA-256 `4d2321d8225e9caa1de2f16379d9c0dd1365c557328c522a3d174e737ae90ff6`.
- Stdout SHA-256 `a90243cc119769752fe704a0f29427fa2e333307bdc45e1a57b39b010660a3ea`.
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Optional `--lean` stdout SHA-256 `c4d8ecfa8aba797c4feb75eed5b113cee54b338ad161dfe8ed88589be601fa0d`, 6,585 UTF-8 bytes, two declarations and 23 rows.
- Wave I and Phase 52 input script SHA-256 values for the discovery comparison are `8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c` and `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`. The final replay reads the Wave II manifest only.
