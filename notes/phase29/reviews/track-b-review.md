# Phase 29 Track B — Independent Cross-Provider Review

Reviewed files, not modified:

- [notes/phase29/classical-targeted-frontiers.md](../classical-targeted-frontiers.md)
- [scripts/phase29_classical_frontiers.py](../../../scripts/phase29_classical_frontiers.py)

**Cross-model review is not independent human peer review.** This is an adversarial mathematical and exact-arithmetic audit of Track B. It does not confer kernel verification, and it authorizes no benchmark or registry change.

**Verdict: REVISE.** Findings: **0 Critical, 2 Major, 7 Minor.**

## 1. Scope and evidence labels

No status in `BC-01`–`BC-50` is promoted. The note keeps \(\pi\), \(\ln 2\), and \(\sqrt{2}\) open for normality and for \(D^+ < 1\), and the benchmark roster is untouched.

The 500-step orbit census is tagged `[finite]` in the executive table and again at line 322, with \(R(500) = 209\), 208 completed excursions, maximum height 7, and \(\Phi_{500}^{\mathrm{blk}}(6) = 39/500\). A fresh run prints the same figures. That census is a finite measurement.

Evidence labels are otherwise separated: kernel anchors are cited as such, the new excursion and coupling arguments are paper proofs or Lean-supported paper proofs, and the script’s 6,126 assertions are a finite certificate. Two summary sentences over-compress theorems that the body states more carefully (Minors m2 and m6).

## 2. Theorems B2.1–B2.3

**Folding identity.** For even \(r \ge 2\) and \(a_r \ge 2\), the matrix calculation in the proof is correct. The \(c \ge 2\) bridge multiplies to \(\begin{pmatrix} c & -1 \\ 1 & 0 \end{pmatrix}\), and the first column of the folded product is \((c p_r q_r + 1,\, c q_r^2)\). The determinant identity \(p_r q_{r-1} - p_{r-1} q_r = -1\) supplies the \(+1\), and that numerator is coprime to \(c q_r^2\). The \(c = 1\) bridge collapses to the partial quotient \(a_r + 1\). The resulting length after \(a_0\) is \(2r\) or \(2r + 2\).

**Cantor witnesses.** With \(n_0 = 1\), \(n_1 = 2\), and \(n_{k+1} = 2 n_k + d_k\), the exponents are strictly increasing, so \(x_{b,1}\) has digits in \(\{0, 1\}\). For \(b \ge 3\), \(2 < b\), so \(2 x_{b,1}\) has digits in \(\{0, 2\}\) with no carry, and \(1/(b - 1) + x_{b,1}\) has digits in \(\{1, 2\}\) because the all-ones expansion of \(1/(b - 1)\) meets a single 1. Those three alphabets cover every forbidden digit: \(d = 0\) by \(y_b\), \(d = 1\) by \(2 x_{b,1}\), and \(d \ge 2\) (including \(d = b - 1\), and the base \(b = 3\) case \(d = 2\)) by \(x_{b,1}\). The script’s 64-digit alphabet checks on bases \(3, 4, 10, 16\) match this. The value of each folded continued fraction matches the partial sum.

**Irrationality exponent.** The peak quotient \(b^{d_k} - 1\) is introduced immediately after the convergent of denominator \(b^{n_k}\), and \(d_k / n_k \to \mu - 2\). The final partial quotient of each fold stays \(b - 1 \ge 2\), so a later \(c = 1\) fold never increments a large peak. A mirrored copy of an earlier peak sits at a denominator at least \(b^{n_k}\) with \(n_k \ge 2 n_j\), and its logarithmic ratio is at most \((\mu - 2)/2\). Thus \(\mu(x_{b,1}(\mu)) = \mu\), and the same exponent passes to \(2 x_{b,1}\) and to \(y_b\). At \(\mu = 2\) every partial quotient of \(x_{b,1}\) lands in \(\{b - 2, b - 1, b, b + 2\}\). The explicit bounds \(\le 2(b + 4)\) and \(\le (b + 4)(b - 1)^2\) are true by the standard estimate \(|\alpha - p/q| > 1/((b + 4) q^2)\), but the written proof only invokes affine invariance, and the script checks them on the truncation \(S_5\) (Minor m7).

