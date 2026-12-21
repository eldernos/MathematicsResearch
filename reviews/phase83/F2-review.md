# Phase 83 · Wave 2 · Independent review of F2

**REVISE.** The binary half-prefix model admits simultaneous terminal-slot alignment, full-period rarity, coupled correlation factorization and a uniform doubling escape estimate. The paper overstates the slot range and the separation of hypotheses. The conditional dimension argument needs the class weights retained through the mode average. No unconditional strict dimension improvement or normality result follows.

Reviewed commit `719b9baec60eb0247cc40b797f98a67bfe85fb38`, tree `96386c68aad9c6f1fa9d7fb5466b0597abd249f8`. Both matched before editing, with clean status. Independent agent review under the [dispatch](../../docs/phase83-dispatch.md#independent-review-and-formalization). Cross-model review is not independent human peer review.

Line references below use the [F2 note](../../notes/phase83/Primes/README.md) and [checker](../../notes/phase83/Primes/check_prime_crt_dyadic_progression.py) at that commit.

| Claim | Verdict | Admission decision |
| --- | --- | --- |
| F2-83-1 | REVISE | Keep (1.3)–(1.6). Narrow L36–38, 57 and 140 to the proved terminal-slot range. |
| F2-83-2 | ACCEPT WITH MINOR REVISIONS | Keep (1.7)–(1.9). Clarify the group action and simultaneous swaps at L151, 174. |
| F2-83-3 | ACCEPT WITH MINOR REVISIONS | Keep (2.3)–(2.5) and the contraction. Change (2.6) to a congruence and make the draw restriction explicit. |
| F2-83-4 | ACCEPT WITH MINOR REVISIONS | Keep (2.10)–(2.13) with neutral factors and the endpoint correction at L298. |
| F2-83-5 | REVISE | Repair L374, 393–400 and 442. Withdraw strict ordering and the claimed process-level separations. |
| F2-83-6 | REVISE | Keep the three objects separate. Correct L458–459 and narrow the finite certificate at L8, 475–479. |

## F2-83-1 · Limits of the CRT obstruction

The first mathematical overreach is “every” at L36, repeated after the cutoff at L38. The proof at L134 establishes a particular constant depending on the proposed exponent. [GF-607 L375](../../notes/phase82/Primes/README.md#L375) quantifies over **eventually large pools only**.

For each $k\ge3$, every class prime is odd and strictly above $2^{k-1}$. A divisor there of $2^k-1$ equals that number. Assign residue 1 there and modulo 2, and $N_k^{-1}$ elsewhere. All residues are units, giving the unique representative in $[1,2D_k)$ coprime to $2D_k$. Phases are 0 or $1/p$. Projection about $2^{-k}$ for the mean and absolute cosine of each pair difference give the same lower bound $\cos(\pi 2^{1-k})\ge1-(\pi^2/2)4^{1-k}$. Away from the exceptional prime the diameter is below $y_k2^{2-2k}$. At $k=3$ the representative is 29 modulo 70, with phases $1/5,0$ and both moduli $\cos(\pi/5)$. At $k=4$ both singleton pools qualify as large. Restrict “including every large pool” to nonsingletons or eventual $k$.

For $2\le r\le k$, take $Q_p=\lfloor(p-1)^{1/(r-1)}\rfloor$. The $Q_p^{r-1}+1\le p$ points in L116 force a positive difference below $p$ with every signed error strictly below $1/Q_p$ in modulus. This includes $r=2$ with $Q_p=p-1$, and $r=k$ with $Q_p\ge2$. CRT after removing the invertible $2^{2k-1}$ gives one odd unit for the class. On every remaining set $S$ of size $2\le s\le r$, subtracting $\sum_{p\in S}r_p/p$ leaves at most $s-1$ errors. Rotation and $\cos(2\pi x)\ge1-2\pi^2x^2$ give defect strictly below
$2\pi^2(s-1)^2/\lfloor2^{(k-1)/(r-1)}\rfloor^2$. This applies to the full kernel when $s=m$, and to the conditional last slots otherwise. At two slots the **average** over sets gives the pair bound. The minimum in (1.2) is a different statistic.

At $r_A=1+\lfloor(k-1)/((A/2+2)\log_2 k)\rfloor$ the denominator before squaring is at least $k^{A/2+2}-1$, so the defect is $O_A(k^{-A-2}/\log^2 k)$. This defeats a uniform $c_*/k^A$ gap obtained solely by averaging conditional moduli through this cutoff, including every $o(k/\log k)$ terminal width. For $r-1\sim Ck/\log_2 k$ the displayed estimate scales as $k^{2-2/C+o(1)}$. At $C=2$ it is vacuous. It says nothing general about arbitrary slot patterns, combining different marginals, or cancellation between conditioned phases. Small-pool failure is conditional on such pools occurring at the tested size. Large pools eventually exceed the cutoff. At L102 count $O(p)$ vectors, with $O(rp)$ coordinate operations in the direct implementation, or specify fixed $r$.

## F2-83-2 · Cosets and full-period rarity

The right action on slots has free orbits $\sigma G_s$ (left cosets in standard terminology after identifying orderings with permutations). The independent flips in an orbit give the product of half-sums with exponents $(2\ell-1)k,(2\ell-2)k$ after extracting $2^{2k-1}$. Taking absolute values then averaging proves (1.7), including an unpaired first slot.

At L174 other pairs may also move. Pick any moved pair and a non-Mersenne member $p$. Modulo $p$ all other denominators disappear after clearing $D$, leaving $\pm(D/p)2^{2\ell k-1}(2^k-1)\ne0$. Thus each orbit contributes at most one ordering to an atom of **undilated** $Z$. The maximal mass is at most $2^{-s}$. Orthogonality identifies the period mean with collision probability for independent copies, between $1/m!$ by the diagonal and $2^{-s}$ by maximal mass. Both endpoints agree for $m=0,1,2$. Avoid claiming optimality in general.

Distinct pools have coprime odd denominators, including harmless modulus 1. Every dyadic multiplier permutes its residues. CRT therefore gives the product of means in (1.9). The fraction with product modulus at least $a>0$ is at most $a^{-2}2^{-\sum s_v}$. Even after discarding small pools at most $Q_ky_k/(6k)=2^k/(12k)$ primes are lost. GF-607 (1.5) and rounding down each half leave at least $2^k/(24k)-Q_k/2$ pairs. This establishes full-period rarity only. L183 describes a possible route, without proving a necessary barrier.

## F2-83-3 · Coupling and the active swap

For a cut after slot $j_0$, the incoming multiplier at $t$ is $2^{r(t)+S_{j(t)-1}-S_{j_0}}=2^{t-T_{\rm end}}$. The multiplier at $t+d$ is $2^d$ times this. The remainder involves only subsequent slots through $j(t+d)$, including the two partial observations of a common permutation when applicable. Each completed pool contributes its own $Z$ with coefficient $h(2^d-1)2^{t-T_{\rm end}}$. Independence of distinct pool permutations now factors the expectation. Empty pools act identically, and the first pool starts at zero. Class changes use the lengths of completed slots. For the preceding class the exponent is $A_t+E_v$. This retains the outgoing offset as the next input, unlike [Control A2](../../notes/phase82/Primes/README.md#L302).

**L227 fails as a real equality.** At $(5,2)$ take $(17,19,23)$, $q_1=q_2=3$, $r_1=0$, $h=d=1$. The left side is the difference of two incoming fractional offsets, of modulus below one. The right side is $512\cdot31\cdot2/323>1$. Write $\equiv\pmod1$, or use the unreduced remainder at L250–253. Its two moving exponents are $3k-1+r_1,2k-1+r_1$, giving exactly the signed difference printed. A deeper valid disjoint pair adds $2(\ell-1)k$.

Require both observations in the same $(k,u)$ and $q_1\ge3$ throughout L229. At the first draw with $h=d=1,r_1=0$ the active phases $2^{k-1}/p$ span less than $2^{1-\lfloor k/2\rfloor}$, incompatible with a polynomial gap for large $k$. Under the stated draw restriction the involution gives the uniform distinct-pair mean. [GF-607 L169–202, 234–241](../../notes/phase82/Primes/README.md#L169) bounds that intermediate mean via $3/4+|\zeta|^2/4$ in the required band. For $k\ge1024$, $m/y_k\ge1/(6k)$ gives $1/(484\cdot36)=1/17424$. The sieve input concerns abundance, not this numerical substitution.

## F2-83-4 · Escape and persistence

At L298 use $4\le2^{\kappa-1}<p$. A non-Mersenne member survives in the reduced odd denominator $D\le pp'<2^{2\kappa}$ even after the initial shift, so the distance exceeds $2^{-2\kappa}$. It doubles exactly until reaching $1/4$, within $2\kappa-2$ steps. At $\kappa=3$ the pair $5,7$ has denominator 5. Each pair has its own hit, enough after summing defects. The cost $c_0=1-1/\sqrt2>29/100$ follows from $71^2>5000$. For $M=2\kappa-1$ the total defect $C$ on a block is at least $c_0R$. Bounding the product by $e^{-S_A}$ and using the chord on $[0,C]$ costs at least $1-e^{-c_0R}$ per full block. Counting leftover shifts at one gives $1-(\lfloor L/M\rfloor/L)(1-e^{-c_0R})$, including $R=0$ or $L<M$.

Define the pair bound to be 1 for $m<2$ or omit these factors in (2.13). Without a Mersenne prime, CRT inverts $2^{E_v}N_\kappa$ at each prime. For $A\le\lfloor9\kappa/8\rfloor$ the residual difference is below $2^{A-\lfloor3\kappa/2\rfloor+2}\le2^{5/2-3\kappa/8}$ in modulus. Squaring and multiplying by $\pi^2/2$ gives $16\pi^2 2^{-3\kappa/4}$ per pool. Summing over at most $2^{\kappa/2-1}$ pools even gives $8\pi^2 2^{-\kappa/4}$ globally. The window average lower bound $9/16-o(1)$ holds on this subsequence for the **pair majorant**. This proves an order-of-growth limitation, without identifying an optimal window constant or lower-bounding the permanent.

## F2-83-5 · Entropy and observable implications

**Rational shifts pass.** Euclidean division works also for negative numerators and $Q=1$. Modulo $g^L$ the integer part drops out. The entire unseen suffix affects the block through the one bit $c_t$ in L336, even for arbitrarily long carries. Given $(\rho_{t-1},c_t)$ the block translation is invertible. No causal transducer or independence of this tag is assumed. Joint empirical entropy changes by zero with the tag retained, so the normalized difference is at most $\log_g(2Q)/L$. Use the **outer limit** in width after either inner limit at L341, as justified by [GF-600 L426](../../notes/phase81/Primes/README.md#L426). Simply taking the infimum of a bound with a width-dependent error would be insufficient.

Finite coordinate changes shift the sum by a rational since slot lengths stay fixed. The irrational event and the two measurable entropy limits extended by zero off it are invariant under every finite change. Fixing any finite prefix of coordinates thus gives a measurable version depending only on the rest. Independence and the zero-one law make both constants deterministic for fixed $b,\alpha,g$, simultaneously in countably many $g$. GF-600 Theorem 2.2(2–3) supplies almost-sure irrationality and the lower bound $1-\alpha$ for $\alpha<1$.

**Fejér constant passes after correcting L374.** At distance at most $1/(2M)$ the kernel is at least $4M/\pi^2$, including the center. Midpoint orthogonality gives $M,-M,0$ for equal indices, differences $\pm M$, and the rest. At $M=4,N=1,r=1$ the moduli are $3/4$ and $1/4$, so the final equality at L374 fails termwise. Sum first and use $a_{r-M}=\overline{a_{M-r}}$ to obtain

$$
\sum_{r=1}^{M-1}|a_r-a_{r-M}|^2
\le 2\sum_{r=1}^{M-1}(|a_r|^2+|a_{r-M}|^2)
=4\sum_{r=1}^{M-1}|a_r|^2.
$$

The squared prefactor times $M$ is $\pi^4/(16M)$ as claimed. Aligned probabilities are at most $L$ times sliding probabilities since $m-L+1\le L\lfloor m/L\rfloor$. The collision cost $L^2$ disappears after taking negative log divided by $L$. A liminf energy bound gives **upper** dimension, a limsup bound gives **lower** dimension. At L362 qualify the biased Bernoulli example by $\beta\le3-\log_2 5$. For its limiting measure the first $L$ bits and remaining tail are independent. Dropping the tail Fourier factor and applying discrete Parseval to the first bits gives mean squared modulus at most $(5/8)^L$. Mode one has nonzero product since no factor vanishes and deviations from one are summable. The example cannot cover $\beta=1$ since the one-bit entropy is below one.

**All cuts.** L393–400 need “for sufficiently large $N$”. At $N=16$, $K=4<k_0=5$, the class maximum is empty and the permitted $W=64$ exceeds $N$ in GF-607 (2.16). Also $\lfloor2^5/5^5\rfloor=0$ while (2.8) needs positive length. Delete the last sentence of L400. At $k=30$ the minimum length is 44, below even the smallest class-29 prime. No orbit covering property of this kind is needed.

For large $N$, take expectation before absolute values in [GF-607 (2.16)](../../notes/phase82/Primes/README.md#L400). The early and straddling fractions are $O(N^{-1/2}\log N)$ and $O((\log N)^4/N)$ uniformly per lag. For $k\ge k_0$, completed lengths after losing $d$ exceed the threshold eventually by $km_k\ge2^k/6$. The single short final piece costs at most $12/K^5$ before the absolute prefactor since $N>2^K/12$. Other pieces start at shift zero within their class. This gives (3.5) asymptotically, without restricting cuts to pool boundaries.

**Levels I and III pass conditionally.** With $W=k_0^3$, the second moment is $O_h((\log N)^{-3})$. At $N_m=\lfloor\exp(m^{3/4})\rfloor$ and threshold $m^{-1/4}$ the probability cost is $O_h(m^{-7/4})$. Borel–Cantelli and relative spacing $O(m^{-1/4})$ cover all cuts. GF-600 Theorem 3.1(2) extends uniformly by [GF-607 L383](../../notes/phase82/Primes/README.md#L383). Its slot error depends only on lengths and the common tail cap. GF-607 (2.11) yields (3.6), including $1/2-\sqrt2/3>1/35$ since $99^2>2\cdot70^2$. Taking all fixed positive modes, conjugates and a countable intersection gives normality and both dimensions one.

**Level II needs a proof change at L442.** Averaging (3.5) takes the class maximum separately for each mode. L412 controls the average at a common class. A cyclic array with a single 1 in each class, rotating among the modes, has tiny class means but every mode attains 1 in a sufficiently long class range.

Use L436 **before** the maximum over classes. Write $B_{k,h}$ for the two maxima in L412 at fixed width $L$, with $W=\lceil2^{\beta L}\rceil$. For each lag the retained contribution after division by $N$ and averaging over modes is bounded by

$$
\sum_k \frac{L_{k,N,d}}{N}\left(2^{-L}\sum_{h=1}^{2^L-1}B_{k,h}\right)
\le C_*2^{-\beta L}+o_N(1).
$$

Indeed the weights are independent of $h$, sum to at most one, and the minimum retained $k$ tends to infinity. Summing with $4/W$ and adding $2/W$ gives the claimed $(2+4C_*)2^{-\beta L}$ limit bound. Fatou for the liminf, Markov and Borel–Cantelli in $L$ add another polynomial $L^2$ loss, harmless in L382. This recovers $\mathrm{Dim}_{\rm FS}\ge\beta$ conditionally. Tail constancy identifies the constant. L412 alone supplies no limsup energy bound for individual realizations. Narrow §6 accordingly and distinguish word width from shift length.

**Strictness fails as an inference.** For fixed $h$ and $d<k^3$, fewer than $(k^3+\log_2 h)/(k-2)$ preceding pools can be contaminated by factors of $h(2^d-1)$. GF-607 abundance leaves $\gg2^{k/2}$ good large pools. Thus UDG gives even $\exp(-c2^{k/2}k^{-A})$ and implies all-mode SAD, which implies each finite band and the Cesàro premise at 1 by fixing width first. L446 correctly budgets $O_h(2^k/k^8)$ arbitrary changes against length at least $\lfloor2^k/k^5\rfloor$. Edited arrays need not be realizable. Indeed on a good nonsingleton pool a non-Mersenne prime gives a nonintegral swap difference, precluding modulus one. Withdraw strictness for the actual kernels at L45–48, 61, 419 and 446. No strict chain between Levels I and II is established.

**The control at L420–448 passes for the Weyl conclusion only.** $93\cdot11=1023$, and $2^5\equiv-1\pmod{11}$ with $2^2\not\equiv1$, giving order ten. Unbounded zero runs and recurring ones exclude rationality. No run contains four ones, so disjunctivity fails. The $20R$ buffered shifts per block and a final partial block cost $O_R(N^{-1/2})$. The rest lie within $2^{-10R}$ of an equally weighted 11-point grid up to vanishing weight errors. This gives Fourier limit $1_{11\mid h}$ and direct one-density $5/11$. For discrepancy enlarge every arc by that radius on both sides and use complements, giving upper limit at most $1/11+2^{1-10R}$. A shrinking test arc around a grid point after taking $N$ large gives the matching lower limit. This supplies the uniform step for an atomic limit. At widths $10\ell$ the two pure aligned words carry asymptotically all mass, so both dimensions vanish. This real satisfies the finite-mode conclusions only. It does not instantiate SAD for the prime process, which already has almost-sure lower dimension at least $1/2$.

## F2-83-6 · Scope and sources

The half-prefix law gives the natural order probability $1/(2!2!1!1!3!2!)=1/48$ through class 5, tending to zero by infinitely many nonsingleton pools. L458 should say an almost-sure event **may omit** any prescribed null singleton. At L459 a singleton has $|\Psi|=1$, whereas its complex kernel at 1 for the singleton $p=5$ is $e(32/5)\ne1$. No almost-sure claim settles increasing-order irrationality or digit laws. Finite prefix comparisons give no such transfer either.

The [roster](../../docs/benchmarks/classical-constants.toml#L1216) identifies BC-48 as decimal prime concatenation. [BC-27](../../docs/benchmarks/classical-constants.toml#L665) is Euler's product. The reviewed commit touched only five F2 files. Zero benchmark changes. No base-two normality or transcendence conclusion for BC-48 follows.

External statements checked 2026-12-21, without retaining papers.

- [Montgomery and Vaughan, The large sieve (1973), Theorem 2, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3) applies at modulus and residue 1, $x=uy_k-1>0$, $y=y_k>1$, for the GF-607 pool cap. The threshold split gives proportion at least $\log 2/(24-\log 2)>1/35$.
- [Case and Lutz, Finite-State Mutual Dimension, v1, §4, Theorem 4.9](https://arxiv.org/pdf/2109.14574v1#page=27) states both finite-alphabet aligned entropy identities by attribution to Bourke, Hitchcock and Vinodchandran. Normalizing by $L\log g$ matches the note.
- [Copeland and Erdős, Note on normal numbers (1946), p. 857](https://users.renyi.hu/~p_erdos/1946-01.pdf#page=1) applies to increasing primes written in decimal by the counting condition for each exponent below one.

The [existing Lean module](../../NormalityChecker/Phase80PrimeOrder.lean) treats finite rational sums on lists, denominator and tail bounds, and counting lemmas. It supplies no formal theorem for these permutation expectations or entropy limits. The F2 deductions are paper arguments. All three SAD premises and the large-pool pointwise gap remain open.

## Finite certificate and independent Hail receipt

I checked the [inputs](../../notes/phase83/Primes/inputs.json), source and [expected bytes](../../notes/phase83/Primes/expected_output.txt). The sieve, modular inverses, floor roots, Machin identity, octant signs, alternating bounds after range reduction, rational interval products and outward rounding agree with the finite tasks. The following limits affect the certificate.

1. L491–498 uses the **lower** endpoint of the proposed floor. Use `pi_lo` to bound the floor from above. The residue identities independently suffice by the paper inequality. There are 16 pair tests among 18 pools, 373 prime tests in five specified cases and three separate pool-local CRT witnesses.
2. The six selected pools all have $m\ge3$, so all 12 separated comparisons run. The 51 orbits, atom counts and class products $1/12,1/11520$ pass.
3. L770–771 tests the immediate predecessor only for lags 1–3, giving $48(38+37+36)=5328$ identities. L878–884 tests real overlap and both hull widths below $10^{-15}$, omitting imaginary overlap. Even overlap in both coordinates proves consistency only. L921–927 tests 1,944 congruences. L747–751 compares the true exit of $(5,2)$ to its internal reset $1/2$. The next A2 start is an independent torsion draw. For the specific choice $D^*_{5,3}=29\cdot31$ incompatibility follows from the tested denominator multiple $17\cdot19\cdot23$, without simulating a draw. Do not claim mismatch for every allowed modulus.
4. The 294 pair windows use starts 0, 5, 11. Full kernel defect tests use the first window at classes 5 and 6, with averages at lengths $(9,13,15)$ and $(11,15,18)$. L1030 compares to a lower endpoint for $c_0$. L1033–1036 uses an **upper** exponential endpoint at a lower argument, making the purported lower cap an upper bound. Use $1-\mathrm{sqrt2\_lo}/2$ and the lower exponential endpoint instead. L1074,1083 use weak comparisons for strict output labels.
5. The 90 tags and three six-point collision inequalities pass. L1181 onward checks residue classifications, without evaluating the root sums. The period and digit arithmetic supports the control. Orbit limits, discrepancy equality and dimensions require the paper proof. L1222 assigns $1/48$ directly, independently justified by the 48 histories. The decimal prefix has 20 digits.
6. AST and byte checks agree with source inspection. Optimized execution preserves the checks.

**Replay passed.** From clean HEAD I streamed `git archive HEAD notes/phase83/Primes` by binary pipe to `ssh -o BatchMode=yes hail`. On Linux x86_64, Python 3.14.4, I extracted into a private `mktemp -d /tmp/p83_F2_rev.XXXXXX` directory with EXIT trap cleanup and ran from the archived package on 2026-12-21 UTC. Archive and SSH exited 0. Both runs passed all six checks, with eight LF lines, terminal LF and no CR.

| Command | Exit | stderr bytes | stdout bytes | cmp against reference | Wall time |
| --- | ---: | ---: | ---: | ---: | ---: |
| `python3 -I -B check_prime_crt_dyadic_progression.py` | 0 | 0 | 1681 | 0 | 7.318 s |
| `python3 -I -B -O check_prime_crt_dyadic_progression.py` | 0 | 0 | 1681 | 0 | 7.424 s |

| Artifact | SHA-256 |
| --- | --- |
| Checker | `1be62f67f9e38c6ec89f98eed1aa969e1684a743b4054d48847f3efce7cbbcdc` |
| Inputs | `e9897aec8fe909d5bcda0039b689b9d4539b8747bc8be886d06cf4d92a7ef6cc` |
| Reference and each stdout | `5fc10146fd67e292cd009c2213519ce352a9ee8eb69e1ad675d948bd40403844` |

All three input hashes rechecked unchanged. A separate Hail run in a fresh private archive used `python3 -I -B -` to check pool sizes by trial division for classes 3–14 and evaluate the checker in memory with the corrected endpoints above, strict persistence comparisons and imaginary overlap required. All six sections still passed, exit 0. This supplemental check shares the interval primitives. It does not change what the committed checker establishes. No package file was edited.
