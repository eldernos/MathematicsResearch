# Phase 55 Wave II · Quadratic digits, convolution powers and compact certificates

1. **Desired theorem.** Raise the lower bounds for the mass of a convolution power dominating the unit interval. On the digits of √2 and φ, locate missing reflected pairs and constrain successive balanced-ternary signs.
2. **Previous best result.** Wave I certified β₂ > 23413/20000 on 410 angular boxes. Phase 54 proved β₃ > 231/200 and a uniform lower bound of 5667/5000 for h ≥ 5. Its Lean A16 theorem excludes squared atomic mass at most 1118609/1000000 under approximate domination.
3. **First missing implication.** At excess 171/1000 one angular sector survives. For higher powers the quadratic sector estimates need either a divisor reduction or a new exponent interval. For digits the macroscopic Abel profile does not retain the sign of a dyadic fiber discrepancy.
4. **New arithmetic input.** Bisect the first angular coordinate of the surviving sector. Use a block of ⌊h/30⌋ coordinates for large convolution powers. At a quadratic zero-gap cut compare the deficit of mixed fibers to the first nonzero binary tails.
5. **Strongest controls.** The 7/40 trial leaves many positive row bounds. The Abel measure gives β₂ ≤ 4/π. The split-bit and synthetic-carry examples fail Wave I's genuine two-cut constraint. An indefinitely alternating balanced tail satisfies the digit-prefix norm congruences.
6. **Smallest useful success.** A complete strict 411-leaf bound, a uniform all-degree proof, an exact compact atomic target, and a density-one conclusion about the actual mixed fibers under saturation.

All row numbers and mesh indices below start at zero. Self-review and cross-model review are not independent human peer review. The source branch is `research/phase-55-classical-recurrence-and-discrepancy`, with base receipt `9407400e45ae9e3b33778b608d69cd4a0f5775ef` and the Wave I packets identified by digest in the verifier.

## 1. The quadratic sector that survived

**Paper proof with Finite certificate.** Let σ be Lebesgue measure on [0,1]. For an integer h ≥ 2 let βₕ be the infimum of the h-th power of the mass of a finite positive measure μ on [0,1] such that μ to convolution power h dominates σ. Then

$$
\beta_2>\frac{117107}{100000},\qquad \beta_3>\frac{289}{250},\qquad
\beta_4>\frac{117107}{100000},\qquad
\inf_{h\ge5}\beta_h\ge\frac{227}{200}.
$$

Write B for the squared mass being excluded and d = B − 1. For each row let Aⱼ bound its negative difference polynomial on the nested interval [0,(j+1)/H]. Let V be the residual Fourier test. Phase 54 excludes the entire angular box when \(J+\bar A+d\max(0,b)<0\), where \(\bar A\) averages the H shell bounds and b bounds A+V on [0,2], pairing shell j with its reflection on [1,2]. All displayed sample locations below are indices on the 1/3072 mesh. The upper bounds include the continuous interpolation allowance. A maximizing sampled point identifies the constraint responsible for this enclosure. It need not be the location of an extremizing measure. [Pointwise inequality, interpolation and attainment](../phase54/w2-ex-q-conv-astra.md)

**Finite certificate.** At d = 171/1000 row 346 in the first run and row 345 in the repair run have identical weights and prefix \(((14,2),(26,2),(34,2),(50,2),(0,8),(16,8),(16,8))\). Angles are in units π/32, at successive frequencies 2,4,…,14. The first run reports +608 millionths at its own mesh 1536 and H = 24. On mesh 3072 the fixed row gives +487 at H = 24, +493 at H = 32, and +481 at H = 3072. At H = 32 the residual peaks in shell 6 at t = 624/3072. Its difference envelope reaches its maximum at u = 672/3072. The ceilings of \(10^6(J,\bar A,db)\) are (−558452,320750,238195). The dominant Jensen contribution by absolute size at this t comes from frequency 6/4. Its contribution to V rounds up to 98455 millionths. Replacing every Jensen term by the quadratic tangent raises the bound to +20778. The H = 24 and 32 partitions are not nested. [Original packet](manifests/q-jensen-shell-final.json) · [410-row packet](manifests/q-near-frontier.json)

