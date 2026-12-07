# R1-Pi review of W1-Pi (linked BBP rows, π and 9π) — Opus

**Reviewer:** R1-Pi-Opus (Anthropic Claude Opus 5.5), cross-provider adversarial review.
**Audited:** `notes/phase54/w1-pi-linked-bbp-astra.md` and `scripts/phase54_w1_pi_astra.py` (verifier SHA-256 `cacc5111…887751f`), source base `7e0812e972c416fdc47b9e98d7b6292c8d66d113`.
**Provenance disclaimer:** This is a cross-provider AI review. It is **not** independent human peer review, and it does not change any evidence label or benchmark status.

## Verdict

**Accept with minor fixes.**

I re-derived every mathematical claim by hand and also rechecked the finite parts with my own exact-arithmetic code (described under "Independent re-derivation" below). I found no Critical or Major defect. The evidence labels are used correctly. The joint-image theorem, the least multiplier 9, the logarithmic bound (4), the three-survivor width law (5), the digit-threshold table and the six-vertex transition polygon all hold as stated. The fixes I request are about attribution, framing and how much of the verifier's coverage the note claims.

## Findings

### Critical

None.

### Major

None.

### Minor

**M1. The base-4 alternating series is misattributed (§1, and in the comments of `check_native`).** The note calls π = Σ_j (−4)^(−j)(2/(4j+1) + 1/(2j+1) + 1/(4j+3)) "Euler's alternating series". Since 1/(2j+1) = 2/(4j+2), this is the Adamchik–Wagon base-4 formula (*Amer. Math. Monthly* 104 (1997) 852–855). The repository already attributes it that way in `notes/phase27/classical-expansion-discovery.md` (lines 366 and 381–385). Fix the name, and check that "Bailey, formula (2)" really points to this identity in the compendium. The verifier's 41-shift agreement to 14 hex digits is only a finite consistency check of the identity. Its status as **External input** is unchanged.

**M2. Framing of §2 ("a square test that sees the digits").** By identity (1), label *j* passes the restricted square test exactly when ‖2*j*·{*K*π} + *r j*²/*q*‖ < *D W*_s. That is a Diophantine condition on **π's own phase** at shift *n*. The uniform digit theorems are therefore equivalent to statements about rational points: if π's phase lies within *DW*_s/(2*j*) of one of the explicit points *z*_ℓ − *rj*/*q*, then the translate π + *j*/(*Hq*) shows the stated number of digits. This gives no information about π's own digits. The note admits as much in items 3 and 5 and under "Surviving portion" (the *j* = 0 label always survives). Still, the section heading and item 6 can be read as more than that. Please add one sentence stating the equivalence above, so readers cannot take §2 as progress on the designated (shift-zero) numerator.

