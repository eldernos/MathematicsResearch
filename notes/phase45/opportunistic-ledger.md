# Phase 45 opportunistic and protected wildcard ledger

Campaign VIII reserved two independent exploratory assignments. Wave III also produced results outside the initial search targets. Cross-provider AI review is not independent human peer review. Exact finite checks are finite certificates for their stated instances. [Assignment manifest](assignment-manifest.toml) · [Research ledger](research-ledger.md)

## W1-W1 · Markov cycles and Bernoulli endpoints

**W1-W1-Wildcard-Sol**, `gpt-6.2-sol`, xhigh, `b6b7b86`. For a rational stationary finite-state radix-b Markov law, suppose every positive cycle has product of its b·p edge multipliers at least one and an edge of probability p < 1. A finite Bellman certificate then gives a rational extreme discrepancy and rational extremizing endpoints. Explicit Markov constructions yield computable disjunctive reals of every exact order k ≥ 2 in every radix, with rational discrepancies including 15/56 for binary order two and 55/324 for ternary order two. The result is **Lean-supported paper proof** for GF-389. Lean verifies rational cycle values, policy value rationality, optimum uniqueness and the transfer from given extrema. [Markov proof](w1-wildcard-sol.md) · [Formal scope](formal-phase45.md)

For GF-390, rational binary Bernoulli zero-weight p in (1/2,1) gives a unique irrational maximizer of F(x)−x. A slope threshold 4p(1−p) produces its digits, and truncation after m decisions gives a rational discrepancy enclosure of width at most 2⁻ᵐ. Every extremizing interval has an irrational endpoint. GF-390 is a **Paper proof** with exact sampled checks. [Bernoulli proof and verifier](w1-wildcard-sol.md#3-binary-bernoulli-laws-and-the-failure-of-rational-endpoints)

R2 reviewed both results at `63700e7`. The repair `d7d83cb` clarified the cycle scope and made bounded checks survive optimized Python. [R2 review](r2-review-ofghjw1-sonnet.md)

## W1-W2 · Exact descriptive and effective complexity

**W1-W2-Wildcard-Sonnet**, `claude-sonnet-5-5`, high, `c59a8ad`. In binary digit space the classes {D⁺ < 1} and {D⁻ > 0} are Σ⁰₂-complete under continuous reductions, and K₂ = {D_N → 1} is Π⁰₃-complete. Every strict threshold {D⁺ < c} with 0 < c ≤ 1 is Σ⁰₂-hard. The reductions admit computable outputs that are never eventually constant. [Borel proofs](w1-wildcard-sonnet.md)

On the promise of total binary-output programs the strict-gap predicates are Σ⁰₂-complete and K₂ is Π⁰₃-complete, with no Σ⁰₃ separator. There is no uniform limit computation of D⁺ even on {2/3,1}, or of D⁻ on {0,2/3}. These are **Paper proofs**, GF-391 and GF-392. The finite verifier checks block and threshold arithmetic. R5 (`982b6ba`) identified endpoint and promise-scope repairs, closed by `a3d6c3e`. [Effective proofs](w1-wildcard-sonnet.md) · [R5 review](r5-review-abc-w2-sol.md)

## Discoveries during the Wave III escalation

- **Uniform components in new observation radices (GF-365).** Incomplete multiplicative cycles produce power-saving discrepancy and positive lower frequencies for every word, including for α(3,5) in base six and α(2,3) in every radix 5·2ᵖ with p ≥ 2. [Stoneham window theorem](w3-escalation-named-targets-sol.md#1-effective-uniform-components-in-cross-radix-stoneham-orbits)
- **Ternary reproduction and two-pair criterion (GF-364).** The binary Stoneham number's actual ternary digits agree with stitched rational orbits off a density-zero set. Two lower pair frequencies characterize strict upper discrepancy. Their positivity remains open. [Reproduction theorem](w3-escalation-named-targets-sol.md#2-ternary-digits-of-the-binary-stoneham-number)
- **Full-support algebraic independence (GF-368).** Computable signs can match the all-minus-one factorial sum off a fixed sparse set and yield algebraically independent sums with Liouville differences. The literal fixed-sign problem retains its open status. [Factorial construction](w3-escalation-named-targets-sol.md#32-computable-transcendental-examples)
- **Exact prime-radix degree family (GF-380).** For odd prime radix p and degree ps with s ≥ 1 and s+1 dividing p−1, irrational-leading polynomial phases have exact order ps+(ps+1)/(s+1)−1. The degree-p case gives (3p−1)/2. [Prime phase theorem](w3-escalation-named-targets-sol.md#4-an-exact-order-family-for-polynomial-phase-digits)

Wave III's results are written proofs, with finite arithmetic checked by the exact verifier. R8 (`b2dc569`) found two verifier issues and no mathematical Moderate finding. The repair `c2de099` strengthened the independence and fail-closed behavior of the replay. [R8 review](r8-review-w3-escalation-sonnet.md)