At d = 7/40 the three highest rows of the original 414-row cover give the following diagnostics. Each line lists H = 24 and H = 32 ceilings, the binding shell and (t,u) mesh indices, the three ceilings for \(10^6(J,\bar A,db)\), then the tangent-only ceiling.

- Row 305 gives +9164 and +9162, shell 5 at (520,268), components (−1905587,1536719,378031), and +35263.
- Row 298 gives +8611 and +8618, shell 5 at (498,0), components (−830800,461824,377595), and +34239.
- Row 105 gives +7761 and +7759, shell 7 at (680,768), components (−1580096,1286647,301209), and +64662.

The controlling Jensen frequency in each of these three residual samples is again 6/4, contributing respectively +129103, +52843 and +479417 millionths to V. The difference maximum can occur at zero, in the interior, or at the right shell endpoint. Refining the same rows all the way to H = 3072 gives +9157, +8609 and +7751. The expensive term here is the joint residual budget inside an already narrow shell.

Reweighting these same three boxes with quarter-frequency numerators through 104 and all integer lower rotations from −12 to 12 gives exact upper ceilings of +108, +482 and +413 at H = 32. These alternative rows have their own normalization; the positive signs are the relevant comparison. Neither dictionary closes those boxes at 7/40. The input's 168 nonnegative enclosures at 7/40 and 253 at 9/50 are finite failed tests, with no upper bound on β₂ implied.

For the single survivor at 171/1000 we cut the first angular interval [12,16] into [12,14] and [14,16]. Reweighting the dual on the two children permits odd π/32 lower rotations. The unchanged 409 rows plus both children cover all \(64^7\) elementary angular cells exactly once in their interiors. The usual closed arcs handle boundaries and the zero Fourier coefficient. At the **higher** excess 17107/100000 the children give −4579 and −497 millionths, and the 411-row maximum rounds up to **−12** at row 43. Infimum attainment gives the strict bound for β₂. [Wave I search](w1-hail-engine-sol.md) · [Phase 55 checker](../../scripts/phase55_w2_ex_q_astra.py)

## 2. Higher-order bases and the uniform exponent interval

**Paper proof with Finite certificate.** For fixed h take two disjoint blocks of k coordinates, with \(q=2k/h\) and multiplier \((1+d)^{q-1}\) in the Phase 54 positive-product inequality. For h = 3 take k = 1. All 64 cubic rows pass at d = 39/250, mesh 1024, H = 32. Row 38 gives the worst ceiling, −5 millionths. For \(h=r\ell\), restricting \(\mu^{*r}\) to [0,1] preserves its ℓ-fold convolution on [0,1] because all summands are nonnegative. Hence \(\beta_h\ge\beta_\ell\), giving the claimed quartic bound and the same improvement for every even degree. [Fixed-degree rows and divisor proof](../phase54/w2-ex-q-conv-astra.md)

For large h one may select the block length to avoid the troublesome upper end of Phase 54's exponent range. At h = 29 take k = 1. For h ≥ 30 let k = ⌊h/30⌋. Then \(30k\le h\le30k+29\le60k\), and

$$
  1/30\ \le\ 2k/h\ \le\ 2/29.
$$

A **single six-term integer-frequency row** (the first Phase 54 uniform anchor) works at d = 27/200 over that whole interval. The 292 closed cells with left endpoints j/8192, 273 ≤ j < 565, cover both endpoints. For each cell the cap uses its lower exponent; both ends of the chord for a modulus ≤ 1 use its upper exponent. The shell average uses a sign-aware enclosure of \((1+d)^{q-1}\). The global residual bound uses periodicity in the difference variable; this is essential when k > 1. At mesh 1024 and H = 32 the worst ceiling is −11 millionths at j = 564.

Even degrees and multiples of three below 29 inherit their bounds. Of the remaining degrees, h = 25 inherits h = 5. On h = 5,7,11,13,17,19,23 the fixed H = 16, mesh 512 rows at d = 27/200 have worst ceilings −59429, −69307, −21572, −21991, −10550, −6519 and −467. The last three use the degree-13 angular weights with exponents and full residual intervals recomputed at their actual degrees. Attainment gives a strict bound at each individual h. Taking the infimum gives the non-strict uniform conclusion.