**M3. The verifier checks only the sufficiency half of (5).** `check_three_survivors` enumerates the grid *t*₀ = (*k* − *rb*²/*q*)/*b*, where labels 0 and *b* coincide, and compares the result with the closed form. The necessity half (the primitive weights ((*b*−*a*)/*g*, −*b*/*g*, *a*/*g*)) exists only on paper. It is correct: I re-derived it, including the strict inequality and the total weight 2*b*/*g*. However, the sentence "The verifier checks (5) by enumerating the slopes making *F*_b = 0" could be read as a full finite check. Either reword it as "checks the sufficiency construction", or add an exact infimum over all coincidence points. As a function of *t*₀, the width of the smallest arc containing three points is concave between coincidences, so its minimum occurs at a coincidence. I ran this check (see the re-derivation section). It agrees with (5) for every triple 0 < *a* < *b* < *q*, every phase *r* ∈ ⟨16⟩ mod *q*, and every odd 3 ≤ *q* ≤ 23.

### Nits

**N1.** In `check_native`, the "square carry and phase" check is an algebraic identity in exact rational arithmetic. It holds automatically for any rational `low`, so it is a sanity check on the code, not evidence about π. It is harmless; just don't count it as part of the certificate.

**N2.** The note states |*A*₁(*N*;*x*) − *A*₁(*N*;9*x*)| ≤ 1 + 3/*N* without claiming sharpness. A Karp maximum-cycle-mean computation on the 18-state graph gives exactly +1 and −1, so the limiting constant is sharp on both sides. The verifier checks the periodic witness for only one sign. Adding sharpness would make the statement complete.

**N3.** In the square control (end of §4), the claim that omitting perturbations after *N* changes 4^*N* *x*² by *O*_r(1) needs one more clause. The exponents *k*! + *m*! with *k* ≤ *m* have bounded multiplicity, because *m*! ≤ *e* < (*m*+1)! determines *m* and then *k*. That bounds the tail by a geometric series. The conclusion would survive even an *O*(log *N*) correction, since digit sums are subadditive.

**N4.** "11 is the first cofactor permitting a uniform third digit" refers to uniformity over all phases including *r* = 1, which the choice *H* = *K* always produces. That reading is correct. Saying explicitly that smaller *q* already fail at *r* = 1 would make the scope clear.

**N5.** The `audit()` routine does not catch two ways floats can appear without a float literal or `/`: a negative-exponent power such as `2**-1`, and float-valued functions from `math`. Neither appears in the current script. My own AST walk found only the imports `ast`, `Fraction`, `combinations`, `comb`, `gcd`, `isqrt`, `lcm`, `Path` and `sys`, with no `Div`, no `Assert`, no float or complex constant, and no negative `Pow`. Consider extending the audit.

## Claim-by-claim re-derivation (summary)

- **Carry relation (3).** Setting *u*_{i+1} = {4*u*_i} and *v*_{i+1} = {4*v*_i} = {4^{i+1}·9*x*} gives *h*_{i+1} = 4*h*_i + *e*_i − 9*d*_i with 0 ≤ *h* < 9. The fractional-part wraparound is absorbed into *h* ∈ [0, *c*−1]. For irrational *x*, both greedy expansions are unique and never terminate, so all-3 tails cannot occur. **Rigidity ⇒ rationality:** if every vertex has at most one edge inside its strongly connected component, each nontrivial component is a single simple cycle. An infinite path ends up inside one such cycle, so the input digits are eventually periodic and the input is rational. **Branching ⇒ counterexample:** a label determines its destination, so two internal edges at one vertex give two return loops with different first letters. These form a prefix code, which gives uncountably many digit streams. Telescoping gives *cu* = *h*₀ + *v*, and an irrational *u* among them works. ✔
- **Minimality of 9.** The factorial constructions at *c* = 1,…,8 produce output blocks 1, 2, 3, 10, 11, 30, 111, 20 in base 4. These are pairwise disjoint because *k*! − (*k*−1)! ≥ 18 for *k* ≥ 4. Exact digit extraction through position 7! + 5 gives digit sets {0,δ} for *x* and two-digit sets for *cx*. ✔ My independent code (Tarjan components, written separately from the author's reachability test) confirms that the least multipliers are 9, 11, 11, 11, 11, 17, 17 in bases 4, 5, 6, 8, 9, 10, 12. ✔
- **Component chains at (4, 9).** The chain-height histogram is 0:1, 1:32, 2:3. The height-2 pairs are exactly (01,03), (12,03) and (23,03), and (03,12) is the acyclic pair, matching the note's specific list. The verifier checks only the counts. ✔
- **Bound (4).** Inside a cycle, the periodic continuation has denominator at most 4^p(4^9 − 1), and its error is at most 4^(−(p+ℓ)) (closed-cell argument, valid even at a terminating boundary). Using the reduced denominator only strengthens the inequality. This gives *p* + ℓ ≤ η(*p* + 9) + *C*. With at most two cycles and at most nine transient steps, *b* ≤ η²*a* + *C*′. Hence the number of escapes up to *N* is at least log *N*/(2 log η) − *O*(1). The escape count is at most (*H*₃ + *H*₄)(π) + (*H*₃ + *H*₄)(9π) ≤ 4·max *H*₃, which accounts for the factor 8. Also 711/100 > 7.103205334…, so the measure is applied in the valid direction. Label: **Paper proof using External input**. ✔
- **(1) and (2).** *D*(*y*² − π²) = 2*jKy* − *Rj*²/*q* is an exact identity. The map *w* ↦ 2*jw* is a sawtooth with slope 2*j*, so ‖2*jw* − *rj*²/*q*‖ = 2*j*·dist(*w*, {*z*_ℓ}) exactly, and threshold (2) is exact. For prime *q* the centers are not 4-adic, so the first depth with positive margin equals the largest first-success time. The width bound 20*D*/(*t*_s − 1) follows from *W* = 2*M*/(*t*² − 1) and π² < 10. ✔
- **Digit table.** My nearest-good-word method, written independently and exact, reproduces the tolerances 10/(11·4⁸), 512/(23·4¹⁰), 1132/(23·4¹²) and 262/(23·4²⁸). At *t* − 1 the margin is zero, except in the *q* = 23 all-phase three-digit row, where it is already positive at 11 quaternary places, so 6 hex rows is the right count. With *r* = 1, the margin is zero for every odd *q* < 11 (three digits, *t* = 40) and every odd *q* < 23 (four digits, *t* = 60). The centers 1/21 = 0.(003) repeating in base 4 (*q* = 7, *j* = 3, ℓ = 5) and 1/22 (*q* = 11) are correct. ✔
- **Prime-cofactor barrier (5).** Necessity: the weights annihilate constants and slope, and their absolute sum is 2*b*/*g*, which gives the strict inequality ε > τ_{a,b}. For prime *q*, τ ≥ 1/(*q*(*q*−1)) > 0. For *q* = *ab* with coprime *a*, *b* > 1, τ = 0. For *q* = *p^e* with *e* ≥ 2, take *a* = *p*^⌈e/2⌉ and *b* = 2*a* < *q* (*p* odd); then 2*a*² ≡ 0 mod *q*. All four tolerances in the table lie below the three-survivor boundaries 1/110, 1/483 and 1/506, so the statement "at most one nonzero square survivor in total" holds. Brute force over coincidence points gives these minima (local phase, all phases): *q* = 7: 1/35, 1/42; *q* = 9, 15, 21: 0; *q* = 11: 1/110; *q* = 13: 1/130, 1/156; *q* = 23: 1/483, 1/506. ✔
- **Linked lattices (§1).** The group of simultaneous changes is (1/gcd *q*_i)ℤ/ℤ because *g*₀ = 0 forces odd order. The prime 11 first appears in the denominators of both heads at *n* = 2, and 23 at *n* = 5 (as 4*k* + 3 = 23 at *k* = 5 in both). ✔
- **Transition polygon (§4).** *A*₂ = 1 − 2*u*_N agrees with Phase 53 Theorem 3 / `GF-483`(4), where *A*₂ = 1 − 2*T*₂(*N*+1)/*N*. The quoted coboundaries 2|*A*₂| + Σ|*A*₂(*x* + *k*/5)| ≤ 2 + 8/*N* and 3|*A*₁| + … ≤ 3 + 6/*N* match `notes/phase53/w1-w-wildcard-neon.md`, lines 32 and 186. The bin coding is correct: ⌊4*u*⌋ = *h* div 9, and ⌊4{9*u*}⌋ = *h* mod 4. Karp maximum cycle means over all 960 integer directions with |α|, |β| ≤ 15 agree exactly with the polygon's support function. My own exact orbit computation confirms that all six vertices are attained. The extreme values of *A*₂(*x*) − *A*₂(9*x*) are exactly −2 and 8/9. The finite constant 10/(3*N*) follows from potential span 15, and the slices [−8/9, 1] and [−2/3, 2/3] are correct. ✔
- **Square control.** The argument is correct apart from the clause noted in N3. ✔

## Evidence labels

The labels are applied correctly. The new theorems are **Paper proof**. The finite classifications and the numerical witnesses (the table, the carry classification, the polygon potentials, the first-row survivors 8D41 and E5D3) are **Finite certificate** used inside paper proofs. The BBP series, the Adamchik–Wagon series (misnamed, see M1) and Zeilberger–Zudilin are **External input**. Asymmetric selection of π is marked **Conditional**, and π's third recurrent digit and binary normality are marked **Open**. Nothing is labeled **Kernel-verified** or **Lean-supported paper proof**, and the note correctly claims neither. The finite digit statistics are treated as finite measurements only, and no benchmark is promoted.

## Verification replay receipt

- Host: Windows 11, CPython 3.13.13. Working tree on `research/phase-54-arithmetic-certificate-search` at HEAD `7e0812e972c416fdc47b9e98d7b6292c8d66d113`. The W1-Pi files are untracked.
- Verifier SHA-256 before and after the runs: `cacc511178e5cc6f1f463ec6b112b93e132203e7deca872f33834ba90887751f` (matches the note).
- `python -I -B scripts/phase54_w1_pi_astra.py`: exit 0, about 2.3 s.
- `python -I -B -O scripts/phase54_w1_pi_astra.py`: exit 0.
- stdout in both modes: 1,007 bytes, pure ASCII, 0 CR bytes, byte-identical (`cmp`). SHA-256 `3dc82237a83743d45b478cf758c3d48195dc6446dba6b4bc3b923ff1bbd6179b` (matches the note).
- stderr in both modes: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (matches the note).
- Independent AST walk: no `Div`, no `Assert`, no float or complex constants, no negative-exponent `Pow`, and only integer `math` imports.
- Independent re-derivation: about 13.7 s in total across two scripts. The scripts were written by the reviewer and kept outside the repository, in the session scratchpad. They cover Tarjan-based rigidity in 7 bases, per-pair chain heights, factorial counterexamples, the coincidence-point infimum for (5), the nearest-good-word thresholds, and Karp polygon support with vertex orbits. Every result agreed with the note.

No commits, pushes, `lake build` runs or Hail sessions were made. The only file written in the repository is this review.