**BBP countermodels.** The tail identity \(0 < 16^M \pi - y_M^{\mathrm{BBP}} < 1/(30(M + 1))\) holds: each \(r_k\) for \(0 \le k < 80\) was recomputed and is positive, and \(\sum_{j \ge 1} 16^{-j} < 1/15\). With \(k_M = \lceil \log_2(M + 1) \rceil + 3\), the dyadic correction is at most \(1/(8(M + 1))\), so the triangle inequality gives error \(< 1/(M + 1)\). An odd prime cannot cancel a negative valuation against a \(2\)-power denominator, so the odd part of the reduced denominator is unchanged and \(\rho_{\mathrm{BBP}} = 3/2\) is inherited. On any window whose only pole is a simple anti-diagonal pole, a \(p\)-integral perturbation changes the determinant by valuation at least \(-r + 1\), and \(v_p = -r\) survives.

The finite Hankel run does confirm \(v_p(\det) = -r\), but only on a different set from the one printed in the note (Major M1). The parenthetical description of `CC-08` on line 130 is also wider than the kernel statement (Minor m1). The information ratio \(1 + 3/(2 \ln 2)\) lies in \([3.16404256,\, 3.16404257]\), as printed by the fresh run. Jarník–Besicovitch \(2/7.103206 = 1000000/3551603 \approx 0.281563001\) is at most \(0.28156301\), and the printed dimension and transition enclosures match the note.

## 3. Theorems B3.0–B3.2

**Dirichlet floor.** Rounding \(L_M \cdot 2^M \theta\) to the nearest integer produces a full-\(L_M\) translate with error at most \(1/(2 L_M)\). The prime-number theorem gives \(\log_2 L_M = (1/\ln 2 + o(1)) M\), so no full-\(L_M\) lower bound can force \(\mu_2 < 1 + 1/\ln 2\). The fresh run places that floor in \([2.44269504,\, 2.44269505]\) and the gap from \(3.527898\) in \([1.085202,\, 1.085203]\).

**Quiet thresholds.** Bit-mass \((\lambda_{\mathrm{cap}} - \rho/3) n_i / \ln 2\) exceeds the \((\rho - 1) n_i\) bits of a geometric block precisely when \(\rho < (\lambda_{\mathrm{cap}} + \ln 2)/(1/3 + \ln 2)\). The enclosures \(\rho_{\mathrm{quiet}}(P_2) \in [1.64946840,\, 1.64946841]\) and \(\rho_{\mathrm{quiet}}^{\mathrm{bare}} \in [1.56831733,\, 1.56831734]\) match the run, and the second is above \(3/2\).

**Theorem B3.1.** The explicit blocks are real. The run reports 23 primes in \((150, 274]\) (178 bits, CRT offset 0, translate error \(\le 2^{-176}\)) and 32 primes in \((225, 412]\) (265 bits, offset 0, error \(\le 2^{-263}\)), with exact denominator match, exact recurrence inside each block, and a nonzero jump at \(n = 450\). The Rukhadze–Hata slacks print as \([578.63,\, 578.64]\) at \((8, 8, 5; 11)\), \(p = 307\), and \([531.85,\, 531.86]\) at \((3, 3, 2; 4)\), \(p = 277\), with tails \(\le 10^{-6}\) and \(\le 0.092565\). Those are consistencies with the lower bounds: the countermodel translate is much farther from \(2^{300} \ln 2\) than the lemma forbids. The 32 Hankel checks are the eight interior primes in the note, each at ranks \(1\) through \(4\).

The infinite geometric construction does force \(D^+ = 1\): on all large blocks the orbit stays inside \((-2^{-20}, 2^{-20})\), the blocks cover density 1, and the transition density vanishes. The two explicit blocks are a finite shadow of that mechanism, 375 states long. They do not by themselves determine an asymptotic discrepancy (Minor m6).

Of the 114 quiet-band checks, 83 are coprimality tests (35 primes \(\le 150\) and 48 primes \(\le 225\)) and the other 31 are congruence tests at \(5 \le M \le 12\) using only the first block’s \(\delta_0\) (Minor m4). Coprimality plus \(p\)-integrality is the right reason the unperturbed quiet-band law survives; the samples do not re-prove that law up to \(M = n_i/2\).