For an unrestricted additive h-basis of k nonnegative integers including zero, with nₕ(k) the largest initial interval endpoint, the midpoint transfer gives \(\limsup n_h(k)/k^h\le1/(h!\beta_h)\). Hence the strict upper bounds for h = 2,3,4 are \(50000/117107,\ 125/867,\ 12500/351321\), respectively. For every h ≥ 5 the common multiplier is \(200/227\) in front of \(1/h!\). For either binary digit of √2 or φ the quadratic interval transfer gives \(\liminf C_e(N;x)/\sqrt N>\sqrt{117107/50000}\). **External input** for this last application is the Ridout step in the existing interval theorem. [Phase 54 application and hypotheses](../phase54/w2-ex-q-conv-astra.md)

## 3. A missing reflected fiber at almost every saturated positive-orientation cut

**Conditional · Paper proof.** Use the W1-QAll notation for the ordinary binary digits of \(y=\{\sqrt2\},\{\varphi\}\) or their complements. Write \(y^2+By+C=0\), \(S(n)=\sum_{i\le n}a_i\), \(r_j=\sum_{i+k=j}a_i a_k\), \(z_n=\{2^ny\}\), and \(g_n=\min\{h\ge1:a_{n+h}=1\}\). Define \(F_h\) to be the old endpoints \(i\le m\) paired with \(m<k\le2m\) at \(i+k=2m+h\). Put \(W_m=\sum_{h=1}^m2^{-h}|F_h|\). At a cut with integer carry \(T_{2m}=2\), Wave I's signed identity gives

$$
2(1-W_m)=z_m^2+D_m z_{2m},\qquad D_m=B+2\lfloor2^my\rfloor/2^m.
$$

In the two original orientations \(D_m\ge1\). **One of the first \(L=\min(2g_m+2,g_{2m}+2)\) mixed fibers is empty whenever \(L\le m\).** Indeed the right side is at least \(\max(2^{-2g_m},2^{-g_{2m}})\). If every fiber through L were occupied, then \(W_m\ge1-2^{-L}\), contradicting this lower bound. In particular the shortfall has a prescribed sign and forces a missing center within a window determined by two observable gaps. [Signed identity and fiber definition](w1-q-allbase-priority-astra.md)

In the complementary orientations \(D_m<-1\). If \(g_{2m}\le2g_m-3\), then \(z_m^2<2^{2-2g_m}\le 2^{-g_{2m}-1}\), and \(W_m-1>2^{-g_{2m}-2}\). At least one fiber through
\(\min(m,g_{2m}+2+\lceil\log_2\max(1,S(m))\rceil)\) has two or more old endpoints. If the truncation reaches m, one endpoint per fiber gives \(W_m<1\). Otherwise the possible surplus after that truncation is at most \(S(m)2^{-L}\). This implication requires the stated relative gap condition.

To count the cuts assume \(\Lambda(N)=\sum_{j\le N}|r_j-2|=o(N)\). The root equation gives \(T_{2m}=\sum_{h\ge1}2^{-h}(r_{2m+h}+Ba_{2m+h})\). In summing \(|T_{2m}-2|\) for \(m\le N\), a fixed \(j\le2N\) gets weight at most \(2/3\) (sum a geometric series in steps of two). For \(j=2N+s\) with \(s\ge1\) its weight is at most \(4\cdot2^{-s}/3\), and \(r_j\le S(2N)+s\). Consequently

$$
\#\{m\le N:T_{2m}\ne2\}\le\sum_{m\le N}|T_{2m}-2|
\le \tfrac23\Lambda(2N)+O_B(S(2N)+1).
$$

Under saturation the Abel profile \(S(N)\sim\sqrt{8N/\pi}\) implies \(g_n=o(n)\) by comparison of \(S(n)\) and \(S(\lfloor(1+\eta)n\rfloor)\) for each fixed η > 0. The positive-orientation hole conclusion therefore holds at density one. Also \(\sum_{m\le N}|W_m-1|=O_B(\Lambda(2N)+S(2N)+1)\) follows by summing the signed identity and using Wave I's bounds for the positive tails. In particular, at all but \(o(N)\) cuts the specific half-integer selected under saturation is 1. In the positive orientations the mass approaches 1 from below on the clean cuts with both next digits sufficiently distant. [Abel profile and endpoint exponent](../phase54/w1-q-quadratic-sol.md)

