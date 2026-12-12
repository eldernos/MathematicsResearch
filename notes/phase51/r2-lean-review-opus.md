# Phase 51 Wave III R2-Lean-Opus: adversarial audit of the Track L Lean module

**Verdict: Accept with minor fixes.** The four findings below are all Minor or Nit and concern only the prose. No finding affects a Lean statement, a proof or an evidence label.

**Scope.** This audit covers [`NormalityChecker/GlobalArithmeticBounds.lean`](../../NormalityChecker/GlobalArithmeticBounds.lean) and [`w2-lean-global-bounds-sol.md`](w2-lean-global-bounds-sol.md). It was read-only. The only file created is this note. On Hail I ran `lake build --no-build`, `leanchecker` and scratch `lake env lean` probes in `/tmp`, and deleted every probe afterwards. I ran no write build and no git write command.

## Findings

1. **Minor: the note's oddness wording is narrower than the Lean statement.** The note says "For odd $q$, the doubling permutation uses representatives $1,\ldots,q$". The theorem `quadratic_binary_digits_strict_of_dyadic` requires only `0 < q`. It has no oddness, primitivity or irreducibility hypothesis. For even $q$, doubling modulo $q$ is not a permutation, and `doublingKappa q` is a weaker constant. For example, $\kappa(2)=1$, whereas $A=2\cdot1$ gives $\kappa(1)=2$. The theorem remains true for all $q$, and only the odd case carries the cycle-mean meaning, where `doublingRepresentative_totient_period` assumes `Odd q`. *Fix:* add one sentence saying the Lean implication holds for every factorization $A=2^r q$ with $q>0$, and that the odd primitive $q$ gives the intended and largest constant. Scaling by an odd $m$ satisfies $\kappa(qm)\le\kappa(q)$, because residues that are multiples of $m$ reproduce the orbits modulo $q$.
2. **Minor: the hash in the brief belongs to the Lean file, not the note.** The SHA-256 `4b158cb8…ab70b` is the Lean source hash that the note records, and it matches. The note itself hashes to `59a88da5197f10b1d78fec256295a5690d2d7e5bc66edd7ebaeb4d742c99191d`. This is a labelling issue in the brief only. The note's own receipt labels the Lean hash correctly.
3. **Nit: `goldenRatio` is a project definition.** The constant in `golden_ratio_binary_digits_strict_of_dyadic` elaborates to `NormalityChecker.ClassicalDigitBounds.goldenRatio`, defined as `(1 + Real.sqrt 5) / 2` at `ClassicalDigitBounds.lean:1693`. It is not Mathlib's `Real.goldenRatio`, although the defining expression is the same. The value is correct. The note could name the definition so that downstream users do not expect the Mathlib constant.
4. **Nit: the rational margin is thin but exact.** At $\pi=355/113$ the dual objective equals exactly $5633642896/5168950875$. Strictness comes from $\pi<355/113$, which follows from `Real.pi_lt_d20`. The final margin over $10899/10000$ is about $6.5\times10^{-7}$. Every step uses exact rationals, so this is not a soundness issue. Any future change to the coefficients needs a new margin check.

There are no Critical or Major findings.

## 1. SHA-256 parity and source hygiene

| Check | Result |
|---|---|
| Local Lean SHA-256 | `4b158cb81a5e5220c193341c32b054a288b36c7d99fbc748d9e9a63ade3ab70b` |
| Hail Lean SHA-256 (`~/phase38-full-gate`) | `4b158cb81a5e5220c193341c32b054a288b36c7d99fbc748d9e9a63ade3ab70b` (equal) |
| Hash recorded in Sol's note | same value (equal) |
| Note SHA-256 (local) | `59a88da5197f10b1d78fec256295a5690d2d7e5bc66edd7ebaeb4d742c99191d` |
| Line 1 | literally `module` (bytes `m o d u l e \n`), on both hosts |
| CR bytes (Hail) | 0 |
| Forbidden tokens (`sorry`, `admit`, `axiom `, `opaque `, `unsafe`, `implemented_by`, `extern `, `native_decide`, `partial `, `set_option.*linter`, `LC.proof`) | **0 matches** locally and on Hail |