**Theorem B3.2.** The sandwich is correct for irrational \(u\). A constant run of length \(L\) forces \(w(u; a) \ge L - 1\), so \(\chi_{N-1} \le k - 1\) yields \(\mathcal{E}_N(u; k) \ge N - k\). In the other direction, \(\|2^a u\| < 2^{-(w+1)}\) produces at least \(\min(L - 1, w)\) non-transitions, and that quantity is at least \(\min(L, w) - 1\). The resulting equivalence \(D^+ < 1 \iff t > 0 \iff \exists \varepsilon > 0\) with \(\limsup \mathcal{E}_N(u; \lceil \varepsilon N \rceil)/N < 1 - \varepsilon\) absorbs the off-by-one because the limsup is strict. Four synthetic run patterns with \(N \le 20\) and \(k \le 5\) satisfied both sides of the sandwich.

The product lower bound implies \(\sum \min(L_j, \log_2(1/(2\|2^{a_j} \ln 2\|))) < N - k_N\), hence \(\mathcal{E}_N < N - k_N\), hence \(t(\ln 2) \ge 10^{-4}\), hence \(D^+(\ln 2; 2) \le \max(2/3,\, 1 - 10^{-4}) = 0.9999\) by `CC-04`. That product test is sufficient. It is stronger than the \(\mathcal{E}_N\) equivalence, because \(w = \lfloor \log_2(1/(2\|\,\cdot\,\|)) \rfloor\) can drop almost 1 below the logarithm on every anchor. The executive summary’s “necessary and sufficient” applies to the functional equivalence for \(D^+ < 1\), and it does not apply to this product test for the constant \(0.9999\) (Minor m2). Any real with transition density 0, uniform reset or otherwise, violates the sufficient criterion. The run’s \(24\) shifts of ratio \(3.377684\) covering \(10^{12}\) matches the note.

## 4. Theorems B4.1–B4.3 and the Stephan audit

**Excursion lengths.** \(\delta^4 = 17 + 12\sqrt{2}\) lies in \((32, 34)\) because \(225 < 288 < 289\), and \(\delta^6 = 99 + 70\sqrt{2} < 256\) because \(157^2 = 24649 > 9800\). The open interval \(s/\varepsilon_0 \in (\delta^{2(m-1)}, \delta^{2m})\) (and the same interval for odd height) gives
\[
\lfloor 2(m - 1)\log_2 \delta \rfloor + 1 \le L_{\mathrm{exc}} \le \lfloor 2m \log_2 \delta \rfloor + 1.
\]
Since \(2\log_2 \delta < 8/3\), the case \(m = 3\) implies \(L_{\max}(H) \le 3m - 1\) for every \(m \ge 3\), that is for every \(H \ge 6\). The fresh run attains both endpoints for every \(2 \le H \le 16\), including \([4, 4, 4, 2, 2, 2, 1]\) and \([5, 5, 5, 3, 3, 3, 1]\), and the printed table matches the note. The 208 excursions on \(0 \le n \le 500\) obey the same sandwich.

**Parity law.** For the canonical digits of an even integer \(2M\) with least index \(H \ge 2\), every companion Pell number \(H_{j-1}\) is odd, so \(\sum c_j H_{j-1} \equiv \sum c_j \pmod 2\). The odd-sum case lands in \((s^2, 1 - s)\); the even-sum case lands in \((0, s^2/2)\) or in \((1 - s/2, 1)\). Both are outside the ground band. An independent enumeration of all \(4{,}689\) such \(M\) with \(1 \le M \le 8000\) found no exception. Digits stayed in \(\{1, 2\}\). The boundary cases \(M = 1\) (digits of \(2\) are \(\{c_2 = 1\}\), sum odd, \(k(1) = 1\)) and \(M = 2\) (digit \(c_2 = 2\), sum even, \(k(2) = 2\)) agree with the law. The statement starts at \(H \ge 2\), so \(M = 0\) is outside it.