**Open.** A hole in the mixed fiber can be filled in the full column by a pair with an endpoint above 2m or by two endpoints above m. The counting inequality charges cuts with atypical carries to the defect in the upper direction. A lower bound on the number of unfilled columns strong enough to improve the \(3/5\) exponent remains missing. The Abel density \(dt/\sqrt{\pi t}\) on (0,1] still gives \(\beta_2\le4/\pi\). The signed restrictions above apply to the actual quadratic roots. They give no strict increase in the saturated macroscopic digit-mass constant.

## 4. A balanced-ternary norm band that charges actual ordinary ones

**Paper proof.** Put \(A_i=\lfloor 3^i x+1/2\rfloor\), \(\tau_i=3^i x-A_i\), \(t_i=A_i-3A_{i-1}\), and \(Q_i=A_i^2+B3^iA_i+C3^{2i}\) for \(x=\sqrt2,\varphi\) and its monic minimal polynomial \(X^2+BX+C\). Write \(\Delta=B^2-4C\). For four successive nonzero fractional positions \(i<j<k<l\), set

$$
 R_i=\frac{3^{j-i}|Q_i|}{3^i\sqrt\Delta},\qquad e_i=\frac1{2\cdot3^i}.
$$

If \(R_i\ge1+e_i\), then \(t_j=t_k\) and the ordinary ternary digit at j equals 1. If \(R_i\le2/3-e_i\), then \(k=j+1,\ t_j=-t_k,\ t_k=t_l\), and the ordinary digit at k equals 1. Thus a collection of flagged four-position windows witnesses at least half as many distinct ordinary ones in those windows.

Indeed \(Q_i=-\tau_i(3^i\sqrt\Delta-\tau_i)\). The sign of each tail is the sign of its next nonzero digit, so \(U=3^{j-i}|\tau_i|=1+t_j\tau_j\in(1/2,3/2)\). Hence \(|R_i-U|=U|\tau_i|/(3^i\sqrt\Delta)<e_i\). If \(U>1\), then \(t_j=t_k\). If \(U<2/3\), then \(t_j=-t_k\) and \(|\tau_j|>1/3\); since \(\tau_j=3^{j-k}(t_k+\tau_k)\), this forces \(k=j+1\) and \(t_k\tau_k>0\). The latter gives \(t_k=t_l\). The Wave I balanced-to-ordinary identity gives the digit at the first equal-sign endpoint. Each charged endpoint has at most two possible initiating nonzero positions, its predecessor and its second predecessor. [Balanced-to-ordinary identity](w1-q-allbase-priority-astra.md)

**Finite certificate.** Using the first 512 fractional positions, the verifier tests the norm bands by integer squaring and obtains the ordinary digits independently by quadratic floors. For √2 there are 160 high and 61 low flags among 338 completed windows, charging 160 distinct ordinary ones. For φ there are 189 high and 55 low flags among 353 windows, charging 189 distinct ones. The binary examples through \(m=90\) exercise two positive-orientation holes for √2 and four complementary repeated fibers for φ. These finite counts carry no asymptotic frequency implication.

**Open.** An eventually alternating sign sequence stays within the broad band after the last equal pair. Wave I's aperiodic alternating control passes the prefix congruences. For either quadratic, proving that the normalized norms leave the band infinitely often would force infinitely many ordinary ternary ones. That assertion about the actual orbit remains unproved.

## 5. Compact atomic targets for Lean

**Finite certificate.** The checker first reproduces both original 18-row values at mesh 1/512 and B = 229/200. The worst upper ceiling is −599 millionths under exact domination and −596 millionths under approximate domination. The export contains two newly optimized tables. At B = 229/200, 18 boxes use 281 terms, at most 23 per row, with maximum weight 8191. At **B = 23/20**, 24 boxes use 428 terms, at most 26 per row, with maximum weight 65535. Every table weight is a positive integer with denominator one. Both tables use only cosines in the spatial checks, including those rows estimating a non-even Fourier modulus. [Exact Lean-ready tables](manifests/w2-q-lean-target.json) · [Existing A16 atomic theorem](../../NormalityChecker/Phase54ArithmeticCertificates.lean)

