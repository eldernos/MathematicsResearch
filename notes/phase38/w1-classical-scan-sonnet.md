# Phase 38 · Wave I · Track F — Classical constants beyond ln 2 and the 50-constant compatibility scan

Agent `W1-F-Sonnet` (Claude Sonnet 5.5), base commit `780f4fb`. Verification script: [`scripts/phase38_classical_scan_sonnet.py`](../../scripts/phase38_classical_scan_sonnet.py) (standard library only, exact integers and `Fraction`, no floating point; run `python3 -I -B scripts/phase38_classical_scan_sonnet.py`, 183 checks, exit 0).

**Scope and status.** This note is a research scan. It changes no benchmark status, no roster entry, no registry entry, no atlas entry, the README or the site. Every statement carries one evidence label: *Kernel-verified*, *Lean-supported paper proof*, *Paper proof*, *Finite certificate*, *Conditional*, *External input* or *Open*. Nothing here is *Kernel-verified* by this note: no Lean file was written or built. Finite digit statistics are finite measurements only. The adversarial cross-checks in this note were made by the authoring model and are **not independent human peer review**.

Notation. *b* is an integer radix; H_N is the N-th harmonic number; s_k is Sylvester's sequence (s_0 = 2, s_{k+1} = s_k² − s_k + 1); "rational enclosure" means an interval with rational endpoints that provably contains the number.

## 1. Headline results

| # | Result | Label | Where |
|---|---|---|---|
| H1 | Cahen's constant C has the exact Egyptian form C = Σ over even j of 1/s_j, and the exact continued fraction [0; 1, 1, 1, D₁², D₂², …] with D_{k+1} = D_k D_{k−1}² + D_{k−1}; hence μ(C) = 3 is recovered from the CF alone | Paper proof, with Finite certificate through k = 14 | §6, S6 |
| H2 | **γ**: BA-76's top-shell obstruction extends from dyadic to every base-*b* extrapolation, to skeletons *b*^j, j!, j², Fibonacci, and contains the Vacca–Addison series via an exact identity; the cost law ln den + ln height ≥ shell survives; no escape found | Finite certificate (exact, all listed parameters) with Paper-proof sketches; γ remains exploratory, outside BC-01…50 | §4, S4 |
| H3 | **1/e**: the only dyadic signed factorial groups up to index 20 are the 8 subsets containing {3, 4} (−1/3! + 1/4! = −1/8), against none for *e* (SY-15 re-certified to index 20); the alternating pair (p, p+1) has no pole at p | Finite certificate (N ≤ 20); pair identity is a Paper proof | §5, S5 |
| H4 | **π**: controlled decomposition π = y_m + z_m with the tail bracket r_{m+1}16^{−(m+1)} < z_m < (16/15)·that; y_n alone decides 150 of 150 hex digits (smallest carry margin 0.019 hex units); mixing BBP with Bellard cannot remove BBP-only top-band primes | Paper proof (bracket) + Finite certificate (digits, primes); normality is **not** claimed | §3, S1 |
| H5 | **π²**: π² = 12 Li₂(½) + 6 (ln 2)² and π² = 18 Σ 1/(n² C(2n, n)); EA-06 has pole order exactly 2 at top-band primes (K = 30) | Finite certificate (enclosures, identities) | §3, S2 |
| H6 | One integer Machin lattice for atanh(1/251), atanh(1/449), atanh(1/4801), atanh(1/8749) gives ln 2, ln 3, ln 5, ln 7 with integer coefficients; ln 3, ln 10, BC-24/25/26 are rational-term series | Paper proof (unique factorisation) + Finite certificate | §3, S3 |
| H7 | **Pruning**: 7 algebraic, 6 transcendence-open, 37 proved-transcendental roster constants; Prop. P1 excludes 7 × 37 = 259 (constant, algebraic irrational) pairs | Paper proof (P1), roster parsed from the TOML | §7, S7 |
| H8 | Full 50 × 8 compatibility matrix (§8) | Mixed, per row | §8, S8 |

Most promising new routes (ranked; none changes a status): (1) **BC-10 / BC-25 / BC-26 / BC-24**, rational-term dyadic-type series (radix 2 or 3) that enter the ln 2 toolkit directly; (2) **BC-17** signed factorial classification; (3) **BC-44** CF structure feeding GF-183/GF-195/GF-196; (4) **BC-12** exact split into a dyadic Taylor series plus the square of ln 2; (5) proposals only: **BC-06** Padovan numeration, **BC-42** Zeckendorf-aligned Lambert analysis, **BC-21** periodic-residue restricted-denominator bound.

## 2. Conventions and what the script checks

Every real number in the script is a rational enclosure. The script contains no float literal, no true division and no `float()`; the final AST audit re-checks this on its own source. Section S0 reloads `docs/benchmarks/classical-constants.toml`, checks that the identifiers are exactly BC-01…BC-50 in order, and compares all eight status fields of every row with a snapshot of the base commit; S8 repeats this after the whole run, so a mutation by this script is impossible (it opens files read-only, which the audit confirms).

## 3. F2 — π and π²

**Setup.** BBP: π = Σ_{k≥0} r_k 16^{−k} with r_k = 4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6) = 8(120k² + 151k + 47) / ((8k+1)(8k+4)(8k+5)(8k+6)).

**Proposition F2.1 (termwise).** r_k > 0 and r_{k+1} < r_k for all k ≥ 0. *Paper proof with an exact polynomial certificate:* the polynomial num(k)·den(k+1) − num(k+1)·den(k) has coefficients (7085376, 39688704, 85148160, 87097344, 42369024, 7864320, 0), all non-negative with positive constant term; S1 checks the closed form for k < 400 and the coefficient list exactly.

**Proposition F2.2 (controlled information decomposition).** Put y_m = Σ_{k≤m} r_k 16^{−k} and z_m = π − y_m. Then r_{m+1}16^{−(m+1)} < z_m < (16/15) r_{m+1}16^{−(m+1)}. *Paper proof:* r is decreasing and positive, so the tail is bounded below by its first term and above by the first term times the geometric series Σ16^{−i} = 16/15. *Consequence:* the hexadecimal digit at position n+1 is determined by y_n unless the fractional part of 16^n y_n lies within the tail bracket of a carry boundary. *Finite certificate:* for the first 150 hex digits y_n alone decides every position (smallest carry margin 0.01910678 hex units, compared against an 820-bit Machin enclosure of π). This separates **digit extraction** from **normality**: Prop. F2.2 says nothing about frequencies of digits of π. Bailey–Crandall base-16 normality of π needs their Hypothesis A (**Conditional**, not proved).

**Proposition F2.3 (no gain from fixed-weight BBP–Bellard mixtures; repaired per `R3-Sol` F1).** At binary shift s (with aligned BBP term index n = s/4), the Bellard prefix denominators use only primes ≤ s + 9, while CC-08's top-band primes p ≡ 1, 5 (mod 8) in (4n+3, 8n+1] divide the BBP prefix denominator with valuation −1. Any **fixed** rational mixture α·BBP + β·Bellard with α a p-adic unit and β p-integral keeps every BBP-only prime p in (s+9, 2s+1] with valuation −1 (equivalently, for any fixed rational weight with α ≠ 0 and growing shift s, at most finitely many primes dividing num(α) or den(β) can cancel; note that shift-dependent weights can cancel an individual prime, e.g., at s = 20, p = 37, (37/38)A + (1/38)B has v_{37} = 0). *Finite certificate:* S1 at shifts 20, 40, 60 for p-unit BBP / p-integral Bellard weights (2, 3 and 6 such primes); the structural statement is the one-pole valuation argument behind CC-08 (**Paper proof** by the same reduction as CC-08 and SY-21/SY-22, not re-proved here).

**Machin / Gauss.** S1 finds exactly four two-term arctangent relations with a ≤ 60, b ≤ 240, |c| ≤ 8 (**Finite certificate**: the Gaussian-integer candidate test admits five, one being a 2π alias removed by rigorous angle enclosures). The three-term Gauss relation 12 atan(1/18) + 8 atan(1/57) − 5 atan(1/239) = π/4 is verified, and Bellard's series matches π.

**π² (BC-12).** EA-06 (base-64 BBP for π²) is checked by enclosure overlap at 2^−700; π² = 18 Σ 1/(n² C(2n, n)); π² = 12 Li₂(½) + 6 (ln 2)² (**Finite certificate**, enclosure). The split places BC-12 in the dyadic Taylor toolkit plus the square of BC-09, but the square is nonlinear and transfers no digit statement. EA-06's five rays have squared denominators (6k+j)²: top-band primes have pole order exactly 2 (K = 30, 18 primes tested).

**Verdict (F2).** No normality route is created. What is new: a rigorous digit-extraction/carry certificate for the BBP decomposition, the exactness of the "no mixing gain" statement, and the Li₂ split. Radix-primary insertion ratios ≥ 8 (π) and ≥ 6 (π²) are excluded by BA-36 (**External input** for the measure bounds μ(π) ≤ 7.1032, μ(π²) ≤ 5.095412).

## 4. F3 — Euler's γ (exploratory; outside BC-01…BC-50)

Let R_m^{(b)} = (m+1) H_{b^m} − m H_{b^{m+1}} (the ln *b* coefficient cancels).

**G1 (extrapolation).** R_m^{(b)} = γ + ((b−1)m + b) / (2 b^{m+1}) + O((m+1)/b^{2m}), and R_m^{(b)} > γ. *Paper proof:* H_N = ln N + γ + 1/(2N) − 1/(12N²) + … gives the leading term ((m+1)b − m)/(2b^{m+1}); *Finite certificate:* b = 2…7, m up to 8/5/4/4/3/3, with the error bound (m+1)/(10 b^{2m}).

**G2 (Vacca–Addison embedding).** With V_b(N) = Σ_{n=2}^{N} (−1 + b·[b | n]) ⌊log_b n⌋ / n one has V_b(b^M − 1) = R_{M−1}^{(b)} + ((M−1) − bM)/b^M exactly, so γ is bracketed by V_b(b^M−1) < γ < R_{M−1}^{(b)}, a rational bracket of width ((b−1)m + b)/b^{m+1}. *Finite certificate:* exact equality for b = 2…7 and all M in the listed ranges; the b = 2 case reproduces the Phase-37 identity (GF-193). The general identity is an Abel summation over the shells b^j ≤ n < b^{j+1} (**Paper proof**, sketched only).

**G3 (generalised top-shell local valuation theorem; repaired per `R3-Sol` F2).** Let Φ = Σ w_j H_{N_j} with a skeleton N_0 < … < N_M, N_M ≤ N_{M−1}². Every prime p in (N_{M−1}, N_M] that does not divide the denominators of the w_j, the numerator of w_M, or the numerator of H_t with t = ⌊N_M/p⌋ (for example, at N_{M−1} = 10, N_M = 34, p = 11 has H_3 = 11/6 so H_{34} is 11-integral), has v_p(Φ) = −1. *Paper proof:* p H_{N_M} ≡ H_{\lfloor N_M/p \rfloor} (mod p) while earlier H_{N_j} are p-integral. *Finite certificate:* skeletons b^j (b = 2, 3, 5, 6, 10), j!, j², Fibonacci, three weight draws each, 1 000+ good primes tested, no exception. For fixed-ratio broad shells (e.g., N_M = b^M with b ≥ 2, where local harmonic numerators are bounded or 1 for t = 1), PNT yields linear-in-N_M denominator growth; for short shells such as consecutive squares (where (N_{M−1}, N_M] can even be empty, e.g., (13, 16]), retain only the actual good-prime product Π_{p good} p.