**Ground density and tails.** On each half-open return \((n_{r-1}, n_r]\) one has \(R(N) = r\), minimized at \(N = n_r\), and \(n_r = \sum_{j < r} G_j\), so
\[
\underline{d}_1(\sqrt{2}) = \Bigl(\limsup_{r \to \infty} \frac{1}{r}\sum_{j < r} G_j\Bigr)^{-1}.
\]
The comparison \((H - 3)\log_2 \delta + 1 \le G \le H \log_2 \delta + 2\) is implied by the excursion sandwich, including the incomplete final block: a clipped block is no longer than its completed return, and a small-jump return is at most \(G_{\max}(H_0 - 1)\). Thus \(\overline{H} < \infty\) is equivalent to \(\underline{d}_1 > 0\), and \(\limsup \Phi_N^{\mathrm{blk}}(H_0) < 1\) is equivalent to the same. The factor \(1/2\) in the quantitative \(D^+\) bound is the kernel comparison \(t \ge \underline{d}_1/2\). The sparse-spike schedule \(H_j = 2\) off powers of \(2\), with \(H_{2^k} = 4^k\), has frequencies \(O((\log r)/r)\) and infinite Cesàro mean, so pointwise tail decay does not force \(\overline{H} < \infty\).

The note’s finite numerical check uses denominator \(8\), while the formula \(G_{\max}(5) = \lfloor 4 \log_2 \delta \rfloor + 2\) equals \(7\). Both denominators are valid upper bounds on those returns; \(209/500 \ge (1 - 39/500)/7\) holds as well. The script names the looser value \(G_{\max}(5)\) (Minor m3).

**Theorem B4.3.** Long zero runs of \(x_{\mathrm{exc}}\) sit in the odd Pell bands and obey the interval form of the descent and dwell-\(\le 3\) laws; their transition density is \(0\), so \(D^+(x_{\mathrm{exc}}; 2) = 1\), while the height of a run of length \(g_m\) is \(O(g_m)\). The 150-step integer shadow is a separate exact object. The run accepts all 150 doublings, prints heights \([3, 5, 5, 7, 7, 7, 9, 9, 11, 11, 11, 13, 13, 15]\), and prints ground frequencies \(1/3\), \(6/25\), and \(14/75\). The 12 states, 25 interior edges, and 8 final outputs in the script are the same tuples as Table 3.1 of `notes/phase28/algebraic-pell-dynamics.md`.

**§4.4.** The preprint exists: Ralf Stephan, “Isaac’s Condition (TU) is false”, arXiv:2610.21899, 15 October 2026, unrefereed. The note’s `[A]` tag, the unread-PDF disclaimer, and the statement that Proof 2 takes the Kaufman and Mosquera–Shmerkin theorems as Lean hypotheses all match the paper’s abstract and appendix. Pair C was recomputed independently through bit 400: \(256/225 + 17/16 = 7921/3600\), both squares lie in \((1, 4)\), bit 4 flips from 0 to 1, every other bit in \(1..400\) agrees, and the limiting 1-frequencies are \(1/4\) (period `0001`) and \(3/4\) (preperiod `01`, period `1110`). Pairs A and B likewise match. The Pell program does not use Condition (TU), so the impact sentence on `GF-68`, `GF-73`, and Theorems B4.1–B4.2 is right.

The two proof narratives on lines 347–349 do not match the preprint (Major M2).

## 5. Section B5

The five targets are synthesis, and each names an exhausted class together with one further input. The ratio \(1/\log_2(3/2)\) over \(1/\log_2(5/2)\) lies in \([2.2598,\, 2.2599]\), which is the correct translation of the run-length improvement from \((3/2)N\) to \(N/2\). The primitive-root fact that \(2\) is a primitive root modulo every \(3^m\) is standard (it holds modulo \(9\), hence modulo every higher power). A Champernowne truncation whose numerator is divisible by \(3\) has a shorter doubling cycle than \(2 \cdot 3^{L_k - 1}\); the sentence “every truncation” is slightly wider than that arithmetic, and it is not used as a theorem.

The floor \([0.193112,\, 0.193113]\) is \(2^{3/4}\) times the `GF-74` level-\(\theta = 1/2\) constant \(c_* \in [0.114825295084,\, 0.114825295086]\). That is the scaling \(K_\theta^\beta \propto \theta^{-3/4}\) from the `GF-74` proof, evaluated at a hypothetical level \(\theta = 1\). Section 5 and the script both call it hypothetical. It is a different quantity from the registered `GF-53` figure \(2^{3/4}/(3\pi) \in (0.1784,\, 0.1785)\), which scales \(1/(3\pi)\) rather than the \(\beta\)-sieve constant.