**Conditional · Paper proof.** Assume exactly the A16 atomic hypothesis: finite nonnegative weights on [0,1], with domination error \(\epsilon=10^{-6}\) for every globally nonnegative continuous test bounded by \(10^9\) with Lipschitz constant at most \(10^9\). Write \(\nu=\mu*\mu,\ \rho=\nu-\sigma,\ \delta=\rho(\mathbb R)\), assume its squared mass is at most B, and set \(d'=B-1+\epsilon\). The test \(1-\Re(\bar ve^{i\omega t})\), with v chosen in the direction of \(\widehat\rho\), gives \(|\widehat\rho|\le\delta+\epsilon\le d'\); the constant test handles a zero Fourier coefficient. Here \(\omega=\pi F/16\). Each frequency used has \(F\le272\).

At a non-even frequency let \(z=\widehat\sigma=s e^{i\theta}\), \(r=\widehat\rho\). The new upper term uses one positive rational \(u=a/64\), selectable separately in each term. From \((|z+r|-u)^2\ge0\) we obtain

$$
 |z+r|\le\frac{s^2+(d')^2+u^2}{2u}
              +\frac{s}{u}\Re(e^{-i\theta}r).
$$

This gives an affine cosine test with an exact bounded coefficient. A lower projection at any angle uses \(|z+r|\ge\Re(e^{-i(\theta-a\pi/64)}(z+r))\), using the correct endpoint of the interval for s even when the cosine is negative. At even frequencies \(z=0\); the table uses caps, sector secants, nonnegative boundary projections, and lower projections. All constant and coefficient intervals are computed outwards. For a secant, rounding its positive multiplier upward is valid because its integrated projection is nonnegative in the selected sector.

For each frequency, \(\iint\cos(\omega(x-y))\,d\mu(x)d\mu(y)=|\widehat\nu|.\) Thus the row gives \(\int w(x-y)\,d\mu^2\le J+\int V\,d\rho\). Choose \(A\ge\sup_{[0,1]}(-w)\), \(U\ge\sup_{[0,2]}V\) and \(b=\max(0,A+U)\). Integrating \(w+A\ge0\) and applying the domination hypothesis to \(b-A-V(\mathrm{clamp}_{[0,2]}t)\) gives the contradiction

$$
 0\le J+A+d'b+\epsilon<0.
$$

Indeed \(\int(A+V)\,d\rho\le b\delta+\epsilon\); all rows pass the amplitude and Lipschitz checks at their actual integer normalization. This test pays ε once. The norm cap was already enlarged by ε. The argument applies to the signed \(\rho\) allowed by the A16 hypothesis.

**Finite certificate.** The smaller table partitions \(64^3\) cells. The 24-row selector covers \(64^4=16777216\) cells with multiplicity between one and four. Any row whose closed arcs contain the Fourier phases suffices. The selector can choose the first such row; phases at a zero coefficient can be assigned arbitrarily. A mask calculation groups cells by precisely the set of rows available at each coordinate, rejects an empty final mask, and counts every coordinate with multiplicity.

With \(L=32768\), the first-quadrant cosine table uses nonnegative 16-bit entries. Phase 54's Taylor enclosure and rounding give error \(<1/L\) at each sample. A term of frequency F/16 has linear interpolation error at most \(10F^2/(2048G^2)\) on a mesh of step \(1/G\). The residual coefficients are rounded on the same dyadic scale with their full interval error charged to U. The manifest includes the rounded J, A and U, the signed raw sample maxima, and the interpolation and coefficient error budgets. No square root or rational power is evaluated in the compact mesh loops.

The 18-row table uses G = 32,64,128,256,512 on 2,6,5,2,3 rows respectively, for 9444 evaluations of the two wave sums. The 24-row counts are 1,1,3,6,13 and total 26064 evaluations. The largest absolute raw field needs 43 and 44 bits respectively; the three rounded scalar bounds use at most 28 and 29 bits. Weight rescaling tested rounded candidates, dropped zero terms, and preferred coarser certified meshes followed by fewer terms and shorter weights. The search provides no global minimality result. HiGHS supplied exploratory weights only. Every exported row, field, sector count and strict inequality is checked with integers and fractions.

The worst raw upper bounds for the actual exported weights, including the signed-test allowance, are −373416447/16384000000 and −198276553/3276800000. Rows have different integer normalizations, so these margins should only be used for their sign. The checker exports Lean declarations for all folded-table spatial checks, the integer ceilings with their interpolation and coefficient allowances, and the final rational row slacks. The folded cosine lookup uses a single packed natural number; kernel reduction extracts its 16-bit entries by shifting. Four optional disjoint modules assign row i to module i modulo four. All declarations use ordinary kernel reduction.

**Kernel-verified** applies to the generated finite integer declarations and to the existing A16 theorem. The real-valued cosine-table enclosure, the new Fourier carrier, the angular selection proof, and the assembled stronger atomic theorem still require a Lean port. The \(23/20\) implication above has a **Paper proof** under the stated atomic hypothesis with a **Finite certificate**. Standalone timings below cover the generated declarations. The quadratic interval transfer with an additional free exceptional mass requires a separate estimate for that mass.

## 6. Replay and kernel receipts

From the repository root on Hail, run the following commands. The second run also checks that disabling Python assertions has no effect.

```bash
python3 -I -B scripts/phase55_w2_ex_q_astra.py
python3 -I -B -O scripts/phase55_w2_ex_q_astra.py
```

The AST guard runs in both modes and exercises nine rejected source mutations, including negative powers, a float, a complex literal, true division and an assertion. The verifier authenticates the inherited Python arithmetic and subjects it to its own AST guard. The two Phase 55 source packets and Phase 54 manifest are checked by digest. The final Windows and Hail copies of the new verifier and JSON table agree byte for byte.

On Hail x86-64 with CPython 3.14.4 the ordinary and optimized processes exited 0 in 57.443 and 57.216 seconds respectively. Each wrote the same 1386 stdout bytes, including 27 LF and zero CR, and empty stderr. The six input and verifier digests were stable across the two concurrent runs.

- Verifier SHA-256 `004c624b85cd8cdcea3537c02fd8a24bca6a987a93ae1c1af7b9c828589ecb7f`.
- Lean-ready manifest SHA-256 `122f14195233ceb9ce214cdea1ab109592274dc0be8066b9b8703af07d219b71`.
- Stdout SHA-256 `c0d188166f3670778ab7404874fe8a0999c292b01d8024853bb359c6c3740fe4`.
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

To reproduce the standalone kernel checks, use a scratch directory with the repository's Lean 4.36.0 toolchain and set `script` to the absolute path of the Phase 55 Python checker. The module names in the commands match the observed Hail run.

```bash
python3 -I -B "$script" --lean-baseline > Mesh18.lean
lean -o Mesh18.olean Mesh18.lean
LEAN_PATH=. leanchecker Mesh18
for part in 0 1 2 3; do
  python3 -I -B "$script" --lean-compact "$part" > "Mesh24Part$part.lean"
  lean -o "Mesh24Part$part.olean" "Mesh24Part$part.lean"
done
LEAN_PATH=. leanchecker Mesh24Part0 Mesh24Part1 Mesh24Part2 Mesh24Part3
```

On Hail, Lean 4.36.0 compiled the smaller module in 53.192 seconds. The four larger modules compiled concurrently in 58.503, 49.250, 34.338 and 27.046 seconds respectively. Standalone `leanchecker` replay took **40.746 seconds** for the 18 rows and **45.749 seconds** for the 24 rows in one four-module invocation. Compilation and kernel replay had exit code 0 and empty stdout and stderr for every module. The timings are wall times for the finite declarations, with Lean's usual imported `Init` environment. The analytic atomic theorem remains a Wave III target.

The generated Lean source SHA-256 values, in order `Mesh18` then `Mesh24Part0` through `Mesh24Part3`, are

```text
7be77ef97571ce0a7db97059303ade7cc323df0e81aa0f7323aa056ee495bd3c
fd3d6320c08e728b693426bbf4a6c222ffc431c1f671aa03cbe5923860fc6d6e
fce7f1bce5205a75d44353510411dc2fff187eeda1ce0ff065c9b7e1f6858250
2a5cd34dfadb8de58103b5e3ea0f737435203da2e392d0560214541871d57087
c983300260101afd4142e4878f2fc8a0bd1b3a4a3de04e69a4ee2afe6c1c69e4
```
