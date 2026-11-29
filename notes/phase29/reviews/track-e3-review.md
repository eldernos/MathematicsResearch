# Phase 29 Track E3 — Independent Cross-Provider Review

Reviewed files, not modified:

- [notes/phase29/cryptographic-distinguisher-scope.md](../cryptographic-distinguisher-scope.md)
- [scripts/phase29_toy_crypto_distinguishers.py](../../../scripts/phase29_toy_crypto_distinguishers.py)

**Cross-model review is not independent human peer review.** This is an adversarial mathematical and exact-arithmetic audit of toy seeded generators and toy hash functions. It does not confer kernel verification, and it authorizes no benchmark or registry change.

**Verdict: ACCEPT.** Findings: **0 Critical, 0 Major, 4 Minor.**

## 1. Scope and evidence labels

The mandatory scope box does the work the checklist asks for.

- A public computable normal number is treated as a deterministic orbit with min-entropy 0. The explicit distinguisher that recomputes the first \(\ell\) bits has advantage \(1 - 2^{-\ell}\). That argument is correct, and it is kept separate from seeded PRG security.
- The note and the script both state that the constructions are toy maps on \(\{0, 1\}^n\), and both state that the study makes no weakness claim against SHA-2, SHA-3, BLAKE2/BLAKE3, ChaCha20, or AES-CTR-DRBG. A search of both files finds those names only inside that denial.
- Theorems 1–3 are labeled **Paper proof**. The 3,565 script assertions are labeled **Finite certificate**. Nothing in the track is labeled kernel-verified.
- Line 12 states that cross-model review is not independent human peer review. The script docstring repeats it.
- Section 4 labels `NormalityChecker.ToyCryptoBridge` as a blueprint, says it is not compiled and not kernel-verified, and the bridge lemmas are `sorry`. That status is accurate.

Two label nits are recorded below as Minor m1 and m2. Neither one turns a finite count into a kernel proof or suggests an attack on a deployed primitive.

## 2. Theorems 1–3

Walsh convention used throughout, and matched by the script: \(\widehat{p}(\alpha) = \sum_y p(y)(-1)^{\langle\alpha,y\rangle} = \mathbb{E}[(-1)^{\langle\alpha,Y\rangle}]\), with values in \([-1,1]\). This is the expectation normalization, not a factor \(2^{-m}\) in front of the sum.

**Plancherel.** Character orthogonality \(\sum_y \chi_\alpha(y)\chi_\beta(y) = 2^m\mathbf{1}_{\alpha=\beta}\) gives
\[\sum_y p(y)^2 = 2^{-m}\sum_\alpha\widehat{p}(\alpha)^2.\]
Splitting off \(\widehat{p}(0)=1\) gives the collision excess \(2^{-m}\sum_{\alpha\neq 0}\widehat{p}(\alpha)^2\). The note’s chi-square
\[\chi^2(p\|U_m) := 2^m\sum_y\bigl(p(y)-2^{-m}\bigr)^2 = \sum_{\alpha\neq 0}\widehat{p}(\alpha)^2\]
matches that identity. Cauchy–Schwarz \((\sum_y |p-u|)^2 \le 2^m\sum_y(p-u)^2\) is exactly \(4\,\mathrm{TV}^2 \le \chi^2\).

**Theorem 1(1).** Distinct coordinates of a uniform string are uniform, so the fixed-word indicator has advantage \(|\Pr[W_I=w]-2^{-k}|\) and total variation is at least that large. Correct.

**Theorem 1(2), parity factor \(1/2\).** For \(\alpha\neq 0\), uniformity of the parity bit under \(U_\ell\) is the bijection that flips a support coordinate. Under \(p\),
\[\widehat{p}(\alpha) = 1 - 2\Pr[\langle\alpha,Y\rangle=1],\]
so the Boolean distinguisher \(\mathcal{A}(y)=\langle\alpha,y\rangle\) has advantage exactly \(\tfrac12|\widehat{p}(\alpha)|\). The same identity is the total-variation lower bound, because
\[\sum_y\bigl|p(y)-2^{-\ell}\bigr| \ge \Bigl|\sum_y\bigl(p(y)-2^{-\ell}\bigr)(-1)^{\langle\alpha,y\rangle}\Bigr| = |\widehat{p}(\alpha)|\]
and the uniform character sum vanishes. Equality \(\mathrm{Adv}=\mathrm{TV}=\tfrac12\) at \(|\widehat{p}|=1\) and stretch \(1\) is attained by Construction 1B: the map is injective, the image has index 2, and the appended parity is identically the checked linear form. Independent recomputation for \(k\in\{2,6\}\) gave \(\widehat{p}(\alpha_k)=1\), image size \(64\), and every mask of weight at most \(k\) equal to 0.