## 6. Script audit

Run on Windows, with no WSL:

```text
python -B scripts/phase29_classical_frontiers.py
```

Exit code **0**. The certification line is

```text
ALL PHASE 29 TRACK B CHECKS PASSED: 5632 [exact] + 493 [encl] + 1 [consistency] = 6126 zero-float assertions (AST audited across 53 functions, 0 floats, 0 '/' operators).
```

The sum \(5632 + 493 + 1 = 6126\). An independent reading of the AST walker shows that it rejects float and complex constants, calls to `float` and `complex`, `math` attributes outside `{comb, factorial, gcd, lcm, isqrt, floor, ceil, prod}`, true division, and constant negative exponents. The 53 functions are the 51 module-level definitions plus the nested `floor_log2_inv_2dist` and `trace_excursion`. The single consistency assertion is `check_consistency(True, ...)` after that walker, and one exact assertion is the comparison \(1/3 < 1/2\) (Minor m5). No hidden float was found.

## 7. Findings

### Major M1 — Hankel ledger does not match the run

Note line 146. The sentence assigns the 69 Hankel checks to ranks \(\{1, 2, 3\}\) and to the 23 primes \(\{17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109\}\).

Script lines 680–691 loop over \(\{17, 29, 37, 41, 53, 61\}\) only. The first pole indices are \(k_0 = 2, 3, 4, 5, 6, 7\). Ranks are \(1..3\) at \(p = 17\) and \(1..4\) at the other five. Each of those 23 windows is evaluated on \(y^{\mathrm{BBP}}\), on the base-10 countermodel, and on the base-16 countermodel, which is \(23 \times 3 = 69\). Every one of those determinants satisfies \(v_p = -r\). The printed prime list and the printed rank set describe a different experiment.

### Major M2 — §4.4 attributes different proofs to arXiv:2610.21899

Note lines 347–349. The preprint’s first proof assumes \((\mathrm{TU})_1\), builds a Liouville square under that hypothesis, and reaches limsup frequencies \(0\) and at least \(2/5\) for the shift \(+1/4\). The paper states that this pair exists only through the contradiction and does not exhibit a counterexample. The note calls the argument a direct construction that changes a limiting frequency by an integer or dyadic shift.

The preprint’s second proof pushes the fair base-8 Cantor measure forward under \(g(\omega) = \sqrt{\omega^2/4 + 1/4}\), whose second derivative is \(1/(16 g^3)\). The note writes \(\varphi_c(x) = \sqrt{x^2 + c}\) for a positive integer \(c\), with the second-derivative formula of that different map.

The base-8 bound (a 1 only on indices divisible by 3, hence upper frequency at most \(1/3\)), the two-axiom Lean scope, the bibliographic tag, and Pair C are accurate. Lines 347–349 should be rewritten from the preprint, or deleted in favor of the abstract and the self-contained pairs.

### Minor m1 — `CC-08` residue classes

Note line 130. The kernel statement `CC-08` is: every prime \(p\) with \(4n + 3 < p \le 8n + 1\) and \(p \equiv 1\) or \(5 \pmod 8\) divides the reduced denominator of \(y_n\). The note writes \(p \equiv 1, 3, 5, 7 \pmod 8\). Script line 636 uses the kernel window and the residues \(1\) and \(5\), and the odd-part identity does preserve those primes. The parenthetical should be cut down to the kernel range.

### Minor m2 — the product test is a sufficient criterion

Note line 24. Theorem B3.2(1), lines 225–229, is an equivalence between \(D^+ < 1\) and a strict limsup bound on \(\mathcal{E}_N\). Theorem B3.2(2), lines 230–233, assumes the product inequality and concludes \(D^+(\ln 2; 2) \le 0.9999\). The floor in \(w(u; a)\) makes the product test strictly stronger than \(\mathcal{E}_N < N - k_N\). The summary should call the product test sufficient.

### Minor m3 — \(G_{\max}(5)\) is 7 in the theorem and 8 in the script