The only `set_option` lines are two `maxHeartbeats` settings, at lines 302 and 363, on the Bernstein leaves.

## 2. Hail read-only kernel verification

```text
Hail checkout HEAD=5cb51ebd ; module untracked (?? NormalityChecker/GlobalArithmeticBounds.lean)
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
PATH prefix: $HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin (LF-only helper scripts, 0 CR)
.olean: 228712 bytes, mtime 2026-12-05 19:00:05 -0600
lake build --no-build NormalityChecker.GlobalArithmeticBounds  -> "All targets up-to-date (7613 jobs)." exit=0
lake env leanchecker NormalityChecker.GlobalArithmeticBounds  -> exit=0 (real 12.6s)
/tmp two-line probe (module / public import NormalityChecker.GlobalArithmeticBounds) -> exit=0
Exported names under the namespace (non-private, defined in this module): 137
  collectAxioms over those 137: DISALLOWED=0
  per-name #print axioms over those 137: 114 "depends on axioms", 23 "does not depend on any axioms", 0 errors
  axiom multiset: propext 114, Quot.sound 82, Classical.choice 80
All 515 constants defined in the module (378 private + 137 public): collectAxioms DISALLOWED=0
Scratch cleanup: /tmp/r2opus.* and helper scripts absent (count 0) after each run
```

Because `--no-build` reports the target as up to date, the `.olean` trace matches the current source hash. `leanchecker` then replays the module in the kernel. My constraints rule out a rebuild, so I did not reproduce Sol's `warnings=0`. The 23 axiom-free names match Sol's list exactly: `complementBits` (3), `eulerConvergentDenominator` (7), `eulerEvenDenominator` (2), `eulerEvenDenominator_initial`, `padeDenominator` (8), `padeEvenTerm.match_1` and `signedQuadraticCarry.match_1`. The `_unsafe_rec` names are compiler auxiliaries for structural recursion, not source `unsafe` declarations, and they depend on no axioms.

## 3. Semantic and definition-expansion audit

The elaborated statements below were printed on Hail with `pp.fullNames`.

### Quadratic binary digits

