# Reviewer packet — Theorems A and B (draft, not sent)

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.**

**Exact statement.** Let `Y = d^{-1} sum_{n>=0} sum_{h=1}^{s} c_h(n) b^{-Q_h(n)}` be admissible (Definition 1.1 of [paper.tex](../paper.tex)): `gcd(b, d) = 1`, the `Q_h` are integer-valued quadratics with a common leading coefficient `A > 0` and positive gaps `lambda_h`, and the `c_h` are integer-valued quasipolynomials; assume infinitely many nonzero terms. Then `Y` is irrational and there is a probability measure `nu` on the `d + 1` oriented sites `{0, 1/d, ..., (d-1)/d, 1}` such that, for every word `w` of length `L`, the frequency `f_N(w; Y) = nu{s : J_L(s) = w} + O(log(2N)/sqrt(N))`. Consequently at most `d + 1` words of each length have positive frequency, `Y` has finite-state dimension `0`, and normality of order `k` forces `b^k <= d + 1`. This is sharp: `d = b^k - 1` with `Q(n) = k n^2` and coefficients `-d, 1, ..., 1` (period `d + 1`) attains uniform `nu`, exact order `k`, and extreme discrepancy `2 b^{-k}`.

**Evidence label.** Paper proof, over a Kernel-verified finite core in `NormalityChecker/ArithmeticSynthesis.lean` (pinned at `b4c8865f9730b58d84492848d8964e804d87f74b`) that contains no infinite series. External input: the block-entropy characterization of finite-state dimension (Bourke–Hitchcock–Vinodchandran 2005), used for the dimension statement only.

**Proof route (shortest complete).** [paper.tex](../paper.tex), Section 2.

1. Lemma 2.1: heads `H_{n,h}` modulo `d` and the next-term signs `sigma_{n,h}` are eventually periodic (binomial expansion of integer-valued polynomials modulo `d`).
2. Lemma 2.2: the next nonzero term dominates sign and size of the tail, with an explicit geometric bound; the vanishing pattern is periodic, so `n_{j+1} = O(j)`.
3. Lemma 2.3: away from `O(log n)` exceptional shifts per segment, the first `L` digits of `{b^t Y}` are `J_L(site)`; `gcd(b, d) = 1` keeps `z/d` at distance at least `1/(d b^L)` from every `b`-adic boundary.
4. Counting over complete rows gives Theorem A(a); Fano plus block entropy gives A(b); thickening arcs gives A(c); and A(a) with the finite emission-map statement gives B(a).

**Steps on which review is wanted.**

- (a) Lemmas 2.1–2.3: the multi-jump generalization to interleaved progressions (ledger U1).
- (b) Theorem C(a), Lemma 4.1: the Weyl equidistribution step for `(sqrt t)`-phases along a residue class of the clock (hypotheses: infinitely many nonzero terms; `0 <= u < O`).
- (c) Theorem A(b): the finite-alphabet normalization of the block-entropy theorem (ledger U2).
- (d) Whether the classification is already known in the automatic-number or lacunary-series literature (priority, gate G3).

**Reproduction.** `python3 -I -B papers/candidate-i-qseries-automata-v1/independent_check.py` recomputes the headline examples with exact integers and fractions; see [VERIFICATION.md](../VERIFICATION.md).

Cross-model review is not independent human peer review.