Note line 305 defines \(G_{\max}(H_0 - 1) = \lfloor 2 \lfloor (H_0 - 1)/2 \rfloor \log_2 \delta \rfloor + 2\). For \(H_0 = 6\) this is \(\lfloor 4 \log_2 \delta \rfloor + 2 = 7\). Note line 322 records \(7 \le 8\) and checks the inequality with denominator 8. Script lines 1400–1401 set `Gmax_5 = 8` and assert equality with the message `G_max(5) = 8`. Returns of height at most 5 have length at most 7, so the denominator 8 is still a correct upper bound, and \(209/500 \ge (1 - 39/500)/7\) holds as well. The script name should be the sharp value, or the message should say that 8 is a convenient majorant.

### Minor m4 — most of the 114 quiet-band checks are coprimality tests

Note line 208 and script lines 966–988. The counter is 35 primes at most 150, plus 48 primes at most 225, plus 31 congruence evaluations at \(5 \le M \le 12\) for the four kernels, using \(\delta_0 / 2^{300}\) only. The block-scale statement that is actually certified is that every quiet-band prime is coprime to the reset modulus. The congruence samples should be described at the \(M\) that were computed.

### Minor m5 — two assertions do not test the sentence in their message

Script line 1579 checks \(1/3 < 1/2\) under a message about the base-8 Cantor frequency cap. The cap itself is the digit constraint “a 1 only when the index is a multiple of 3”, which this comparison does not read. Script line 1684 records the AST audit with `check_consistency(True, ...)`. The walker above that line does reject floats and true division; the boolean does not re-test them.

### Minor m6 — asymptotic \(D^+ = 1\) is proved for the infinite reset schedule

Note line 24 attaches \(D^+ = 1\) to the explicit window \([300, 450) \cup [450, 675)\). Theorem B3.1(1), lines 192–199, proves \(D^+ = 1\) for the infinite sequence of blocks, using the prime-number theorem for all sufficiently large \(n_i\). The 375 states certify the local constraints and one reset. The summary should keep those two objects apart. The same compression does not affect the proof of the infinite schedule.

### Minor m7 — infinite partial-quotient bounds are checked on truncations

Note line 111 states partial-quotient bounds \(\le 2(b + 4)\) and \(\le (b + 4)(b - 1)^2\) for the infinite numbers \(2 x_{b,1}(2)\) and \(y_b(2)\). The proof on lines 121–126 shows that \(x_{b,1}(2)\) is badly approximable and that affine images preserve the exponent. Script lines 559–565 check those two constants on the truncation \(S_5\). Once every partial quotient of \(x_{b,1}(2)\) is at most \(b + 2\), the estimate \(|\alpha - p/q| > 1/((b + 4) q^2)\) gives the constants, and that estimate should be written down. Script lines 599–604 likewise certify \(\sum_{k = 0}^{6} 2^{-2^k}\), whose last partial quotient is 5; the infinite partial-quotient claim for `BC-45` remains Shallit’s theorem. The exponent \(\mu = 2\) for \(x_{b,1}(2)\) itself is proved in the note.

## 8. Disposition

**REVISE.** Critical: 0. Major: 2 (M1, M2). Minor: 7 (m1–m7).

The folding identity, the missing-digit alphabets at the edges \(d = 0\), \(d = 1\), and \(d = b - 1\), the exponent recursion, the BBP tail and odd-denominator argument, the Dirichlet floor, the quiet-band thresholds, the coupling sandwich, the Pell length sandwich, the ground-preimage parity law through \(M = 8000\), the ground-density identity, Pair C, and the \(\theta = 1\) arithmetic were checked and hold. The Windows run matches the printed certification line. M1 and M2 are false accounts of a certificate and of an external preprint; they should be corrected before this track is treated as accepted.

Script exit code: **0**.

SHA-256 of the audited files, taken before this review was written:

| File | SHA-256 |
| --- | --- |
| `notes/phase29/classical-targeted-frontiers.md` | `3b1182112341ae33c5a9fbe7774fbe248c2ff013a44ef50630b4e2e5aa86c734` |
| `scripts/phase29_classical_frontiers.py` | `1004fcd83416f579e8348740d8bbc53b60b330b974bec8126d36bef76e9b7fec` |

**Cross-model review is not independent human peer review.**