**G4 (good-prime cost law; repaired per `R3-Sol` F2).** Removing good top-shell primes from den(Φ) forces the good-prime product Π_{p good} p (excluding primes dividing local harmonic numerators H_{\lfloor N_M/p \rfloor}) to divide den(Φ)·|num(w_M)|·∏ den(w_j), giving ln den(Φ) + ln H_prod(w) ≥ ln Π_{p good} p. *Finite certificate:* weights w_M = Π(shell) remove every shell prime from the denominator (M = 6…9) and the inequality holds on the same instances; dyadic shell bits at M = 8 exceed 100 while Romberg weights of order J ≤ 4 are far smaller. Sondow-type integral weights have exponential height (bits ≥ 0.75 N_max for the sampled n), and d_{2n} A_n is an integer, with good shell primes surviving conditional on nonvanishing of the polar coefficient (e.g., at n = 3, p = 5 the polar coefficient vanishes mod 5).

**G5 (p-adic law, prime base).** v_p(R_m^{(p)}) = v_p((p−1)m + p) − m − 1 for p = 2, 3, 5, 7 (**Finite certificate**), and p^m H_{p^m} is a p-adic unit with v_p of consecutive differences at least 2m + 2.

**Verdict (F3).** No escape from BA-76 was found: base-*b*, factorial, quadratic and Fibonacci skeletons, the Vacca–Addison series and Sondow-type weights all fall under the same top-shell mechanism or its cost law; divisor/Euler-product regularisations and Apéry-like recurrences were examined and produce no bounded-height cancellation of the top shell. γ stays **Open** and exploratory.

## 5. F4 — e, 1/e, e², factorial identities

**Pair identity (Paper proof).** 1/n! − 1/(n+1)! = n/(n+1)!, hence 1/e = Σ_{m≥1} 2m/(2m+1)!. *Mechanism:* an alternating pair (p, p+1) has no pole at an odd prime p (v_p = 0 for p ≤ 97 checked), whereas the positive pair keeps v_p = −1. This is the only cancellation mechanism the alternating series has and *e* lacks.

**SY-15 preserved (Finite certificate).** For positive finite subsets of Σ 1/n!, no subset with maximal index 3…20 has a dyadic sum (the obstruction of SY-15 is re-certified to index 20). For signed subsets of 1/e, dyadic sums occur at maximal index 4 only: exactly 8 subsets, all containing {3, 4}, from −1/3! + 1/4! = −1/8 (S_4(1/e) = D_4/4! = 3/8). Radix 6: maximal indices 3, 4, 6 (8, 16, 32 subsets); radix 10: 4, 5 (8 each). Beyond N = 20 the claim is open.

**Euler CF and restricted denominators.** The CF [2; 1, 2, 1, 1, 4, …] brackets *e* (k < 150). Convergent denominators of *e* are of the form m·b^n with m ≤ b^n only for small k (largest index 5 for b = 2, 2 for b = 3, none for b = 5, 6, 10; k < 400), consistent with GF-173/GF-183 (**Finite certificate**). The periodicity A_{q+n} ≡ A_n (mod q) is verified for q ≤ 60, n < 120 (CC-09). Taylor numerators A_n and n! share little: for 100 ≤ n ≤ 1200 the reduced denominator has at least 974/1000 of the bits of n!, and gcd(A_n, n!) < 2^42.

