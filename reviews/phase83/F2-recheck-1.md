# Phase 83 · Wave 3 · F2 recheck 1

**PASS WITH MINOR NOTES.** All six [Wave 2 findings](F2-review.md) are resolved in substance. One scope clarification remains advisable in F2-83-5. Cross-model review is not independent human peer review.

Before editing I verified clean HEAD `35d810c3913df5d945d4c54dfc4d6655a5b9c95a` and tree `e2d98966e22ce43a2e50b44ce9450f3aa6323662`. Line numbers refer to the [repaired note](../../notes/phase83/Primes/README.md) at that revision. I compared the repairs with the original review, [checker](../../notes/phase83/Primes/check_prime_crt_dyadic_progression.py) and [reference output](../../notes/phase83/Primes/expected_output.txt).

## Dispositions

1. **F2-83-1 — PASS.** The pair claim covers nonsingletons, including large pools once their threshold exceeds one. In (1.3)–(1.6) one CRT choice controls terminal sets of size s up to r by leaving at most s − 1 errors after rotation. At the stated cutoff the squared denominator grows at least on the order of k^(A+4), against a numerator of order at most k². This defeats the proposed gap through that cutoff only. Small full pools must occur in the specified range. Arbitrary slot patterns, inter-phase cancellation and the eventual large-pool permanent remain outside the obstruction. The search counts O(p) vectors and O(rp) coordinate operations.
2. **F2-83-2 — PASS.** The right slot action gives left cosets σG_s. L174 allows simultaneous flips. Clearing D and reducing at a non-Mersenne member of any moved pair kills every other denominator, so undilated atoms are distinct within each orbit. The atom bound and diagonal give the two Parseval endpoints. CRT multiplies means over a full period only.
3. **F2-83-3 — PASS.** The completed-pool multiplier retains the elapsed bits from the pool end through both observations. Equation (2.6) now gives a congruence modulo one. The exact difference belongs to the unreduced remainder. Both draws must be in the same pool with the first index at least three for the active swap. The band and size restrictions give 1/(484 × 36) = 1/17424 in the contraction.
4. **F2-83-4 — PASS.** L298 includes equality at κ = 3 in 4 ≤ 2^(κ−1) < p. The surviving odd denominator gives initial distance above 2^(−2κ), hence a hit by step 2κ − 2. Summing individual defects requires no common hit. The block bound allows zero good pools and short windows. Empty and singleton pair factors are one. Persistence concerns the pair majorant only.
5. **F2-83-5 — PASS WITH MINOR NOTES.** L341 takes the outer width limit. L361 restricts the Bernoulli example to β ≤ 3 − log₂ 5. L374–380 reverses indices after summation, restoring the factor four. L399–406 requires sufficiently large cuts and positive windows, with no orbit coverage assumption. L448–454 fixes word width, averages modes within each class with mode-independent weights summing to at most one, then uses the diverging minimum class. This yields (2 + 4C_*)2^(−βL). Fatou, Markov and Borel–Cantelli control liminf energy and thus upper finite-state dimension only. L458 proves the forward implications and budgets exceptional shifts. L460 uses buffered arcs and complements for discrepancy. The example separates finite Weyl conclusions only.

   **Minor wording note.** L425 disclaims strictness for the actual kernels. L47 and L425 could replace “no implication holds in general” with “we establish neither direction for the prime kernels.” For unrestricted mode arrays the distinction is easy to see. Entries equal to one only at mode one have mean 2^(−L) yet fail fixed-band decay. Entries equal to one only above the fixed band pass that band yet have mean tending to one. Neither array establishes realizability by prime kernels.
6. **F2-83-6 — PASS.** Section 4 permits omission of the null natural ordering and distinguishes singleton modulus one from the phase e(32/5). The typical permutation law, increasing order, decimal BC-48 and Euler product BC-27 retain separate scopes. No benchmark change, unconditional strict dimension gain or normality transfer follows.

## Finite certificate

- Check 1 compares the lower pair endpoint with the upper floor from pi_lo. There are 16 nonsingleton tests among 18 pools, 373 prime cases and three separate local witnesses. Check 2 covers 51 orbits and 12 separated bounds, with class products 1/12 and 1/11520.
- Check 3 covers 48 × (38 + 37 + 36) = 5,328 immediate-predecessor identities for lags 1–3. Both coordinates overlap with hull widths below 10^(-15) in six comparisons. This establishes consistency only. The 1,944 swaps check raw equality and congruence. Denominator divisibility by 7429 excludes the half reset and the specific 29 × 31 grid on all 48 histories. Arbitrary control moduli remain outside the test.
- Check 4 covers 294 pair windows starting at 0, 5 and 11. Full-kernel defects use start zero at classes 5 and 6. The upper defect threshold 1 − sqrt2_lo/2 and lower exponential endpoint give a conservative cap at lengths (9, 13, 15) and (11, 15, 18). The persistence and escape comparisons are strict.
- Check 5 tests 90 tags and three six-point collision bounds. It evaluates midpoint sums by reducing powers modulo X^M + 1, checks period transitions, derives 1/48 from factorials including singleton 37 and checks the 20-digit prefix. Infinite limits remain paper deductions. Check 6 audits the AST and CR bytes. Optimization preserves the tests.

## Independent Hail replay

I sent the binary output of `git archive HEAD notes/phase83/Primes` through `ssh -o BatchMode=yes hail` to a private `mktemp -d /tmp/p83_F2_rec.XXXXXX` directory. I ran from the extracted package on x86_64 with Python 3.14.4. Archive and SSH exited zero. The EXIT trap removed the directory and a separate existence check confirmed cleanup.

| Command | Exit | stderr bytes | stdout bytes | cmp | Wall time |
| --- | ---: | ---: | ---: | ---: | ---: |
| `python3 -I -B check_prime_crt_dyadic_progression.py` | 0 | 0 | 1770 | 0 | 7.350 s |
| `python3 -I -B -O check_prime_crt_dyadic_progression.py` | 0 | 0 | 1770 | 0 | 7.448 s |

Each stdout matched the reference byte for byte, with eight LF lines, terminal LF and zero CR bytes. The checker, inputs and reference passed the post-run SHA-256 recheck.

| File | SHA-256 |
| --- | --- |
| Checker | `646009e54af669b29a1098d6b34a69233451038b4ad56e76ade901f9c5f57bce` |
| Inputs | `e9897aec8fe909d5bcda0039b689b9d4539b8747bc8be886d06cf4d92a7ef6cc` |
| Reference and each stdout | `fdd39944ee92982a3c4ecebad9caeaaf930645269aa2adfaccd17a9f76944dfd` |