**Pinsker, nats versus bits.** The proof (lines 93–94) states the inequality in nats:
\[D_{\mathrm{KL}}(Q\|R)\ge 2\,\mathrm{TV}(Q,R)^2,\]
with the note’s total variation \(\mathrm{TV}=\sup_E|Q(E)-R(E)|=\tfrac12\|Q-R\|_1\). That constant 2 is the natural-log constant. In bits the sharp constant is \(2/\ln 2\approx 2.885\), not 2. The proof uses the nats form and does not drop or double a logarithm.

The chain applies data processing to the deterministic parity map, then Pinsker to the Bernoulli marginal, whose total variation equals the parity advantage \(\tfrac12|\widehat{p}|\) exactly:
\[D_{\mathrm{KL}}(p\|U_\ell)\ge D_{\mathrm{KL}}(\mathrm{Bern}\|\mathrm{Unif}_1)\ge 2\Bigl(\tfrac12|\widehat{p}|\Bigr)^2 = \tfrac12\widehat{p}^2.\]
The arithmetic \(2\cdot\tfrac14=\tfrac12\) is correct. Numerically, Construction 5B has \(|\widehat{p}(1111)|=\tfrac12\), so the bound is \(\tfrac18=0.125\) nats. The law and its parity marginal have the same divergence here, and the natural-log KL is \(\ln 2 - h_2(1/4)\approx 0.130812\ge 0.125\). The displayed bound is the nats bound.

**Theorem 1(3)–(4).** Non-negligible is the correct negation of negligible (a polynomial lower bound on an infinite set of lengths). Any Boolean test, including a word-count threshold, has advantage at most total variation. Both are correct. Word-count advantages in Section 3 are finite certificates, not closed forms.

**Support-size barrier (line 38).** For a function \(\{0,1\}^n\to\{0,1\}^\ell\) with \(\ell\ge n+1\),
\[\mathrm{TV}\ge 1-\frac{|S|}{2^\ell}\ge 1-2^{n-\ell}\ge\tfrac12.\]
Each step has the right direction. Constructions 1A, 1B, 3A, and 3B are injective, so the bound is exact: \(15/16\), \(1/2\), \(3/4\), and \(1/2\). Constructions 2A and 2B meet the 8-to-10 floor \(3/4\) and are strictly above it (\(891/1024\) and \(395/512\)).

**Theorem 2(1).** The \(k\)-wise argument is correct. A \(k\)-set that avoids the parity coordinate is a block of seed bits. A \(k\)-set that includes it leaves at least one bit of the length-\(k\) parity support free, and that bit uniformizes the output parity. The breaking mask has coefficient 1, so the advantage is \(1/2\). Injectivity gives \(\mathrm{TV}=1/2\). The linear-code parenthetical is the standard dual-distance criterion: a parity-check matrix of minimum distance \(k+1\), used as a generator matrix, has every \(k\) columns independent and has a dual word, hence a parity test of advantage \(1/2\) and a subspace test of advantage \(1-2^{n-\ell}\). The Reed–Solomon example is \(k\)-wise at bit level because \(k\) uniform field symbols determine \(rk\) uniform bits. Minor m4 is only the stated bit-complexity.

**Theorem 2(2).** A full-rank \(m\times n\) matrix is surjective, fibers have size \(2^{n-m}\), and \(h_A(U_n)=U_m\). Every nonzero kernel vector is a collision for every input. For \(A=[I_m\mid B]\) the preimage \((y,0^{n-m})\) is immediate. Construction 4 matches: every fiber has size 16, \(\mathrm{TV}=0\), \(\mathrm{Coll}=1/16\), \(\mathrm{Coll}_{\neq}=1/17\), \(|\ker A|=16\), the displayed vector \((1,1,0,1,1,0,0,0)\) is in the kernel, and \(h_A(y)=y\) for every \(y\in\{0,1\}^4\).