- **Digit counts.** `wordCount 2 1 x e N` counts the $n\in[0,N)$ with $\lfloor 2\,\{2^n x\}\rfloor=e$. These are the canonical greedy fractional binary digits $1,\ldots,N$ of $x$, from `SimpleNormalityKernel.wordAt` and `Basic.shift`. Ones go through `binaryOnes_eq_one_count`. Zeros go through `binaryOnes_complement_eq_zero_count hx` in `ClassicalDigitBounds`, which uses irrationality, and `binaryOnes_add_int`. The case $e\in\{0,1\}$ is quantified as `∀ e < 2`.
- **`RidoutDyadic`.** It is imported from `ClassicalDigitBounds` and not redefined in this module. Its body is `∀ q > 0, ∃ M, ∀ n ≥ M, ∀ p odd, 1 ≤ 2^((q+1)n)·|y − p/2^n|^q`. This is the restricted-denominator Ridout bound with exponent $1+1/q$ and no constant. Ridout's finiteness theorem gives it for algebraic irrationals, because odd $p$ means the fraction is in lowest terms. It is a genuine restriction: dyadic Liouville-type numbers violate it. The reduction to the fractional part uses `ridoutDyadic_add_int`, and the complement $1-y$ uses `ridoutDyadic_neg`. Both are proved, not assumed.
- **Hypotheses.** `hquad` is a real identity $2^r q\,x^2+Bx+C=0$ with integers $B,C$. The leading coefficient is automatically positive. `Irrational x` excludes degenerate rational roots. The √2 instance uses $(r,q,B,C)=(0,1,0,-2)$. The golden-ratio instance uses $(0,1,-1,-1)$, discharged by `nlinarith` with $\sqrt5^2=5$. Both instances supply every hypothesis except `RidoutDyadic`, which is the external input.
- **Complement equation.** For $t=1-y$, the equation $A t^2+(-2A-B')t+(A+B'+C')=0$ follows from the equation for $y$ by `linear_combination`, and I checked this by hand.
- **`doublingKappa q = 2·minW/(q·φ(q))`.** Here `minW` folds `min` over $s\in\{0,\ldots,q-1\}$ of $\sum_{i<\varphi(q)}\big((s2^i+q-1)\bmod q\big)+1$. This is the representative in $\{1,\ldots,q\}$, with $q$ standing for zero. The fold's initial value $q\varphi(q)$ equals the weight at $s=0$, so it introduces no bias, and `doublingMinimumWeight_attained` confirms this. For odd $q$, `doublingRepresentative_totient_period` shows that a walk of length $\varphi(q)$ repeats the cycle, so the weight divided by $\varphi(q)$ is the cycle mean. Hence $\kappa(q)=(2/q)\cdot$(minimum cycle mean). Kernel values: `doublingKappa_one = 2` and `doublingKappa_nine = 1`. In the latter the cycles $\{1,2,4,8,7,5\}$ and $\{3,6\}$ have mean 4.5, so $2\cdot 27/(9\cdot6)=1$. Independent `#eval`: minimum weights for $q=3,5,7,11,15$ are $3,10,14,55,30$. For $q=7$ this gives $\kappa=2/3$, matching the cycle $\{1,2,4\}$ with mean $7/3$.
- **Fourier certificate.** `bernstein_cell` requires `0 < d` and an exact `ring` identity `d·p(l+(r−l)t) = Σ aᵢ…` with natural-number coefficients `a : List ℕ`, so no scaling sign can hide. There are 8 cosine cells covering $[-1,1]$ and 14 cells for the sine slack, matching the note. `cosinePolynomial_trig` and `sinePolynomial_trig` are proved from the cosine and sine addition laws. The constant $L=1000110$ decomposes as $137180+472600+390330$. I checked the final contradiction in `binaryOnes_eventually_strict_of_interval` by hand. With $\delta=M^2-\kappa+\zeta$ it yields $\kappa(I-137180)-1000110(M^2-\kappa)\le 472601\zeta$, which is half the positive gap. Hence $M^2>\kappa\,(1+(I-137180)/L)>1.0899\,\kappa$, and with $\kappa(1)=2$ the threshold is $\sqrt{2.1798}\approx1.476415$. A Python check with `Fraction` confirms that the objective at $\pi=355/113$ equals $5633642896/5168950875$ exactly and exceeds $10899/10000$.
- **`quadratic_threshold_comparison`.** It proves $\sqrt2<\sqrt{2(1+1/(4\pi(\pi+1)))}<\sqrt{2.1798}$, using $\pi>3$ to get $4\pi(\pi+1)>48$. Numerically the values are $1.41421<1.42774<1.47641$.

### `signedQuadraticCarry_complement`

The carry is defined by $T_0=-C$ and $T_{k+1}=2T_k-A\,r_{k+1}-B\,a_{k+1}$, where $r$ is `squareCoefficient`, the antidiagonal sum with $a_0=0$. The theorem states $T'_k-T_k=A\big(k-1-2S(k)\big)-B$, where $T'$ uses `complementBits a`, $B'=-2A-B$ and $C'=A+B+C$, and $S(k)=\sum_{j<k}a_{j+1}$ counts the ones in positions $1,\ldots,k$. This is exactly eq. (6) of [W1-A1](w1-a1-quadratics-extremal-sol.md) (lines 229–236). It holds for every 0/1 sequence with `a 0 = 0`, as the paper says, and the helper lemma `complementSquare_diff` gives $r'_{k+1}-r_{k+1}=k-2S(k)$.

### Euler denominators

- **Indexing.** `eulerConvergentDenominator` has $Q_0=Q_1=1$ and $Q_n=a_nQ_{n-1}+Q_{n-2}$, where $a_n=2(n+1)/3$ for $n\equiv2\pmod 3$ and $a_n=1$ otherwise. This is the denominator recurrence for $[2;1,2,1,1,4,1,1,6,\ldots]$ with $q_{-1}=0$, $q_0=1$, $q_1=a_1=1$. Independent `#eval` gives `[1,1,3,4,7,32,39,71,465,536,1001,8544]`, which are the known convergent denominators of $e$. The kernel also proves $Q_2=3$, $Q_5=32$ and $Q_8=465$ by `decide`. There is no off-by-one error and no missing index.
- **Columns.** `eulerConvergentDenominator_columns` gives $Q_{3k-2}=P_k$, $Q_{3k-1}=(P_{k+1}-P_k)/2$ and $Q_{3k}=(P_{k+1}+P_k)/2$ for $k\ge1$. Here $P_0=P_1=1$ and $P_{k+2}=(4k+6)P_{k+1}+P_k$, giving $P_k=1,1,7,71,1001,18089,\ldots$. Together with $Q_0$, the columns cover every index $n\ge0$, and the proof of `euler_convergent_dyadic_values` splits $n>0$ with $k=\lceil n/3\rceil$.
- **Valuations.** At odd $k$ the theorem gives $v_2(B_k)=1+v_2(k+1)$, checked at $B_1=4$ and $B_3=536=2^3\cdot67$. At even $k>0$ it gives $v_2(B_k)=2+v_2(k(k+2))$, checked at $B_2=32$ and $B_4=8544=2^5\cdot267$. Mathlib's ℕ-valued `multiplicity` is not degenerate here, because $B_k>0$ and $k(k+2)>0$. Combined with the growth bound $B_k>4k(k+2)$ for $k\ge3$, `eulerEvenDenominator_power_two_iff` leaves only $k\in\{1,2\}$.
- **Conclusion.** `eulerConvergentDenominator_power_two_iff` is quantified over **all** $n$. It states that $d$ is a power of two attained by some $Q_n$ exactly when $d\in\{1,4,32\}$. The odd column $P_k$ and the odd member of each adjacent pair can only give $1$. The link to the real number $e$ is not formalized, and the note correctly labels it `External input` and `Lean-supported paper proof`.

### Additive–multiplicative partition

- **Pointwise identity.** `digit_partition_at` holds for every real $x$, every $b\ge2$, every $d<b$ and every position $n$. It states $\sum_{k<b-1}[\text{digit}_n(x+k/(b-1))=d]+[\text{digit}_n((b-1)x)=b-1-d]=1$, using canonical half-open `wordAt b 1` digits. `Int.fract` covers negative and terminating $x$. For $b=2$ the identity reduces to the trivial dichotomy.
- **Prefix counts.** `digit_partition_count` and `sum_digitPartitionCount` give the exact prefix identity summing to $N$, including $N=0$. `exists_digitPartitionCount_ge_mean` follows by averaging.
- **`exists_digitPartitionCount_limsup_ge`.** It gives $\exists k<b$ with $1/b\le\limsup_N c_k(N)/N$. The index $k$ is fixed before the limsup. The proof establishes `IsBoundedUnder (≤)` with bound 1, so Lean's real `limsup` is not the junk value. The infinitely-often step uses a pigeonhole over the finite set `range b` with `eventually_all_finset`. The statement is non-vacuous and correctly quantified.

## 4. Note accuracy and evidence discipline

- All 75 links in "Public source declarations" point to the correct `theorem` or `def` line, and the anchors match the line numbers. A script checked every entry and found 0 mismatches. The 75 entries equal the 75 public source declarations, and adding the 62 generated names gives 137.
- **Evidence labels.** The headline digit theorems are kernel-verified implications from `RidoutDyadic`. The named-constant conclusions are a `Lean-supported paper proof` using Ridout as `External input`. The Euler recurrence result is kernel-verified, and its identification with $e$ is external. The partition theorem is unconditional. The labels are separated correctly.
- **Benchmarks.** The note makes no benchmark status change and does not mention `BC-` identifiers.
- **Peer review.** The note states explicitly that cross-model review is not independent human peer review. The same applies to this audit: **this cross-provider AI review is not independent human peer review.**
- **Other claims.** The counts of 8 and 14 Bernstein cells, the use of `Real.pi_lt_d20` to get $\pi<355/113$, the form of the interval error $\varepsilon N+D\,C_1(N)+P$, the five even and six odd harmonics, $B_1=4$ and $B_2=32$, and the Hail receipts all agree with the source. Finding 1 asks for one clarifying sentence.
