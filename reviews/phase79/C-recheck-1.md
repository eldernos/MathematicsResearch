# Phase 79 · Wave 3 · Package C recheck

**Pass. Zero critical or major findings remain.** At `4994c05e453d2c71371d5c6d30572fbbea8e509c` the repaired implications are proved as written. For each fixed base, normality of either member gives domination by δ times Haar for every orbit limit of the other, hence lower word frequencies at least δ·b⁻ᴸ and upper discrepancy at most 1 − δ. The shortened binary pair uses δ = 1 − α/log 2 for each fixed 0 < α < log 2. The normality premises and positive uncovered lower density for full binary remain open here.

I checked the [Wave 2 findings](C-review.md) against the [note](../../notes/phase79/Tails/README.md), [checker](../../notes/phase79/Tails/check_tails_transfer.py) and [reference](../../notes/phase79/Tails/expected_output.txt) in a clean checkout. This is an internal recheck. Cross-model review is not independent human peer review. I relied on the prior review for unchanged external citations and Lean declarations. No new kernel verification was performed.

## Proof obligations

- **C-1 and C-2 pass.** Proposition 1.2 separates the finite rational identity and private helper from the real limit and exceptional shift deductions. The latter follow by geometric domination and integrality from shift b + 1. The restriction proof still handles weight one separately. At intermediate weight, negligible boundary gives invariance and the bounded density argument forces Haar. The digit and isolated controls still preclude dropping the boundary condition from that general selection theorem.
- **C-3, Lemma 3.1 passes.** The extra centers are precisely the surviving sites from N − m + 1 through N. All m survive exactly when their overlapping windows cover only uncovered positive sites, equivalently one run contains [N − 2m + 1, N + m]. At (2,1,1) the run [1,2] misses site 0, so both counts vanish. At (10,122,2) the counts are 3 and 1, attaining the bound.
- **C-3, Theorem 3.2 passes.** Line 331 allows a wrap to stay inside a wide target. The decimal example crosses between the first and last cylinders in either direction. Line 367 minimizes on compact closures after projection, including the last cell. Conversely a subsequence realizing the liminf has a weakly convergent refinement. The open arc interior has the required Haar length even at the cut, so endpoint atoms cannot weaken the lower bound. Complements give the upper bound, with the full circle immediate. The finite grid argument then controls the interval supremum.
- **C-3, Proposition 3.4 and Remark 3.5 pass.** Both 1 and 1/log b exceed 1/b. Their minimum equals 1 − δ_b, including 1 at b = 2. Only the guaranteed subtraction is strictly negative. The carry-free example for b ≥ 3 defeats discrepancy alone. Proximity below b⁻ʳ requires r successive nonzero digits, of density (1 − 1/b)ʳ, excluding H1 together with H3 for positive δ.

  Every marginal limit lifts by compactness to an invariant joint limit by telescoping. Each closed tube has mass at least δ by the closed-set inequality. Its indicator converges pointwise to the diagonal indicator as the tolerance tends to zero, even without monotone tolerances. The diagonal is contained in its preimage and invariance makes their difference null. Thus the restriction is invariant. For diagonal mass q ≥ δ > 0, its normalized first projection is invariant and bounded above by Haar divided by q, hence Haar by Theorem 2.1 Step 4. The second projection agrees there, giving the claimed domination without H2.
- **C-4 passes.** In (4.4) nested flooring leaves nonnegative residues. At p = 5 the full block is 6 at exponent 10. Since α log₂ 5 < log 5 < 2, the retained length is 0 or 1. The omitted numerator is 6 or 2, proving a uniform difference of at least 2/1024 = 1/512 by paper proof. Multiplicity alone would fail at p = 3 with one retained bit. The summary and Theorem 4.2 bind α outside the converse implication. At α = 1 the floor is k₂(p) − 1. The shortened carry and density arguments remain distinct from the full-length case.
- **C-5 passes.** Square support gives weight one. The prime multiplicity estimate bounds the union from above, so the proof must allow Case 2b without asserting that it occurs. Counting the whole permitted B2 correction interval gives 5/N for the remaining fraction under that convention. The empty selector illustrates why realized support can differ. The grid error agrees with [Selection §3](../../notes/phase79/Selection/README.md). Nominal composite coverage and the logarithm split supply no non-cancellation premise.

## C-6 · Finite certificate

**Passed in the stated finite ranges.** Check 1 tests 693 identities and prime-base shifts only at X = 100 through n = b + 11. Check 2 covers 2,564 triples and explicitly tests the binary non-attainment case. Check 3 covers both directions through N = 300 on the listed cylinders. The nine ternary two-digit cylinders at m = 1 have width 2ε = 1/9 and are skipped. The count is asserted. The unused variable is gone and the synthetic shift satisfies 0 < 1/2000 < 1/900.

Check 4 tests the two possible p = 5 contributions and the cutoff-120 difference for α = 1/3, 1/2, 2/3. Orbit sums use primes through 379. Proximity uses margins 1–3 and prefix transfer uses 3 alone. Buffer counts are lower-endpoint diagnostics, with a separate certified bit at 77. Check 5 uses periodic controls. The decimal supremum bound is 9/10 − 1/90 = 8/9 as η decreases to zero, whereas the concrete excess loses 10⁻⁶. Check 6 includes binary in the comparison and limits the split and nominal composite coverage to 120. It computes no consecutive constant.

I streamed the LF Git blobs from the reviewed HEAD in memory, using the checker as stdin and comparing raw stdout to the reference. On Hail, Linux 7.0.0-43-generic x86_64, Python 3.14.4, both runs exited 0 with empty stderr and byte-identical output. No remote files were created. Both inputs were unchanged after replay.

| Command | Elapsed including SSH | Matched bytes |
| --- | ---: | ---: |
| `ssh -o BatchMode=yes hail 'cd /tmp && python3 -I -B -'` | 0.98 s | 4,204 |
| `ssh -o BatchMode=yes hail 'cd /tmp && python3 -I -B -O -'` | 1.02 s | 4,204 |

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Checker | 40,425 | `7ba2625830aa3b2a82ef560fc55e2d542c113d0636754c1af4a3cf7cbf9b314a` |
| Reference and each stdout | 4,204 | `2c657727afbf8b08f3929bbb6c476ba0847b9701c7b9c5a42ff16b4a348d60ea` |