**e² (BC-18).** The Hurwitz CF [7; 2, 1, 1, 3, 18, 5, 1, 1, 6, 30, 8, 1, 1, 9, 42, 11, 1, 1, 12, 54, …] is verified from a rigorous enclosure (first 21 quotients). Structural fact: v_2(2^k/k!) = s_2(k) ≥ 1, so every base-2 prefix denominator of Σ 2^k/k! is **odd**, unlike *e* (**Finite certificate**, k < 200; the identity is Legendre's formula, a Paper proof).

**Verdict (F4).** SY-15's dyadic obstruction is preserved; the new exact data are the pair mechanism for 1/e and the odd-denominator regime of e². No distribution statement follows.

## 6. F5 — Cahen's constant (BC-44) and the Pierce/Engel/CF/Mahler links

**Theorem C (Paper proof, Finite certificate k ≤ 14).** Let s_k be Sylvester's sequence and C = Σ_{k≥0} (−1)^k/(s_k − 1).

1. Since s_{k+1} − 1 = s_k(s_k − 1), 1/(s_k − 1) = Σ_{i≥k} 1/s_i. Hence C = Σ_i (1/s_i) Σ_{k≤i} (−1)^k = Σ over even i of 1/s_i = 1/2 + 1/7 + 1/1807 + ….
2. The partial sums C_k have denominator D_k = Π_{k−i odd} s_i, with D_{k+1} = D_k D_{k−1}² + D_{k−1} and numerators N_{k+1} = D_{k−1}² N_k + N_{k−1}; consecutive partial sums are Farey neighbours (N_k D_{k−1} − N_{k−1} D_k = (−1)^k).
3. Consequently CF(C) = [0; 1, 1, 1, D_1², D_2², D_3², …], with partial quotients 4, 9, 196, 16641 = 2², 3², 14², 129², and C_k is the convergent N_k/D_k (k ≥ 2, via |C − C_k| < 1/(D_k D_{k+1}) ≤ 1/(2D_k²)).
4. a_{i+1}/q_i = D_{i−2}²/D_{i−1} lies in (½, 2) for i ≥ 4, so ln a_{i+1}/ln q_i → 1 and μ(C) = 2 + 1 = 3; Roth then gives transcendence (an **External input** route; the registry already cites Davison–Shallit).

**Legendre–Fatou candidates.** The only candidate denominators for restricted approximations are Q ∈ {D_k, D_{k+1} ± D_k}; the b-free part of such a Q divides b^d − 1 for some d ≤ 300 only for k ≤ 5 (b = 2, 3, 10, k ≤ 12; **Finite certificate**). This supports GF-183's restricted-denominator exponent 2 and GF-195/GF-196, and feeds the BA-77 doubly-exponential carry-drift picture. **No** distribution statement for C is claimed; all roster fields for BC-44 remain open.

**Pierce/Engel/Mahler.** The Egyptian form in item 1 is the even-index subsum of Sylvester's greedy expansion of 1 (Σ 1/(s_k − 1) telescopes to 1); the Mahler-method link gives transcendence, not digits (**External input**).

## 7. F5 (pruning) — transcendence-impossibility pruning of representation classes

Let the roster classes be parsed from the TOML: **algebraic** BC-01…BC-07; **transcendence open** BC-22, BC-37, BC-38, BC-39, BC-42, BC-48; **proved transcendental** the remaining 37.

**Prop. P1 (Paper proof).** If α is transcendental and R is a nonconstant rational function over ℚ̄, then R(α) is transcendental. Consequently none of the 37 proved-transcendental constants is a nonconstant algebraic function of any of BC-01…BC-07 (7 × 37 = 259 pairs), and no representation of an algebraic constant as such a function of a transcendental constant exists.

**Prop. P2 (Ridout-gap class; Paper proof via Ridout/Roth, External input).** A number whose rational prefixes have S-unit denominators and insertion ratio > 1 is transcendental (BA-36); every number with a proved irrationality exponent μ > 2 is transcendental. So no algebraic roster constant has a Stoneham, Kempner–Fredholm (ratio 1 gives only exponent 2, so this class carries no gap), Liouville or Mahler-lacunary-type representation. S7 re-verifies the parameters: Stoneham α(2,3) (ratio ≥ 3/2, error < q^{−5/2} for j = 2…12), Kempner–Fredholm (error < 2/q², k ≤ 10), Liouville (error < 2q^{−(j+1)}, j ≤ 5), the union-gap lemma for the pairs (2,3), (3,5), (2,5), (3,7), (5,7), (7,11), and a Copeland–Erdős check (worst zero-run/prefix-length ratio 0.6% for L ≥ 100 over 3000 primes — finite evidence that no Ridout gap exists; not a theorem).

**Prop. P3 (External input).** Algebraic irrationals have no automatic, Sturmian or linear-complexity digit sequences in any base (Adamczewski–Bugeaud); the cap-two field of GF-94/GF-101 covers transcendental elements only. These statements prune the algebraic rows BC-01…BC-07 from every "structured digit sequence" template.

**Exact roster identities (Finite certificate unless stated).** BC-39: 1/(2ⁿ+1) = 1/(2ⁿ−1) − 2/(4ⁿ−1) (E_+ = E − 2E(4), a termwise Paper proof); BC-38: 1/(2^{2m−1}−1) = 2/(4^m−2); BC-37: E = E_odd + E(4); BC-34 = 1 + 4·BC-40 (enclosure overlap 2^−296); BC-27 Euler product = pentagonal series; BC-43: Σ σ(n)2^{−n} = Σ n/(2ⁿ−1); BC-21 = I_1(2)/I_0(2) = [0; 1, 2, 3, …]; BC-22: ζ(3) = (5/2) Σ (−1)^{n+1}/(n³ C(2n, n)); (2φ−1)² = 5 in ℤ[φ].

## 8. F6 — Whole-roster compatibility matrix (BC-01…BC-50)

The eight fields per constant are: (1) existing representations; (2) compatible normality templates; (3) compatible nonnormality / classification templates; (4) rationalisation or cancellation mechanisms; (5) provably impossible representation classes; (6) best transfer route; (7) weakest unresolved proof obligation; (8) whether Phase 38's inverse-representation campaign exposes a genuinely new route. Field 8 carries a code: **N** new exact structure verified here, **S** sharpened exclusion or calibration, **R** exact reduction to another roster row, **P** proposal only (no theorem), **T** owned by another Phase 38 track, **0** none. Every identifier cited (GF-, CC-, ST-, SY-, DS-, EA-, BA-, BF-) is checked by the script to exist in `docs/`.

| BC | Constant | Field-8 code | Best transfer route (field 6, abridged) |
|---|---|---|---|
| BC-01 | √2 | S | Pell-Ostrowski: D+(sqrt2;2)<1 iff the set {n : k_Pell(2^n)=1} has positive lower density (GF-68); ... |
| BC-02 | √3 | S | Universal base-b Ostrowski discrepancy criteria (GF-62) for the period-2 continued fraction; the registry ... |
| BC-03 | √5 | R | Transfer from BC-04: the Zeckendorf criterion CC-07 for phi settles normality of sqrt5; D+ does not ... |
| BC-04 | Golden ratio φ | 0 | CC-07 reduction to a bounded-Zeckendorf-index density statement for the doubling orbit. |
| BC-05 | ∛2 | 0 | Cubing carry hierarchy (GF-62) gives carry lower bounds only; the BA-21 neutralization mechanism indicates ... |
| BC-06 | Plastic number ρ | P | Proposed, not proved: a Padovan-Ostrowski analogue of CC-07 for the binary doubling orbit. |
| BC-07 | √2 + √3 | 0 | None beyond GF-62 digit-count bounds for algebraic images. |
| BC-08 | π | S | SY-08 ray decomposition; passage to the full constant needs a uniform absolute-tail estimate (SY-08 scope). |
| BC-09 | ln 2 | T | GF-194: D-(ln2;2)<1 iff a fixed dyadic Taylor mean deficit and limsup C01(N)/N>0; prime-centered Hankel ... |
| BC-10 | ln 3 | N | Port the ln2 machinery (window-denominator cap BA-07, kernel/Hankel tools GF-50/GF-60) to the base-4 ... |
| BC-11 | ln 10 | N | Radix-10 Taylor-shift model for ln(10/9) combined with a theorem for ln3 (BC-10). |
| BC-12 | π² | N | SY-08-style joint ray decomposition of EA-06's five base-64 rays. |
| BC-13 | arctan(1/2) | S | Binary arctangent models CC-12 and the base-16 BBP-type grouping. |
| BC-14 | Gelfond's constant e^π | 0 | None available. |
| BC-15 | Gelfond–Schneider constant 2^√2 | 0 | None available. |
| BC-16 | e | S | GF-183: /e-a/(m b^n)/ > 1/(3m^2 b^{2n}) for 1<=m<=b^n in every radix b divisible by 2, 3 or 5; paired ... |
| BC-17 | 1/e | N | GF-183 for 1/e in radices divisible by a prime in {2,5,7,11,13}; GF-149 subword-complexity ratio >= 4/3 in ... |
| BC-18 | e² | S | GF-183 paired factorial schedules; limsup subword complexity >= 4/3 (GF-149-type input). |
| BC-19 | Γ(1/4) | 0 | None available. |
| BC-20 | Γ(1/3) | 0 | None available. |
| BC-21 | Continued-fraction constant [0; 1, 2, 3, …] | P | GF-28 mu=2 window-denominator and K_2 barriers; candidate transfer of the GF-183 restricted-denominator ... |
| BC-22 | Apéry's constant ζ(3) | 0 | GF-175 exact return valuations and GF-184 quadratic excursion equivalence. |
| BC-23 | L(1, χ_4) = π/4 | R | Transfer from BC-08 for normality; D+ does not transfer (DS-03, DS-10). |
| BC-24 | L(1, χ_{−3}) = π/(3√3) | N | Base-3 Taylor-shift/BBP-ray analysis of F(x)=atanh(sqrt x)/sqrt x type series at x=-1/3; BC-24 and BC-26 ... |
| BC-25 | L(1, χ_8) = ln(1 + √2)/√2 | N | BF-23/BF-24 toolkit for the binary series (BA-07 window cap, EA-41-type kernels), unreduced denominator ... |
| BC-26 | L(1, χ_{12}) = ln(2 + √3)/√3 | N | Same base-3 toolkit as BC-24 (twin evaluation). |
| BC-27 | Euler's product E_2 | 0 | Closed: the pentagonal support is the nonnormality template for E_2, E_2^3, E_2^4 and the theta rows. |
| BC-28 | Euler's product E_3 | 0 | Closed in base 3 (K_3 membership); remains a calibration row. |
| BC-29 | Euler's square E_2² | 0 | Existing GF-181/GF-187 family; no further transfer from BC-27 (squaring is nonlinear: BA-08-type additive ... |
| BC-30 | Euler's cube E_2³ | 0 | Closed (GF-04 is the exact calibration of maximal nonnormality for a theta-type series). |
| BC-31 | Euler's fourth power E_2⁴ | 0 | GF-53 and the eta-product family. |
| BC-32 | Partition constant P_2 | 0 | Partition-congruence structure (Ramanujan, Ono) gives 2-adic filtering of p(n) but not digit statistics. |
| BC-33 | Jacobi theta value Θ_3(1/2) | 0 | Closed (control). |
| BC-34 | Squared theta value Θ_3(1/2)² | R | Closed; exact affine identity with BC-40. |
| BC-35 | Cubed theta value Θ_3(1/2)³ | 0 | GF-43/GF-53 shell and kernel density arguments. |
| BC-36 | Eisenstein value E_4(1/2) | 0 | GF-08/GF-17 divisor-Lambert machinery. |
| BC-37 | Erdős–Borwein constant E | 0 | GF-41: conditional criterion halving the column threshold to 8 under shift invariance; GF-127/131/134/157 ... |
| BC-38 | Odd Erdős–Borwein constant E_odd | 0 | GF-134 all-stretch theorem for E and variants; GF-157. |
| BC-39 | Plus Erdős–Borwein constant E_+ | R | GF-168/GF-176 shift-invariant criteria. |
| BC-40 | Multiplicative Lambert series L_{χ_4}(2) | R | Closed (control). |
| BC-41 | Multiplicative Lambert series L_{χ_{−3}}(2) | 0 | Closed. |
| BC-42 | Reciprocal Fibonacci constant ψ | P | Zeckendorf-radix analysis of the Lambert terms; nothing recorded. |
| BC-43 | Divisor-sum Lambert value Σ σ(n) 2^{−n} | 0 | GF-08/GF-17 quasi-modular / Lambert machinery. |
| BC-44 | Cahen's constant | N | GF-183 restricted-denominator bound plus GF-195/GF-196 consecutive-partial-quotient control for digit ... |
| BC-45 | Kempner–Fredholm number | 0 | Closed (control). |
| BC-46 | Liouville's constant | 0 | Closed (control). |
| BC-47 | Champernowne's constant | 0 | Closed in base 10; binary question open (no known route). |
| BC-48 | Copeland–Erdős constant | S | Closed in base 10; transcendence open. |
| BC-49 | Binary Stoneham constant α(2, 3) | 0 | Closed (control, Lean-verified baseline). |
| BC-50 | Stoneham product α(2, 3) α(2, 5) | S | Unconditional ST-32 bound D⁺ ≤ 4/11 + 285/10¹² (ST-35 gives D⁺ ≤ 4/11 conditionally on an open residue condition); ST-07 isolated-sum transcendence; union-of-supports scan applies to {3^j} ∪ {5^k} alone. |

### BC-01 · √2

- **1. Existing representations** Root of x^2-2; CF [1;2,2,2,...]; Pell convergents; central-binomial series sqrt2 = sum C(2n,n)/8^n (EA-10); Catalan generating function at 1/8 (EA-11).
- **2. Compatible normality templates** None known. Rational-affine invariance (Wall; kernel-verified in GF-58) gives every irrational element of Q(sqrt2) (1+sqrt2, 1/sqrt2, ...) the same normality status in every base.
- **3. Compatible nonnormality / classification templates** None: BBCP, Adamczewski-Bugeaud and Bugeaud-Evertse give only digit-count and complexity lower bounds, not a nonnormality theorem.
- **4. Rationalization / cancellation mechanisms** No denominator cancellation; carry cancellation instead: exact squaring carry identity (GF-40, GF-62), signed-digit neutralization (BA-21), Pell-Ostrowski ground-index descent/dwell laws (GF-68, kernel-verified), Wieferich dichotomy for rational representatives (GF-73).
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** Pell-Ostrowski: D+(sqrt2;2)<1 iff the set {n : k_Pell(2^n)=1} has positive lower density (GF-68); unweighted geometric-mean equivalence for D+<1 (GF-184).
- **7. Weakest unresolved proof obligation** Positive lower density of ground-index-1 returns of the binary doubling orbit in the Pell-Ostrowski system (equivalently a positive lower density of binary digit transitions; BA-21 shows carry counts alone cannot give it).
- **8. New Phase 38 route?** [S] Pruning only: Prop. P1 excludes all 37 proved-transcendental roster constants as algebraic functions of sqrt2 (and conversely); no new transfer route.

### BC-02 · √3

- **1. Existing representations** Root of x^2-3; CF [1;1,2,1,2,...]; fundamental unit 2+sqrt3; the argument 1/sqrt3 of the rational-term series for BC-24 and BC-26 (verified in this note).
- **2. Compatible normality templates** None known. Status shared with every irrational element of Q(sqrt3) (GF-58).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Squaring bound chi_N(1/sqrt3) >= (-3+sqrt(4N-19))/2 (GF-62); signed-digit neutralization (BA-21); no denominator mechanism.
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** Universal base-b Ostrowski discrepancy criteria (GF-62) for the period-2 continued fraction; the registry has no sqrt3-specific ground-index density theorem (GF-68 is stated for sqrt2).
- **7. Weakest unresolved proof obligation** A sqrt3 analogue of GF-68: positive lower density of small-ground-index returns of 2^n in the Ostrowski system of [1;1,2,1,2,...].
- **8. New Phase 38 route?** [S] Pruning only; records that sqrt3 (algebraic) is the common argument of BC-24 and BC-26, but the passage is nonlinear and transfers no digit information.

### BC-03 · √5

- **1. Existing representations** Root of x^2-5; phi=(1+sqrt5)/2 (BC-04) is a rational-affine image ((2phi-1)^2=5 in Z[phi], verified); signed Catalan series (EA-12); Zeckendorf numeration.
- **2. Compatible normality templates** None known. Normality status identical to BC-04 and to every irrational element of Q(sqrt5) (GF-58, Pell-unit powers included).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Pell-binomial and arcsine-moment barriers (BA-38), squaring asymptotic constant 1 for 1/sqrt5 (GF-62); no cancellation mechanism.
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** Transfer from BC-04: the Zeckendorf criterion CC-07 for phi settles normality of sqrt5; D+ does not transfer (BA-09, GF-62: D+<1 is not rational-affine invariant).
- **7. Weakest unresolved proof obligation** Bounded Zeckendorf index of 2^n with positive lower density (CC-07), plus the affine-invariance gap for D+ itself.
- **8. New Phase 38 route?** [R] Exact reduction to BC-04 for normality questions (already kernel-verified in GF-58); nothing further.

### BC-04 · Golden ratio φ

- **1. Existing representations** phi^2=phi+1; CF [1;1,1,...]; Euler-Minding series (EA-27); Zeckendorf/Fibonacci expansions of 2^n; reciprocal of the plastic-type Pisot family is not relevant (degree 2).
- **2. Compatible normality templates** None known. Class of Q(sqrt5)\Q (GF-58).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Zeckendorf grids are the natural exact system: D+(phi;2)<1 iff for some K a positive lower density of n has least Zeckendorf index k(2^n)<=K (CC-07); universal base-b Ostrowski criteria (GF-62); window-denominator barrier (CC-50, GF-18).
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** CC-07 reduction to a bounded-Zeckendorf-index density statement for the doubling orbit.
- **7. Weakest unresolved proof obligation** Positive lower density of {n : k(2^n) <= K} for some K (CC-07).
- **8. New Phase 38 route?** [0] No new route.

### BC-05 · ∛2

- **1. Existing representations** Real root of x^3-2; binomial series (1+1)^{1/3} (radius 1, slow); Newton iterates; continued fraction with no known pattern.
- **2. Compatible normality templates** None known. Affine class {a+b*2^{1/3}} (Wall).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Self-contained cubing digit bounds and carry identity (GF-62); no denominator mechanism.
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** Cubing carry hierarchy (GF-62) gives carry lower bounds only; the BA-21 neutralization mechanism indicates it cannot give positive transition density.
- **7. Weakest unresolved proof obligation** A cubic analogue of GF-68 needs a numeration system in which doubling has controlled ground index; the CF of 2^{1/3} has no known structure, so no candidate system exists.
- **8. New Phase 38 route?** [0] No new route.

### BC-06 · Plastic number ρ

- **1. Existing representations** Real root of x^3=x+1 (smallest Pisot number); Padovan/Perrin sequences (rho^n is exponentially close to an integer combination of Padovan numbers); rho=(1+rho)^{1/3}.
- **2. Compatible normality templates** None known.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Pisot structure gives an exact Padovan (Bertrand-Parry) numeration, the cubic analogue of BC-04's Zeckendorf system; no theorem about it is recorded.
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** Proposed, not proved: a Padovan-Ostrowski analogue of CC-07 for the binary doubling orbit.
- **7. Weakest unresolved proof obligation** State and prove the Padovan analogue of CC-07 (positive lower density of bounded-index returns of 2^n); the Pisot property supplies exponential closeness but no digit statement.
- **8. New Phase 38 route?** [P] Proposal only (flagged Open): Padovan-numeration reduction; nothing proved here.

### BC-07 · √2 + √3

- **1. Existing representations** Primitive element of Q(sqrt2,sqrt3), root of x^4-10x^2+1; (sqrt2+sqrt3)^{-1}=sqrt3-sqrt2; (sqrt2+sqrt3)^2=5+2sqrt6.
- **2. Compatible normality templates** None known. Not covered by the quadratic-field equivalence of GF-58 (degree 4).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Squaring links it exactly to sqrt6, but squaring is nonlinear and transfers no normality (BA-08 is the additive analogue); BBCP lower bound only N^{1/4} ones.
- **5. Provably impossible representation classes** Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** None beyond GF-62 digit-count bounds for algebraic images.
- **7. Weakest unresolved proof obligation** Any D+<1 or simple-normality statement; first a numeration system for Q(sqrt2,sqrt3) with a doubling-orbit density criterion.
- **8. New Phase 38 route?** [0] No new route.

### BC-08 · π

- **1. Existing representations** EA-04 BBP (hex), EA-05 Bellard, EA-08 Ramanujan 1/pi (support {2,3,11}), EA-13 Dalzell integral, EA-44 Machin/CC-12 arctangent kernels; Gauss/Machin Gaussian-integer decompositions (the only two-term arctan(1/a),arctan(1/b) relations with a<=60, b<=240, |c|<=8 are the four classical ones; verified).
- **2. Compatible normality templates** SY-08: explicit hex ray decomposition of pi in which every finite collection of components is jointly uniform. Bailey-Crandall: base-16 normality of pi follows from Hypothesis A (Conditional, not a theorem).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** BBP prefix denominators: primes p in (4n+3,8n+1], p=1,5 mod 8 divide den (CC-08, re-verified for shifts 20/40/60) with rate 3/2 (SY-21); Bellard rate 1; arctangent identities with large poles drive the rate to 0 (SY-22); for any rational BBP–Bellard mixture whose BBP weight is a p-unit and whose Bellard weight is p-integral, BBP-only top-band poles survive at p (with finitely many exceptions for any fixed nonzero BBP weight, e.g., shift 20 and prime 37 where a specific rational combination cancels the pole; verified in Prop. P4 of this note).
- **5. Provably impossible representation classes** Radix-primary insertion ratio >= 8 (mu(pi)<=7.1032, BA-36); rational orbits with polynomial denominators on a fixed schedule (BA-01); finite functional constructions from lacunary rays (BA-11); common prime-band translations preserve crossings (BA-65, BA-55); BBP–Bellard mixtures with fixed nonzero BBP weight cannot remove all but finitely many eligible BBP-only top-band primes (Prop. P4).
- **6. Best available transfer route** SY-08 ray decomposition; passage to the full constant needs a uniform absolute-tail estimate (SY-08 scope).
- **7. Weakest unresolved proof obligation** A uniform tail estimate across the hex ray collection, equivalently control of carries/crossings between scales (Bailey-Crandall Hypothesis A; BA-65).
- **8. New Phase 38 route?** [S] Controlled decomposition pi=y_m+z_m: 0<z_m<(16/15)r_{m+1}16^{-m-1} with r_k=8(120k^2+151k+47)/prod(8k+j) decreasing (polynomial certificate); y_n alone decides 150/150 hex digits with smallest carry margin 0.019 hex units, cleanly separating digit extraction from normality. No gain from mixing identities.

### BC-09 · ln 2

- **1. Existing representations** EA-01 Mercator, EA-14 Alladi-Robinson integrals, EA-41/42/43 contracting kernels, atanh forms; common integer atanh basis with ln3, ln5, ln7 (Machin logarithm lattice, verified: ln2 = 144 atanh(1/251)+54 atanh(1/449)-38 atanh(1/4801)+62 atanh(1/8749)).
- **2. Compatible normality templates** SY-08 binary ray decomposition (finite collections jointly uniform) and normal components summing to any positive rational.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Optimal finite dyadic log-identity denominator rate 1/2 (BA-03), adaptive 5/12 obstruction (BA-04), contracting kernels with clearing rate < 0.461 (GF-60), fourth clock (GF-194), joint-BBP top-band prime survival (BA-20).
- **5. Provably impossible representation classes** Radix-primary insertion ratio >= 4 (mu(ln2)<=3.574554, BA-36); top-band survival alone cannot force D+<1 (BA-20); O(log N) resets (BA-26); rational-orbit models (BA-01).
- **6. Best available transfer route** GF-194: D-(ln2;2)<1 iff a fixed dyadic Taylor mean deficit and limsup C01(N)/N>0; prime-centered Hankel determinants (GF-50).
- **7. Weakest unresolved proof obligation** Positive intrinsic entropy / D+<1: couple top-band prime survival with lower-band congruences (BA-20 bypass). Owned by Tracks B/C.
- **8. New Phase 38 route?** [T] Owned by Tracks B/C (W1-BC-*); this scan contributes only the shared Machin lattice joining BC-09, BC-10, BC-11.

### BC-10 · ln 3

- **1. Existing representations** ln3 = 2 atanh(1/2) = sum_{k>=0} 1/((2k+1)4^k) (verified); ln3 = ln2 + 2 atanh(1/5); ln3 = 228 atanh(1/251)+86 atanh(1/449)-60 atanh(1/4801)+98 atanh(1/8749) (verified).
- **2. Compatible normality templates** None recorded; no SY-08-type ray decomposition for ln3.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Dyadic Taylor-shift rational models (BF-23 toolkit); all-prime survival regime: every odd prime in ((2K-1)/3, 2K-1] divides the reduced prefix denominator (K<=80, verified) so no prime cancels.
- **5. Provably impossible representation classes** ln3/ln2 is irrational, so no rational-affine transfer from BC-09; radix-primary ratios above mu bounds (no mu bound recorded for ln3 beyond Baker-type); algebraic functions (Lindemann).
- **6. Best available transfer route** Port the ln2 machinery (window-denominator cap BA-07, kernel/Hankel tools GF-50/GF-60) to the base-4 series sum 1/((2k+1)4^k), whose rays are binary-friendly (2 bits per term).
- **7. Weakest unresolved proof obligation** Any D+<1 or simple-normality statement for ln3; first a GF-35/GF-47-type prime-band law for sum 1/((2k+1)4^k).
- **8. New Phase 38 route?** [N] New exact route material: ln3 is a dyadic Taylor-type series with odd denominators, entering the ln2 toolkit with no transfer needed; the 4-dimensional atanh lattice shows ln2, ln3, ln5, ln7 share one integer basis (all verified).

### BC-11 · ln 10

- **1. Existing representations** ln10 = 3ln2 + 2 atanh(1/9) = 2ln3 + sum_{n>=1} 1/(n*10^n) (verified); ln10 = ln2+ln5 in the Machin lattice.
- **2. Compatible normality templates** None recorded.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** The radix-10 piece ln(10/9)=sum 1/(n 10^n) is the Mercator-type series of EA-01 in radix 10 (all-prime survival, same regime as ln2).
- **5. Provably impossible representation classes** Sums of normal numbers can be nonnormal (BA-08), so normality of ln(10/9) does not transfer to ln10 = ln(10/9)+2ln3; no mu bound recorded; algebraic functions (Lindemann).
- **6. Best available transfer route** Radix-10 Taylor-shift model for ln(10/9) combined with a theorem for ln3 (BC-10).
- **7. Weakest unresolved proof obligation** Decouple ln3 from ln(10/9) in radix 10: a theorem for BC-10, or joint uniformity of the pair (ln3, ln(10/9)).
- **8. New Phase 38 route?** [N] ln10-2ln3 = sum 1/(n 10^n) (verified) isolates the exactly radix-10-friendly part of BC-11 and ties the row to BC-10; no status change.

### BC-12 · π²

- **1. Existing representations** EA-06 BBP base-64 series (verified); pi^2 = 18 sum 1/(n^2 C(2n,n)) (verified); pi^2 = 12 Li2(1/2) + 6 (ln2)^2 (verified, enclosure); pi^2 = 6 zeta(2).
- **2. Compatible normality templates** None recorded for pi^2 (SY-08 is for pi and ln2).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** EA-06 has five base-64 rays with squared denominators (6k+j)^2: top-band primes have pole order exactly 2 (K=30, verified), a stronger protection than pi's order 1.
- **5. Provably impossible representation classes** Radix-primary insertion ratio >= 6 (mu(pi^2)<=5.095412, BA-36); polylogarithmic generating functions are outside every globally bounded class (A4.2); rational-affine transfer from BC-08 is impossible (pi^2 is a square).
- **6. Best available transfer route** SY-08-style joint ray decomposition of EA-06's five base-64 rays.
- **7. Weakest unresolved proof obligation** Joint uniformity of the five base-64 rays plus a uniform absolute-tail estimate (the pi^2 analogue of SY-08's open step).
- **8. New Phase 38 route?** [N] Exact split pi^2 = 12 Li2(1/2) + 6 (ln2)^2 (verified): BC-12 is a dyadic Taylor series (double poles) plus the square of BC-09, linking the row to the ln2 toolkit via a non-affine step; no status change.

### BC-13 · arctan(1/2)

- **1. Existing representations** Gregory series (EA-03); arctan(1/2)=pi/4-arctan(1/3)=arctan(1/3)+arctan(1/7) (verified); 2i*arctan(1/2)=log((3+4i)/5) from (2+i)^2=3+4i (verified).
- **2. Compatible normality templates** Base-16 BBP-type series by grouping Taylor terms in pairs (benchmark note); CC-12 gives exponentially accurate shifted models with denominator rate 2/3.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** CC-12 (a,c)=(1,1): reduced-denominator rate 2/3 for the binary models; Gaussian-integer relations (S1) show the only integer relations of the Machin window are the four classical ones.
- **5. Provably impossible representation classes** Transcendence is automatic (Lindemann) so it cannot equal an algebraic number; radix-primary insertion ratio bounded by mu(pi)-type measures; no rational-affine transfer from BC-08 (the relation to pi involves arctan(1/3)).
- **6. Best available transfer route** Binary arctangent models CC-12 and the base-16 BBP-type grouping.
- **7. Weakest unresolved proof obligation** Jointly uniform components for the base-16 grouping (an SY-08 analogue for arctan(1/2)) and a tail estimate.
- **8. New Phase 38 route?** [S] Gaussian-rational logarithm viewpoint (arg(3+4i)=2arctan(1/2)) places BC-13 in the BF-23/BF-24 boundary; the Machin window verifies it relates to pi only through arctan(1/3) and arctan(1/7).

### BC-14 · Gelfond's constant e^π

- **1. Existing representations** e^pi = exp(pi) = (-1)^{-i} = i^{-2i}; modular link q=e^{-pi}: theta_3(e^{-pi}) = pi^{1/4}/Gamma(3/4).
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** None found: no series of e^pi with rational terms and a radix-friendly geometry is known, so the inverse-representation viewpoint has nothing to rationalize.
- **5. Provably impossible representation classes** Algebraic dependence with BC-08 or BC-19 (Nesterenko 1996: pi, e^pi, Gamma(1/4) algebraically independent), hence no polynomial transfer among BC-08, BC-14, BC-19; algebraic values (Gelfond).
- **6. Best available transfer route** None available.
- **7. Weakest unresolved proof obligation** Exhibit any rational-term expansion of e^pi with controlled denominators; none is known.
- **8. New Phase 38 route?** [0] No new route; the scan confirms the row is blocked at the representation stage, not the cancellation stage.

### BC-15 · Gelfond–Schneider constant 2^√2

- **1. Existing representations** 2^sqrt2 = exp(sqrt2 ln2); satisfies x^{sqrt2}=4 exactly; Gelfond-Schneider.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** None found: no rational-term radix-friendly series.
- **5. Provably impossible representation classes** Algebraic values (Gelfond-Schneider); any series with rational terms and bounded insertion ratio >1 (Ridout does not apply: the number is not an S-unit limit).
- **6. Best available transfer route** None available.
- **7. Weakest unresolved proof obligation** Exhibit any rational-term expansion with controlled denominators; none is known.
- **8. New Phase 38 route?** [0] No new route.

### BC-16 · e

- **1. Existing representations** EA-02 factorial series; EA-28 Euler CF [2;1,2,1,1,4,...] (bracketing verified); e=cosh1+sinh1 = sum (2k+2)/(2k+1)!.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Periodic Euler denominator residues mod odd M and 2^a (GF-173, GF-183); factorial-prefix band law p^m e_K = (-1)^m e_{K-mp}/m! mod p (GF-47); p=79 first odd prime with a root mod p and none mod p^2 (GF-194); Taylor numerator survival: gcd(A_n,n!)<2^42 for n<=1200, so numerator-denominator cancellation is negligible (verified).
- **5. Provably impossible representation classes** Radix-primary insertion ratio > 2 (mu(e)=2, BA-36); positive finite subsets of sum 1/n! with a term of index >= 3 never have a dyadic sum (SY-15; verified to index 20); residue-ambiguity barriers BA-56, BA-61, BA-64; D-finite denominators k! (A4.2).
- **6. Best available transfer route** GF-183: |e-a/(m b^n)| > 1/(3m^2 b^{2n}) for 1<=m<=b^n in every radix b divisible by 2, 3 or 5; paired factorial power-radix schedules (b^r,b^s), s>=2r.
- **7. Weakest unresolved proof obligation** Single prescribed-radix factorial residue escape: show the actual least residues leave the anchored zero interval infinitely often (BA-64 bypass).
- **8. New Phase 38 route?** [S] Finite certificates: convergent denominators q_k=m b^n with m<=b^n occur only for k<=5 (b in {2,3,5,6,10}, k<400); Taylor-numerator cancellation negligible; SY-15 dyadic obstruction re-certified to index 20.

### BC-17 · 1/e

- **1. Existing representations** sum (-1)^k/k! = D_n/n! (derangement numbers); pair series 1/e = sum_{m>=1} 2m/(2m+1)! from 1/n!-1/(n+1)!=n/(n+1)! (verified); GF-149 complexity input.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Pair identity: the alternating pair (p,p+1) has NO pole at p (v_p=0 for odd primes p<=97) whereas the positive pair keeps v_p=-1: the only cancellation mechanism the alternating series has and e lacks; exhaustive search to index 20 finds exactly 8 dyadic subsets, all containing {3,4} (-1/3!+1/4! = -1/8; S_4=3/8).
- **5. Provably impossible representation classes** Dyadic finite groups beyond index 4 (finite certificate to 20; no proof for all N); same residue barriers as e (BA-56, BA-61, BA-64); radix-primary insertion ratio > 2 (mu(1/e)=2).
- **6. Best available transfer route** GF-183 for 1/e in radices divisible by a prime in {2,5,7,11,13}; GF-149 subword-complexity ratio >= 4/3 in every radix.
- **7. Weakest unresolved proof obligation** Prove that simultaneous cancellation of all top-shell poles is impossible beyond index 4 for every N (the certificate stops at 20), then the same single-radix residue-escape problem as BC-16.
- **8. New Phase 38 route?** [N] New exact classification: signed factorial groups for 1/e are exactly one primitive dyadic group {3,4} up to index 20 (radix 6: max indices 3,4,6; radix 10: 4,5), against none for e (SY-15); the one-prime pair cancellation is explained by the pair identity.

### BC-18 · e²

- **1. Existing representations** e^2 = sum 2^k/k!; Hurwitz CF [7;2,1,1,3,18,5,1,1,6,30,8,1,1,9,42,11,1,1,12,54,...] (first 21 quotients verified from a rigorous enclosure).
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** mu(e^2)=2 from explicit integral linear forms and paired factorial mixed-digit growth (GF-183). Structural fact (verified): v_2(2^k/k!)=s_2(k)>=1, so base-2 prefix denominators are odd, unlike e.
- **5. Provably impossible representation classes** Rational-affine transfer from BC-16 is impossible (e^2=e*e); radix-primary ratio >2 (mu=2, BA-36); D-finite non-bounded denominators.
- **6. Best available transfer route** GF-183 paired factorial schedules; limsup subword complexity >= 4/3 (GF-149-type input).
- **7. Weakest unresolved proof obligation** A single-radix factorial residue escape for sum 2^k/k! in base 2, where the dyadic part of the denominator vanishes (open; no analogue of GF-173's periodic Euler residues is recorded for this series).
- **8. New Phase 38 route?** [S] Records that base-2 prefixes of e^2 have odd denominators (purely periodic binary expansions of the prefixes), a regime distinct from e; no theorem.

### BC-19 · Γ(1/4)

- **1. Existing representations** Gamma(1/4)=int t^{-3/4}e^{-t}dt; Gamma(1/4)^2=(2pi)^{3/2}/AGM(1,sqrt2); Gamma(1/4)Gamma(3/4)=pi sqrt2.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** None found: AGM/theta representations have irrational terms; no rational-term radix-friendly series is known.
- **5. Provably impossible representation classes** Polynomial relations with pi or e^pi (Chudnovsky 1976, Nesterenko 1996 independence); algebraic values.
- **6. Best available transfer route** None available.
- **7. Weakest unresolved proof obligation** Exhibit any rational-term expansion with controlled denominators; none is known.
- **8. New Phase 38 route?** [0] No new route.

### BC-20 · Γ(1/3)

- **1. Existing representations** Gamma(1/3)=int t^{-2/3}e^{-t}dt; Gamma(1/3)Gamma(2/3)=2pi/sqrt3.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** None found (same obstruction as BC-19).
- **5. Provably impossible representation classes** Polynomial relations with pi or e^{pi sqrt3} (Nesterenko 1996 independence of pi, e^{pi sqrt3}, Gamma(1/3)); algebraic values; relation to BC-19 or BC-08 other than through the reflection formula Gamma(1/3)Gamma(2/3)=2pi/sqrt3, which only moves the question to Gamma(2/3).
- **6. Best available transfer route** None available.
- **7. Weakest unresolved proof obligation** Exhibit any rational-term expansion with controlled denominators; none is known.
- **8. New Phase 38 route?** [0] No new route.

### BC-21 · Continued-fraction constant [0; 1, 2, 3, …]

- **1. Existing representations** [0;1,2,3,...]=I_1(2)/I_0(2) (verified to 40 partial quotients); q_{n+1}=(n+1)q_n+q_{n-1}; Bessel sums sum 1/(k!(k+nu)!).
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Convergent denominators satisfy a recurrence with partial quotients n, periodic modulo every M: the same mechanism as Euler's periodic residues for e; finite check: q_k=m b^n with m<=b^n only for k<=5 (b=2,3,5,6,10; k<400).
- **5. Provably impossible representation classes** Radix-primary insertion ratio > 2 (mu=2, GF-28); bounded-partial-quotient barrier BA-17 does not apply (a_n unbounded).
- **6. Best available transfer route** GF-28 mu=2 window-denominator and K_2 barriers; candidate transfer of the GF-183 restricted-denominator argument (periodic residues).
- **7. Weakest unresolved proof obligation** Prove the restricted-denominator bound |x-a/(m b^n)|>c/(m^2 b^{2n}) for x=[0;1,2,3,...] (GF-183's mechanism needs an analogue of Euler's triple antiperiodicity; not recorded).
- **8. New Phase 38 route?** [P] Proposal with exact support: the periodic-residue structure of (q_n mod M) is the same as for e; the finite certificate supports it; no theorem.

### BC-22 · Apéry's constant ζ(3)

- **1. Existing representations** EA-07 Markov-Apery series; EA-31 Apery approximants as diagonal coefficients; zeta(3)=(5/2) sum (-1)^{n+1}/(n^3 C(2n,n)) (verified); zeta(3)=sum 1/n^3.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** 2-adic stabilized Apery shell tree v_2(F(v)-F(u))=3d-1-j (GF-194), all-precision mod-2^t step laws (GF-184), exact binary denominator depth (GF-175), density-one denominator rate 4 (GF-146); cubic prime powers p^3||den (GF-28).
- **5. Provably impossible representation classes** Prime-erasure translations (GF-184); non-PD kernel (BA-29), Frobenius quiet bands (BA-43), differential-algebra obstruction (BA-11); transcendence is open, so zeta(3) cannot be pruned as algebraic.
- **6. Best available transfer route** GF-175 exact return valuations and GF-184 quadratic excursion equivalence.
- **7. Weakest unresolved proof obligation** Intrinsic binary digit distribution: control of normalized prefix numerators beyond valuation data; no D+<1 route.
- **8. New Phase 38 route?** [0] No new route; zeta(3) is one of exactly six roster constants whose transcendence is open, hence not excluded by Prop. P1.

### BC-23 · L(1, χ_4) = π/4

- **1. Existing representations** Gregory-Leibniz sum (-1)^k/(2k+1)=pi/4; Machin; in base 2 the digits of pi shifted by two places.
- **2. Compatible normality templates** Every normality statement for BC-08 transfers (Wall: multiplication by 1/4 preserves normality).
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Identical to BC-08 (rational multiple).
- **5. Provably impossible representation classes** Ruled out as representations of an algebraic number (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.
- **6. Best available transfer route** Transfer from BC-08 for normality; D+ does not transfer (DS-03, DS-10).
- **7. Weakest unresolved proof obligation** BC-08's open step (uniform tail estimate for the BBP rays).
- **8. New Phase 38 route?** [R] Exact reduction to BC-08 for normality (already in the benchmark note).

### BC-24 · L(1, χ_{−3}) = π/(3√3)

- **1. Existing representations** L(1,chi_{-3}) = pi/(3sqrt3) = (2/3) sum_{k>=0} (-1)^k/((2k+1)3^k) (verified): an arctangent of the algebraic number 1/sqrt3.
- **2. Compatible normality templates** None recorded.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Rational-term series with geometric ratio 1/3: radix-3-friendly Taylor-type series (all-prime survival, K<=60 verified for the non-alternating twin BC-26).
- **5. Provably impossible representation classes** Rational-affine transfer from BC-08 is impossible: pi/(3sqrt3) is pi times an algebraic irrational (it is not a rational multiple of pi); algebraic values (Lindemann).
- **6. Best available transfer route** Base-3 Taylor-shift/BBP-ray analysis of F(x)=atanh(sqrt x)/sqrt x type series at x=-1/3; BC-24 and BC-26 are the values at x=-1/3 and x=+1/3 of one D-finite function (BA-11 does not apply to single-point identities).
- **7. Weakest unresolved proof obligation** A joint uniformity theorem for the base-3 rays of sum (+-1)^k/((2k+1)3^k) and a uniform tail estimate.
- **8. New Phase 38 route?** [N] New exact route material: BC-24 and BC-26 are twin evaluations (x=-1/3, +1/3) of (2/3) sum x^k/(2k+1) (verified); this places both in the dyadic/Taylor toolkit with radix 3.

### BC-25 · L(1, χ_8) = ln(1 + √2)/√2

- **1. Existing representations** L(1,chi_8)=ln(1+sqrt2)/sqrt2=(1/2) sum_{k>=0} 1/((2k+1)2^k) (verified); ln(1+sqrt2)=atanh(1/sqrt2).
- **2. Compatible normality templates** None recorded.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Dyadic Taylor-type series with odd denominators and ratio 1/2 per term (same family as ln2's Mercator series); every odd prime in ((2K-1)/3,2K-1] survives in the prefix denominator (K<=60, verified), so there is no prime cancellation.
- **5. Provably impossible representation classes** Algebraic values (Lindemann: logarithm of the algebraic unit 1+sqrt2); no rational-affine link to BC-09 (ln(1+sqrt2) and ln2 are independent as far as proved).
- **6. Best available transfer route** BF-23/BF-24 toolkit for the binary series (BA-07 window cap, EA-41-type kernels), unreduced denominator rate 2 against ln2's 1.
- **7. Weakest unresolved proof obligation** Any distribution statement: a prime-band law and kernel acceleration for sum 1/((2k+1)2^k); none recorded.
- **8. New Phase 38 route?** [N] New exact route material: BC-25 is a rational-term binary series of the same type as ln2, previously absent from the family map (verified identity); no status change.

### BC-26 · L(1, χ_{12}) = ln(2 + √3)/√3

- **1. Existing representations** L(1,chi_{12})=ln(2+sqrt3)/sqrt3=(2/3) sum_{k>=0} 1/((2k+1)3^k) (verified); ln(2+sqrt3)=2 atanh(1/sqrt3).
- **2. Compatible normality templates** None recorded.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Radix-3 Taylor-type series, all-prime survival (K<=60 verified); the non-alternating twin of BC-24.
- **5. Provably impossible representation classes** Algebraic values (Lindemann); no rational-affine link to BC-09/BC-10.
- **6. Best available transfer route** Same base-3 toolkit as BC-24 (twin evaluation).
- **7. Weakest unresolved proof obligation** Same as BC-24: joint base-3 ray uniformity and tail estimate.
- **8. New Phase 38 route?** [N] Twin of BC-24: see BC-24.

### BC-27 · Euler's product E_2

- **1. Existing representations** Euler product E_2=prod(1-2^-k); pentagonal series 1+sum(-1)^k(2^{-k(3k-1)/2}+2^{-k(3k+1)/2}) (verified by enclosure overlap); Nesterenko: transcendental.
- **2. Compatible normality templates** None needed: already resolved (full normality disproved; simply normal; E_2 in K_2 with exact gap 1-D_N=sqrt(2/3)(log_2 N)/sqrt N+O(1/sqrt N), GF-03).
- **3. Compatible nonnormality / classification templates** GF-01/GF-02 transfer from a lacunary 0-1 support (pentagonal exponents are quadratic); K_b membership by words 0^L and 1^L of frequency 1/2 (GF-03; Lean-supported paper proof).
- **4. Rationalization / cancellation mechanisms** Not needed for classification; the series has quadratic-support exponents so no denominator exists (the binary expansion is the support itself, with carries between adjacent pentagonal terms controlled by GF-03).
- **5. Provably impossible representation classes** A normality template: none can exist, since E_2 is already proved not 2-normal (word 00 has frequency 1/2).
- **6. Best available transfer route** Closed: the pentagonal support is the nonnormality template for E_2, E_2^3, E_2^4 and the theta rows.
- **7. Weakest unresolved proof obligation** None for the benchmark question; only the existing Lean-supported paper proof's labelling.
- **8. New Phase 38 route?** [0] No new route; calibration row for the 'resolved nonnormal' regime (the inverse-representation campaign cannot reduce its status).

### BC-28 · Euler's product E_3

- **1. Existing representations** E_3=prod(1-3^-k); pentagonal series in 1/3 (the same Euler identity with q=1/3, verified termwise in Fr); Nesterenko: transcendental.
- **2. Compatible normality templates** None needed: resolved (nonnormal in base 3 as a quadratic-support sparse number, not simply normal; GF-01, GF-02).
- **3. Compatible nonnormality / classification templates** Quadratic support of the pentagonal series in base 3 (digit 1 or 2 occurs only on a quadratic-density set; GF-01/GF-02).
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** Normality in base 3 is excluded; base-2 and other radices are not covered by the pentagonal template (radix-3 digit sparsity does not transfer to radix 2).
- **6. Best available transfer route** Closed in base 3 (K_3 membership); remains a calibration row.
- **7. Weakest unresolved proof obligation** Unregistered: multiplicatively independent radices (the benchmark records only base 3 for this row).
- **8. New Phase 38 route?** [0] No new route.

### BC-29 · Euler's square E_2²

- **1. Existing representations** E_2^2: coefficient of q^{12n+1} in eta(12 tau)^2; product of two pentagonal series.
- **2. Compatible normality templates** None needed for nonnormality (full normality disproved; E_2^2 in K_2 with an exact law). Simple normality and disjunctivity are open roster fields.
- **3. Compatible nonnormality / classification templates** GF-04/GF-12/GF-20/GF-27/GF-29/GF-37/GF-43/GF-53/GF-63/GF-74/GF-181/GF-187 (registry: theta-square structure, quadratic-form sparsity).
- **4. Rationalization / cancellation mechanisms** The square makes the support a sum set of two quadratic-exponent sets; the digit set is controlled by representation counts (GF-181, GF-187).
- **5. Provably impossible representation classes** Normality (E_2 is not 2-normal and squaring is nonlinear, but the roster records full nonnormality as proved).
- **6. Best available transfer route** Existing GF-181/GF-187 family; no further transfer from BC-27 (squaring is nonlinear: BA-08-type additive transfers do not apply).
- **7. Weakest unresolved proof obligation** The two open roster fields for E_2^2: simple normality and disjunctivity.
- **8. New Phase 38 route?** [0] No new route.

### BC-30 · Euler's cube E_2³

- **1. Existing representations** E_2^3=sum_{k>=0}(-1)^k(2k+1)2^{-k(k+1)/2} (Jacobi); coefficient of q^{8n+1} in eta^3.
- **2. Compatible normality templates** None needed: resolved (disjunctive, simply normal, in K_2; GF-04).
- **3. Compatible nonnormality / classification templates** Jacobi cube: triangular exponents k(k+1)/2 with signed weights 2k+1; GF-04 exact law 1-D_N=sqrt2(log_2 N)/sqrt N+O(1/sqrt N).
- **4. Rationalization / cancellation mechanisms** Triangular support with polynomial coefficients (2k+1): carries are controlled because 2k+1 < 2^{k(k+1)/2-(k-1)k/2}=2^k.
- **5. Provably impossible representation classes** Normality is excluded (resolved nonnormal); the example shows disjunctivity and simple normality do not prevent D_N->1.
- **6. Best available transfer route** Closed (GF-04 is the exact calibration of maximal nonnormality for a theta-type series).
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [0] No new route.

### BC-31 · Euler's fourth power E_2⁴

- **1. Existing representations** E_2^4: coefficient of q^{6n+1} in eta(6 tau)^4.
- **2. Compatible normality templates** None: all arithmetic-statistics fields are open in the roster (the barrier field records a proved barrier).
- **3. Compatible nonnormality / classification templates** GF-06/GF-08/GF-17/GF-27/GF-53 (eta-product sparsity and kernel density).
- **4. Rationalization / cancellation mechanisms** Sum set of four quadratic supports; coefficient size grows polynomially, carries remain local (GF-06, GF-53).
- **5. Provably impossible representation classes** Nothing established: full normality, simple normality, disjunctivity and discrepancy are open fields for this row.
- **6. Best available transfer route** GF-53 and the eta-product family.
- **7. Weakest unresolved proof obligation** Any nonnormality statement for E_2^4 (all roster fields open); the product of four pentagonal series has no recorded exact law.
- **8. New Phase 38 route?** [0] No new route.

### BC-32 · Partition constant P_2

- **1. Existing representations** P_2=1/E_2=sum p(n)2^{-n}; partition function generating series at 1/2.
- **2. Compatible normality templates** None: no normality template; the reciprocal of a sparse transcendental series is not a rational-affine image.
- **3. Compatible nonnormality / classification templates** GF-08, GF-17, GF-27, GF-38, GF-45, GF-55, GF-63 (partition-weight structure).
- **4. Rationalization / cancellation mechanisms** Coefficient growth p(n)~exp(pi sqrt(2n/3))/(4n sqrt3) makes 2^{-n}p(n) carry-free for n large only subexponentially (log of the term is -n ln2 + O(sqrt n)).
- **5. Provably impossible representation classes** Rational-affine transfer from BC-27 (a reciprocal, not an affine image); D-finite closure (P_2 is not D-finite; A4.2); polylogarithmic-type bounded denominators.
- **6. Best available transfer route** Partition-congruence structure (Ramanujan, Ono) gives 2-adic filtering of p(n) but not digit statistics.
- **7. Weakest unresolved proof obligation** Any statement about digits of P_2; open in every base.
- **8. New Phase 38 route?** [0] No new route.

### BC-33 · Jacobi theta value Θ_3(1/2)

- **1. Existing representations** Theta_3(1/2)=sum_{n in Z}2^{-n^2}=1+2sum 2^{-n^2}; Jacobi theta series; control constant.
- **2. Compatible normality templates** None needed: control; resolved nonnormal, not simply normal, K_2.
- **3. Compatible nonnormality / classification templates** GF-01/GF-02 (quadratic support, digit 1 at density 0); explicit 1+2*sum has a transcendence proof (Duverney-Nishioka-Nishioka-Shiokawa).
- **4. Rationalization / cancellation mechanisms** None needed: the series is the support.
- **5. Provably impossible representation classes** Normality (resolved nonnormal).
- **6. Best available transfer route** Closed (control).
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [0] No new route; control calibration.

### BC-34 · Squared theta value Θ_3(1/2)²

- **1. Existing representations** Theta_3(1/2)^2=1+4*L_{chi_4}(2) (=1+4sum chi_4(m)/(2^m-1); enclosure-verified overlap 2^-296); sum r_2(n)2^{-n}.
- **2. Compatible normality templates** None needed: control (resolved nonnormal, not simply normal, disjunctive).
- **3. Compatible nonnormality / classification templates** GF-05/GF-06/CC-46/CC-48: r_2 sum-of-squares representation; the identity BC-34 = 1+4*BC-40 (verified) is an exact affine identity, so every nonnormality statement transfers between BC-34 and BC-40.
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** Normality (resolved nonnormal).
- **6. Best available transfer route** Closed; exact affine identity with BC-40.
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [R] Exact reduction to BC-40 by an affine identity, rigorously enclosure-checked here (the registry already records the identity).

### BC-35 · Cubed theta value Θ_3(1/2)³

- **1. Existing representations** Theta_3(1/2)^3=sum r_3(n)2^{-n}.
- **2. Compatible normality templates** None known (r_3 weights grow like sqrt n times class numbers).
- **3. Compatible nonnormality / classification templates** GF-06/GF-08/GF-17/GF-43/GF-53 (cubic theta structure; Lean-supported structural results).
- **4. Rationalization / cancellation mechanisms** Coefficients r_3(n) are not polynomially bounded globally (class-number growth) so carries are not local like BC-33; GF-43/GF-53 handle the structured cases.
- **5. Provably impossible representation classes** Rational-affine transfer from BC-33 or BC-34 (cubes are nonlinear).
- **6. Best available transfer route** GF-43/GF-53 shell and kernel density arguments.
- **7. Weakest unresolved proof obligation** Simple normality / K_2 membership / exact discrepancy: open fields.
- **8. New Phase 38 route?** [0] No new route.

### BC-36 · Eisenstein value E_4(1/2)

- **1. Existing representations** E_4(1/2)=1+240sum sigma_3(n)2^{-n}; weight-4 Eisenstein series at q=1/2; sigma_3(n)=sum d^3 with Lambert form sum n^3/(2^n-1).
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** GF-08/GF-17 (the Eisenstein-series framework shared with BC-43).
- **4. Rationalization / cancellation mechanisms** Lambert form sum n^3/(2^n-1): the 2-adic/denominator structure is the same family as BC-37 and BC-43 (denominators 2^n-1).
- **5. Provably impossible representation classes** Algebraic transfer from BC-43 (E_4 and E_2 are algebraically independent over C(q) except through Ramanujan's relations; no digit transfer).
- **6. Best available transfer route** GF-08/GF-17 divisor-Lambert machinery.
- **7. Weakest unresolved proof obligation** Any digit statement for E_4(1/2): recorded open.
- **8. New Phase 38 route?** [0] No new route; BC-36, BC-43 and BC-37 share the denominator family {2^n-1} (verified for BC-43).

### BC-37 · Erdős–Borwein constant E

- **1. Existing representations** E=sum 1/(2^n-1)=sum tau(m)2^{-m} (Lambert); E=E_odd+E(4) (finite split verified); irrational (Erdos 1948).
- **2. Compatible normality templates** None: nonnormality/simple normality open; the comparison model gives p* in [0.49245029,0.49246086] (GF-28).
- **3. Compatible nonnormality / classification templates** None yet; disjunctivity is proved from D- = 0 (all words occur) and the roster records a strict upper bound D+ < 1.
- **4. Rationalization / cancellation mechanisms** Prefix denominators 2^n-1 are dominated by cyclotomic factors; primes p with ord_p(2)=d divide Phi_d(2); 'top-shell' cyclotomic prime survival (GF-35, GF-47, CC-20..CC-49).
- **5. Provably impossible representation classes** Fewer than sixteen columns in a single-window truncation, column subsets of size <= 4 and trigonometric certificates of degree <= 110 cannot certify f(1)<1/2 (CC-49 and GF-28; finite certificates only); transcendence is open, so E is not pruned as algebraic.
- **6. Best available transfer route** GF-41: conditional criterion halving the column threshold to 8 under shift invariance; GF-127/131/134/157 fixed-word theorems.
- **7. Weakest unresolved proof obligation** Simple nonnormality f(1)<1/2 (open; stated as a conditional criterion); the paper barrier statements.
- **8. New Phase 38 route?** [0] No new route from this scan; Prop. P1 shows E cannot be excluded as an algebraic function of a proved-transcendental roster constant, consistently with its open transcendence.

### BC-38 · Odd Erdős–Borwein constant E_odd

- **1. Existing representations** E_odd=sum_{n odd}1/(2^n-1)=2sum_{m>=1}1/(4^m-2) (termwise identity verified); E=E_odd+E(4).
- **2. Compatible normality templates** None: open fields.
- **3. Compatible nonnormality / classification templates** GF-07/GF-18/GF-36/GF-42/GF-52/GF-57/GF-64/GF-65/GF-69/GF-134/GF-157.
- **4. Rationalization / cancellation mechanisms** Odd-index sum removes the factor structure of even n; denominators 4^m-2=2(2^{2m-1}-1) keep the cyclotomic shell structure for primes with odd order of 2.
- **5. Provably impossible representation classes** Same finite-method barriers as BC-37 (restricted to its row); transcendence is open.
- **6. Best available transfer route** GF-134 all-stretch theorem for E and variants; GF-157.
- **7. Weakest unresolved proof obligation** Same open simple-nonnormality question; identification of how many columns suffice.
- **8. New Phase 38 route?** [0] No new route; the identity 1/(2^{2m-1}-1)=2/(4^m-2) (verified) restates the odd-index series in the Lambert base 4.

### BC-39 · Plus Erdős–Borwein constant E_+

- **1. Existing representations** E_+=sum 1/(2^n+1)=E-2E(4) (termwise identity 1/(2^n+1)=1/(2^n-1)-2/(4^n-1), verified for n<=119); sum of 1/(2^n+1).
- **2. Compatible normality templates** None: open fields.
- **3. Compatible nonnormality / classification templates** GF-28/GF-35/GF-36/GF-40/GF-42/GF-44/GF-47/GF-51/GF-52/GF-57/GF-58/GF-64/GF-65/GF-66/GF-69/GF-134/GF-157/GF-168/GF-176.
- **4. Rationalization / cancellation mechanisms** Denominators 2^n+1=Phi_{2d}-type (cyclotomic factors of odd index), complementary to BC-37; prime-shell law in GF-47.
- **5. Provably impossible representation classes** Same finite-method barriers as BC-37; the relation E_+=E-2E(4) is affine in two different constants, so it transfers no normality statement unless the joint behaviour of the pair is controlled (BA-08: sums of normal numbers need not be normal).
- **6. Best available transfer route** GF-168/GF-176 shift-invariant criteria.
- **7. Weakest unresolved proof obligation** Simple nonnormality f(1)<1/2: open.
- **8. New Phase 38 route?** [R] Exact relations E_+ = E - 2E(4) and E = E_odd + E(4) (verified) link BC-37/38/39 through two exact identities; no status transfer follows.

### BC-40 · Multiplicative Lambert series L_{χ_4}(2)

- **1. Existing representations** L_{chi_4}(2)=sum chi_4(m)/(2^m-1)=sum (r_2(n)/4)2^{-n}; BC-34=1+4*BC-40 (verified).
- **2. Compatible normality templates** None needed: control (resolved: nonnormal, not simply normal, disjunctive).
- **3. Compatible nonnormality / classification templates** CC-46, CC-48, GF-05, GF-12, GF-13, SY-24, GF-48, GF-56.
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** Normality (resolved nonnormal).
- **6. Best available transfer route** Closed (control).
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [R] Exact affine identity with BC-34 (verified); the row is the common source of two control statuses.

### BC-41 · Multiplicative Lambert series L_{χ_{−3}}(2)

- **1. Existing representations** L_{chi_{-3}}(2)=sum chi_{-3}(m)/(2^m-1)=sum (r_H(n)/6)2^{-n} with r_H the hexagonal representation count; resolved nonnormal.
- **2. Compatible normality templates** None needed: roster status resolved (nonnormal, not simply normal, disjunctive).
- **3. Compatible nonnormality / classification templates** CC-46, CC-48, GF-05, GF-12: the hexagonal-number/Lambert representation sum chi_{-3}(m)/(2^m-1)=sum (r_H(n)/6)2^{-n}, where the coefficient set is sparse in the binary digit supports.
- **4. Rationalization / cancellation mechanisms** None needed: the binary support of the representation-count series is the structure.
- **5. Provably impossible representation classes** Normality (resolved nonnormal); a normality template cannot exist for a row with a proved nonnormality statement.
- **6. Best available transfer route** Closed.
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [0] No new route.

### BC-42 · Reciprocal Fibonacci constant ψ

- **1. Existing representations** psi=sum 1/F_n=sum sqrt5 phi^{-n}/(1-(-phi^{-2})^n) (Lambert-type in the irrational base phi); irrational (Andre-Jeannin 1989).
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** None.
- **4. Rationalization / cancellation mechanisms** Irrational-base phi^2 misalignment blocks integer-radix Lambert transfer (GF-28); denominators F_n have Zeckendorf/cyclotomic structure but no integer-radix periodicity.
- **5. Provably impossible representation classes** Integer-radix Lambert transfer (GF-28 barrier); transcendence is open, so psi is not pruned.
- **6. Best available transfer route** Zeckendorf-radix analysis of the Lambert terms; nothing recorded.
- **7. Weakest unresolved proof obligation** No distributional result in any base; first, a radix-matched numeration (Zeckendorf) criterion like CC-07 applied to a Lambert series.
- **8. New Phase 38 route?** [P] Proposal only: analyse psi in the Zeckendorf numeration where phi^{-n} aligns, paralleling BC-04's CC-07; no theorem here.

### BC-43 · Divisor-sum Lambert value Σ σ(n) 2^{−n}

- **1. Existing representations** sum sigma(n)2^{-n}=sum n/(2^n-1)=(1-P(1/2))/24 (Lambert identity, enclosure-verified for N=300); Ramanujan P=E_2-Eisenstein.
- **2. Compatible normality templates** None.
- **3. Compatible nonnormality / classification templates** GF-08/GF-17 (Eisenstein framework).
- **4. Rationalization / cancellation mechanisms** Same 2^n-1 denominator family as BC-37 (n/(2^n-1) is the weighted Erdos-Borwein sum); quasi-modular relations (Ramanujan) tie P(1/2) to BC-36 via the differential system.
- **5. Provably impossible representation classes** Rational-affine transfer from BC-37 (a weighted variant, not an affine image); polylogarithmic generating functions (A4.2).
- **6. Best available transfer route** GF-08/GF-17 quasi-modular / Lambert machinery.
- **7. Weakest unresolved proof obligation** Any digit statement for the divisor-sum value; recorded open.
- **8. New Phase 38 route?** [0] No new route; exact Lambert identity verified here.

### BC-44 · Cahen's constant

- **1. Existing representations** Cahen C=sum(-1)^k/(s_k-1)=sum_{j even}1/s_j (Egyptian form, verified); CF=[0;1,1,1,D_1^2,D_2^2,...] with D_{k+1}=D_kD_{k-1}^2+D_{k-1} (verified; Davison-Shallit); mu(C)=3.
- **2. Compatible normality templates** None: all fields open.
- **3. Compatible nonnormality / classification templates** None for digits; Pierce/Engel/Mahler links give transcendence (Davison-Shallit, External input) but not digit information.
- **4. Rationalization / cancellation mechanisms** Doubly-exponential gaps: s_{k+1}~s_k^2, candidate Legendre-Fatou denominators {D_k, D_{k+1}+-D_k} (verified for k>=2; exceptions k<=5 documented); GF-183 restricted-denominator exponent-2 bound; GF-195/196 partial-quotient and run caps.
- **5. Provably impossible representation classes** Radix transfer (doubly-exponential carry-drift barrier, GF-28); lacunary Ridout class does not apply (the gap ratio is 2 but the denominators are Sylvester numbers, not S-units; BA-77 connection); Prop. P1 irrelevant (transcendental).
- **6. Best available transfer route** GF-183 restricted-denominator bound plus GF-195/GF-196 consecutive-partial-quotient control for digit statements in integer radices.
- **7. Weakest unresolved proof obligation** Exact binary expansion of C in terms of Sylvester blocks: a digit statement needs control of the mod-2 interaction of D_k^2 with 2-power denominators (no theorem).
- **8. New Phase 38 route?** [N] Exact CF structure and Egyptian form for Cahen's constant (verified for k<=14); mu=3 recovered from the CF; Legendre-Fatou candidate list recorded; supports GF-195/196 without changing the open status.

### BC-45 · Kempner–Fredholm number

- **1. Existing representations** Kempner-Fredholm sum 2^{-2^k}; binary digits 1 at positions 2^k (verified: prefix error < 2/q^2 for q=2^{2^k}).
- **2. Compatible normality templates** None needed: control (resolved nonnormal, not simply normal).
- **3. Compatible nonnormality / classification templates** GF-01/GF-02 transfer from the support {2^k}; K_2 with 1-D_N=O((log N)^2/N). The prefix 2^(2^k) has error < 2/q^2, i.e. insertion ratio 1: this is not a Ridout-gap number (badly approximable); transcendence is by Kempner/Mahler (External input).
- **4. Rationalization / cancellation mechanisms** None needed (the support is a density-zero set).
- **5. Provably impossible representation classes** Ruled out as a normality template (the digit 1 has frequency 0); Ridout does not give its transcendence (ratio 1, exponent 2).
- **6. Best available transfer route** Closed (control).
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [0] No new route; Ridout-type prefix error 2/q^2 (ratio 1) re-verified (S7).

### BC-46 · Liouville's constant

- **1. Existing representations** Liouville sum 10^{-k!}; prefix q=10^{j!} with error < 2q^{-(j+1)} (verified for j<=5).
- **2. Compatible normality templates** None needed: control (resolved nonnormal, not simply normal).
- **3. Compatible nonnormality / classification templates** Liouville numbers: unbounded irrationality exponent; GF-01/GF-02; K_10.
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** Ruled out as a normality template (digit 1 has density 0 in base 10); algebraic values (Liouville 1844: the prefix exponent j+1 is unbounded, so mu=infinity, outside the Roth range).
- **6. Best available transfer route** Closed (control).
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [0] No new route.

### BC-47 · Champernowne's constant

- **1. Existing representations** Champernowne 0.123456789101112...; concatenation of the integers (Champernowne 1933; Mahler 1937 transcendence).
- **2. Compatible normality templates** Normal in base 10 (External input; Champernowne); zero-normal digit distribution (D_N->0).
- **3. Compatible nonnormality / classification templates** None needed.
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** Normality in a base multiplicatively independent of 10 (base 2) is open in the roster; the representation is decimal-specific and has no binary form.
- **6. Best available transfer route** Closed in base 10; binary question open (no known route).
- **7. Weakest unresolved proof obligation** Normality in bases not powers of 10: open and not touched by the present scan.
- **8. New Phase 38 route?** [0] No new route.

### BC-48 · Copeland–Erdős constant

- **1. Existing representations** Copeland-Erdos 0.235711131719... (primes concatenated); prefixes carry no Ridout gap (zero runs after a cut short relative to prefix length: observed worst ratio 0.6% (check bound 4%) for L>=100 over the first 3000 primes, finite certificate).
- **2. Compatible normality templates** Normal in base 10 (External input; Copeland-Erdos 1946); D_N->0.
- **3. Compatible nonnormality / classification templates** None needed.
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** Ridout-gap method (no gap in the prefixes: quality 1+o(1)); normality in bases other than powers of 10: open; its transcendence is open, so not excluded by Prop. P1.
- **6. Best available transfer route** Closed in base 10; transcendence open.
- **7. Weakest unresolved proof obligation** Normality in base 2 (open); transcendence (open: a Roth/Ridout approach would need a rational-prefix gap that the data above rule out).
- **8. New Phase 38 route?** [S] Finite certificate: the prime-concatenation prefixes have zero-run/length ratio <= 4% beyond the first 100 digits; no Ridout-type transcendence route (heuristic evidence, not a theorem).

### BC-49 · Binary Stoneham constant α(2, 3)

- **1. Existing representations** Stoneham alpha(2,3)=sum 1/(3^j 2^{3^j}); prefix q_j=3^j 2^{3^j}, error <= 2/T_{j+1} < q_j^{-5/2} (verified for j=2..12): insertion ratio >= 3/2.
- **2. Compatible normality templates** None needed: control (proved normal in base 2, Stoneham/Bailey-Crandall; D_N->0; Lean baseline).
- **3. Compatible nonnormality / classification templates** None needed (Ridout-gap class with explicit ratio 3/2 gives transcendence; normality from the Stoneham theorem).
- **4. Rationalization / cancellation mechanisms** None needed.
- **5. Provably impossible representation classes** None: the row is a proved-normal control; its transcendence is Ridout.
- **6. Best available transfer route** Closed (control, Lean-verified baseline).
- **7. Weakest unresolved proof obligation** None.
- **8. New Phase 38 route?** [0] No new route; Ridout parameter verified.

### BC-50 · Stoneham product α(2, 3) α(2, 5)

- **1. Existing representations** alpha(2,3)*alpha(2,5) (product of Stoneham constants, insertion set {3^j + 5^k}); disjunctive; log-equidistributed with D-=0 and unconditional D+<=4/11+2.85e-10 (ST-32; separate kernel-verified 0.37048 bound ST-29; ST-35 gives D+<=4/11 iff an open plateau-residue limsup is <=4/11; repaired per R3-Sol F7).
- **2. Compatible normality templates** None for full normality; simple normality open.
- **3. Compatible nonnormality / classification templates** ST-06/ST-07/ST-14/ST-25/ST-27/ST-29/ST-32/ST-35 (the product theory; 4/11 is the fixed-depth shell barrier).
- **4. Rationalization / cancellation mechanisms** Isolated-sum gap geometry on {3^j + 5^k} (ST-07; note S7's finite scan checked {3^j}U{5^k}, not the product insertion set {3^j + 5^k}, per R3-Sol F7).
- **5. Provably impossible representation classes** Normality template of Stoneham type does not apply to the product (the two supports interleave); the 4/11 shell barrier (ST-32) blocks depth-bounded methods.
- **6. Best available transfer route** ST-32 unconditional D+<=4/11+2.85e-10 (ST-35 D+<=4/11 conditional on the open integral plateau residue bound).
- **7. Weakest unresolved proof obligation** Full normality, simple normality, and the ST-35 plateau-residue bound <=4/11 are open; the D+ < 1/2 digit-frequency lower bound 0.136 is the current record.
- **8. New Phase 38 route?** [S] Unconditional ST-32/ST-29 bounds preserved; S7's union-gap scan does not substitute for ST-07's {3^j + 5^k} product proof (repaired per R3-Sol F7).


## 9. Not claimed

- No normality, nonnormality, simple-normality, disjunctivity or discrepancy theorem for any unresolved constant; no registry, benchmark, atlas, README or site change; no change of any status; no constant added, removed or renumbered.
- No claim that γ (or any constant) is escaped from a barrier: "no escape found" is a negative search result, not a theorem.
- π: the decomposition certifies digit *extraction*; base-16 normality remains Conditional on Bailey–Crandall Hypothesis A.
- Finite certificates (hex carry margins, prime-band survival at shifts 20/40/60, signed-group search to N = 20, k ≤ 14 for Cahen, Sylvester sizes ≤ 16) say nothing beyond their ranges.
- Finite digit statistics are finite measurements only; the Copeland–Erdős prefix check is heuristic evidence, not a theorem.
- Proposals (BC-06, BC-21, BC-42) are labelled **Open**.
- Cross-model review is not independent human peer review. This note and its script were produced and cross-checked by one model; none of it has been reviewed by a human mathematician.

## 10. Replay

```
python3 -I -B scripts/phase38_classical_scan_sonnet.py            # 183 checks, exit 0
python3 -X utf8 -I -B scripts/phase38_classical_scan_sonnet.py --emit-matrix   # regenerates §8
```

The script needs only the Python 3.11+ standard library (`tomllib`), about 3 seconds, no network and no Hail run (no Lean or LaTeX content was changed).