**Theorem 3.** With-replacement collision probability equals \(\sum_y p(y)^2\), hence \(2^{-m}\sum_\alpha\widehat{p}(\alpha)^2\), with equality to \(2^{-m}\) if and only if every nonzero Walsh coefficient vanishes. Counting ordered pairs gives
\[2^{2n}\mathrm{Coll}(h) = 2^n + 2^n(2^n-1)\mathrm{Coll}_{\neq}(h),\]
so
\[\mathrm{Coll}_{\neq}(h)=\frac{2^n\mathrm{Coll}(h)-1}{2^n-1}.\]
Substituting the Plancherel expansion produces the displayed coefficient \(2^{n-m}/(2^n-1)\) on \(\sum_{\alpha\neq 0}\widehat{p}(\alpha)^2\). The script’s count \(\sum_y c_y(c_y-1)/(2^n(2^n-1))\) is the same quantity. Both formulas were recomputed from the multiplicity vectors of Constructions 5A and 5B and agree with the note.

## 3. Constructions, recomputed independently

The script was not imported. Each map below was reimplemented from the note and enumerated over the full seed space, with Walsh coefficients taken from the character sum \(\sum_y c_y(-1)^{\langle\alpha,y\rangle}\).

| ID | Independent result | Note |
| --- | --- | --- |
| C1A | image \(16\); mask `11001000` has \(\widehat{p}=1\); \(15\) masks equal to \(+1\) and the other \(240\) nonzero masks equal to \(0\); \(\mathrm{TV}=15/16\). The recurrence \(y_t=y_{t-4}\oplus y_{t-3}\) has characteristic polynomial \(x^4+x+1\) and period \(15\) on nonzero states. | matches |
| C1B, \(k=2\) and \(k=6\) | \(\widehat{p}(\alpha_k)=1\), image \(64\), no nonzero Walsh coefficient of weight \(\le k\) | matches |
| C2A | \(\Pr[y_0=0]=133/256\), \(\Pr[(y_0,y_1)=00]=41/128\), \(\Pr[(y_0,y_1,y_2)=000]=13/64\); `#0≥7` is \(67/256\) against \(176/1024=11/64\), advantage \(23/256\); `#00≥4` is \(93/256\) against \(217/1024\), advantage \(155/1024\); maximum Walsh numerator \(150\), so \(\|\widehat{p}\|=75/128\) at mask `0010000011`; \(\mathrm{TV}=891/1024\) | matches |
| C2B | the \(77\) seeds with \((y_0,y_1)=00\) are exactly the runs \(x\in[0,25]\), \([51,76]\), \([103,127]\), of lengths \(26+26+25\); \(\widehat{p}(110\ldots0)=13/64\); `#00≥4` advantage \(119/1024\); maximum \(\|\widehat{p}\|=15/32\) at `1001000011` (weight 4); all ten marginals are \(128/256\); \(\mathrm{TV}=395/512\) | matches |
| C3A | injective; \(28/28\) pairs uniform; exactly \(12\) nonzero masks, each of magnitude \(1/2\); weights \(\{3:2,4:4,5:2,6:2,7:2\}\); signs on the round-1, round-2, and coupled families are \(+\tfrac12,+\tfrac12,+\tfrac12,-\tfrac12\) | matches |
| C3B | injective; \(0\) failing triples among \(\binom{8}{3}=56\); nonzero spectrum `11100001`, `11110001`, `11101001` at \(+\tfrac12\) and `11111001` at \(-\tfrac12\) | matches |
| C4 | uniform fibers, kernel \(16\), displayed kernel vector hashes to \(0\), every input collides with its translate, every short preimage recovers | matches |
| C5A | counts \(20\) (residues \(0..8\)), \(19\) (residues \(9..12\)), \(0\) (digests \(13,14,15\)); \(\mathrm{TV}=3/16\); \(\mathrm{Coll}=1261/16384\); excess \(237/16384\); \(\mathrm{Coll}_{\neq}=399/5440\); \(\chi^2=237/1024\) | matches; these four fractions also follow from \(256=19\cdot 13+9\) with no seed loop |
| C5B | one nonzero coefficient, \(\widehat{p}(1111)=\tfrac12\); every word of length \(1,2,3\) uniform; full support; \(\mathrm{TV}=1/4\); \(\mathrm{Coll}=5/64\); \(\mathrm{Coll}_{\neq}=19/255\) | matches |

The \(26+26+25\) split on line 161 is the three intervals above, not an unexplained sum.

## 4. Script audit

Run on Windows CPython 3.13.13, with no WSL:

```text
python -B scripts/phase29_toy_crypto_distinguishers.py
python -B scripts/phase29_toy_crypto_distinguishers.py --check-note
```

Both exited **0**. `--check-note` reported `Verified 14 [exact] lines and 3565 exact checks`. The summary line is

```text
C1=2270, C2=77, C3=740, C4=370, C5=107, AST=1 (31 functions, 0 excluded, ZERO floats), TOTAL [exact] checks=3565
```

and \(2270+77+740+370+107+1=3565\). That is the line recorded in the note.

An independent `ast` walk of the script found 31 module-level functions and no float or complex constants, no true-division nodes, no `float`/`complex`/`round` calls, and no `math` attributes. Nested functions are inside those 31 bodies and were walked. Total variation, collision probabilities, and the chi-square statistic are integer or `Fraction` quotients. The fast Walsh–Hadamard transform is the unnormalized butterfly in the same bit order as `popcount(α ∧ y) mod 2`; inversion `FWHT(FWHT(c))=2^m c` is checked on every profile, and Constructions 1A, 3B, 4, and 5A also compare it with the direct character sum. Decimal strings in the transcript come from integer half-to-even rounding in `fmt_dec`, and the 14 transcript lines match a fresh run.

## 5. Findings

### Minor m1 — discrepancy-rate citation bundled with kernel verification

Note line 4. The sentence says α(2, 3) has “a kernel-verified proof of full normality and an explicit discrepancy rate” and cites ST-11 and ST-28 together. ST-11 is a Lean normality theorem. ST-28 is registered `lean+paper`: the rate is a written deduction from Lean denominator bounds plus external inputs (Vandehey’s exponential-sum estimate and the Erdős–Turán inequality). The min-entropy claim does not use the rate. The citation should name ST-11 for kernel-verified normality and ST-28 for the Lean-supported discrepancy bound.

### Minor m2 — “algebraic Walsh spectra” covers a searched spectrum

Note lines 9–10. Theorems 1–3, the linear spectra of Constructions 1 and 4, the AND-gate spectra of Constructions 3 and 5B, the one-bit count for Construction 2A, and the multiplicity formulas for Construction 5A are paper derivations. Construction 2’s maximum Walsh masks (`0010000011` at \(75/128\), `1001000011` at \(15/32\)), its contiguous 2-bit and 3-bit maxima, and both word-count advantages are outputs of the exhaustive search. They are certified by the finite transcript. Line 9 should not list those searched values as algebraic derivations for every construction in 1–5.

### Minor m3 — blueprint parity predicate is a `Prop`

Note lines 265–266. `Finset.filter` requires `α → Bool`. The predicate is written with propositional `= 1`, so the definition does not elaborate. The intended bit test is `== 1` or `decide (... = 1)`. Section 4 already says the bridge is neither compiled nor kernel-verified, and the surrounding lemmas are the right statements. This is a syntax defect in the specification, not a false identity.

### Minor m4 — dense membership is not \(O(\ell n)\)

Note line 107. For a rank-\(n\) generator the subspace test has advantage exactly \(1-2^{n-\ell(n)}\). After a parity-check matrix of size \((\ell-n)\times\ell\) is known, a dense syndrome costs \(\Theta(\ell(\ell-n))\) bit operations, which is coarser than \(O(\ell n)\) when the stretch is an arbitrary polynomial. The test remains polynomial-time, and the advantage is unchanged. The certified attacks in Constructions 1–5 do not use this bound.

## 6. Disposition

**ACCEPT.** Critical: 0. Major: 0. Minor: 4 (m1–m4).

The inequalities, the Walsh normalization, Plancherel, the parity factor \(1/2\), Pinsker’s inequality in nats, the distinct-pair collision formula, and the support-size total-variation barrier were checked and hold. The finite transcript matches a fresh Windows run and matches independent full-space recomputations of every construction.

Script exit code: **0**.

SHA-256 of the audited files, taken before this review was written:

| File | SHA-256 |
| --- | --- |
| `notes/phase29/cryptographic-distinguisher-scope.md` | `1a717e6b4e73db20c78387b7a1c78373bc3206f1d3f9d95ff5ef5290fa506c2a` |
| `scripts/phase29_toy_crypto_distinguishers.py` | `9440ee9d638419ca9784b30a65e9fca8fef7e7395a23e7929509a2dfacb47111` |

**Cross-model review is not independent human peer review.**
