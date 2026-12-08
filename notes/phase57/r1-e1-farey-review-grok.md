# R1-E1-FareyPaper-Grok · Review of the Farey multiplier draft and the E1 literature audit

**Reviewer:** R1-E1-FareyPaper-Grok (xAI Grok 4.7), cross-provider audit of `W1-E1-FareyPaper` (Sonnet).
**Targets:** [w1-e1-farey-lit-audit-sonnet.md](w1-e1-farey-lit-audit-sonnet.md), [paper.tex](../../papers/candidate-r-farey-multipliers-v1/paper.tex), [references.bib](../../papers/candidate-r-farey-multipliers-v1/references.bib), [paper.pdf](../../papers/candidate-r-farey-multipliers-v1/paper.pdf).
**Cross-checks:** [Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean) (`exists_mul_word_recurrent_farey_sharp`, `wordAt_base_mul`), [SimpleNormalityKernel.lean](../../NormalityChecker/SimpleNormalityKernel.lean) (`wordAt`), [Basic.lean](../../NormalityChecker/Basic.lean) (`shift`), [phase56_w1_w_neon.py](../../scripts/phase56_w1_w_neon.py), [candidate-p v4](../../papers/candidate-p-quadratic-binary-digits-v4/paper.tex) lines 46, 129, and 636–643, [PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v4/PRIORITY_AND_READINESS.md) line 7, and [Phase56Quadratic2320.lean](../../NormalityChecker/Phase56Quadratic2320.lean).
**Scope:** The uniform left-neighbourhood lemma, the empty bridge, orbit connectivity, band separation and no-wrap, the endpoint cylinders, the quantifier order of Theorems A–D and the joint-multiplier corollary, the eight effective bounds, the Lean signature, the evidence labels, the priority ledger and the Dubickas normalization notes, and the PDF receipt. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept with minor fixes.**

The four theorems, the corollary, and the eight closed forms survive re-derivation. The Lean signature matches the source. Priority stays Open, and the inaccessible sources are flagged. Three Minor fixes are local: one false caption sentence, one false orbit-transitivity sentence in the audit note, and one false ratio annotation for the base-16 Fermat pair. No Critical or Major finding.

| # | Severity | Where | Finding |
| --- | --- | --- | --- |
| 1 | Minor | `paper.tex` Table 1 caption | The minimum is \(q_2-(b-1)s_1\) on the row \((s_1,s_2)=(3,5)\), and \(q_1-(b-1)s_2\) on the other seven rows. The printed formulas are the correct minima. |
| 2 | Minor | Audit note §1.3 item 8 | \(O_i\) is the set of units modulo \(s_i\). It is one \(\langle b\rangle\)-orbit only when that subgroup is the full unit group. For the table modulus \(1021\) in base \(2\), the order is \(340\) and \(\varphi(1021)=1020\). |
| 3 | Minor | Audit note §1.2, base \(16\), \((257,65537)\) | The integers \(15859697\) and \(268435697\) are the correct minima. The cell “≈ 0.004 above \(Q\)” is the wrong column and is false at \(L=6\). |
| 4 | Nit | Audit note §1.3 item 13 | `wordAt` is `SimpleNormalityKernel.lean` line 65. `shift` is `Basic.lean` line 15. The displayed formulas are the source definitions. |
| 5 | Nit | Audit note §1.3 item 9 | Descent denominators \(q_i/b^k<Q\) meet the circle at distance \(1/d\). The no-wrap control is the offset bound \(\mu_d<1/(dM)\le\{ \rho\}\), which the same item and the paper both give. |
| 6 | Nit | `paper.tex` §5 | \(\lceil 16\cdot 2^L/7\rceil-1\) equals \(2^{L+1}\) at \(L=1\) (both are \(4\)) and is strictly larger for \(L\ge 2\). In every case it stays too large to prove \(M<2^{L+1}\). |
| 7 | Nit | `paper.tex` remark after Theorem B; audit note §1.3 item 12 | The example \(b=4\), \(L=3\), \((5,29)\) has \(r_2=3\), so it sits at \(L=\max r_i\), outside the theorem’s hypothesis \(L>\max r_i\). Direct substitution still gives \(Q=64\ge 58\) and \(M=-8\). |
| 8 | Nit | Build receipt | `SOURCE_DATE_EPOCH=1796601600` is 2026-12-07 00:00:00 UTC. The PDF dates match that instant. The title page says 8 December 2026. |

## 1. Left neighbourhoods, the bridge, and the bands

Lemma (left neighbourhoods). For a reduced \(\rho=u/d\) with \(2\le d<Q\), every forbidden start \(j/m<\rho\) satisfies \(\rho-j/m\ge 1/(dm)\), so the half-open arc \([j/m,\,j/m+1/(mQ))\) ends at or before \(\rho-(Q-d)/(dmQ)\). Since \(m\le M\) and \(d<Q\), that endpoint is at most \(\rho-\mu_d\) with

\[
\mu_d=\frac{Q-d}{dMQ}.
\]

Starts at or to the right of \(\rho\) miss \((\rho-\mu_d,\rho)\). The bound uses only that \(um-jd\) is a positive integer, so it is uniform in whether \(d\) divides \(m\). This is the lemma printed in §3.

On the orbit denominators \(d=s_i\), the same \(\mu_{s_i}\) is strictly larger than both comparison quantities used in the write-up. With \(c_i=1/(s_i q_j)\), \(Q\ge 2s_i\), and \(M\le q_j-(b-1)s_i-1\le q_j-4\),

\[
\mu_{s_i}>\frac{c_i}{2}\cdot\frac{q_j}{q_j-1},\qquad \frac{c_i}{b}\Bigl(1+\frac{1}{q_j}\Bigr)<\mu_{s_i}.
\]

The second comparison is the one the return map needs: an offset at most \((c_1+\delta_2^+)/b\) stays inside the safe neighbourhood. Both inequalities were evaluated at the first admissible \(L\) of every Table 1 row; each was strict. Descent denominators \(d_{i,k}=q_i/b^k\) lie in \([s_i,q_i/b]\subset[3,Q)\), and \(\mu_d\) decreases in \(d\), so \(b^{t_i}\delta_i^+<\mu_{q_i/b}\) controls every intermediate offset.

Empty bridge. Adjacent Farey fractions \(p_i/q_i\) and \(a_j/s_j\) have determinant \(1\), so no start of denominator \(m\le M<q_i\) lies strictly between them. A start to the left has \(\Delta=p_im-jq_i\ge 1\). If \(1\le\Delta\le b-1\), then \(m=q_i-\Delta s_j\ge q_i-(b-1)s_j>M\). If \(\Delta=b\), then \(b\mid q_i\) and \(\gcd(p_i,b)=1\), so \(b\mid m\), which is excluded from \(F\). Thus \(\Delta\ge b+1\). Because \(q_i<bQ\), the forbidden arc ends strictly more than \(1/(mq_i)\ge 1/(Mq_i)\) before \(p_i/q_i\). The open interval in the lemma is therefore empty of \(F\). For \(0\le j\le m-1\), \(j/m+1/(mQ)<1\), so these arcs do not wrap through \(0\).

Connectivity. Reducing \(a_2q_1-s_2p_1=1\) modulo \(s_1\) gives \(\gamma_1\equiv -s_2^{-1}\). The normalisation \(a_1q_2\equiv 1\) then gives \(a_1\equiv -\gamma_1 b^{-t_2}\). Since \(-1\in\langle b\rangle\), some \(h_1\) carries \(\gamma_1/s_1\) to \(a_1/s_1\). The symmetric step produces \(h_2\). Each \(\gamma_i\) is a unit, \(P_i=\mathrm{ord}_{s_i}(b)\ge 2\) because \(s_i\ge 3\), and the construction travels only along that one orbit. It does not need \(\langle b\rangle\) to be all of \((\mathbb Z/s_i\mathbb Z)^\times\). Every table modulus satisfies \(\gcd(s_i,b)=1\) and \(-1\in\langle b\rangle\); the orders were recomputed, including \(\mathrm{ord}_{1021}(2)=340\).

Bands. The four upper bounds on \(\delta_i^+\) in (small) are positive, so a positive choice exists. Powers of \(b\) make the waiting times \(m_i\) and the lower offsets \(\delta_i^-\) exist. For \(P_1\ge 2\) and \(b\ge 2\), \(b^{-P_1}\le 1/4\) and \(\delta_2^+\le c_1/q_2\), hence

\[
(c_1+\delta_2^+)b^{-P_1}\le\frac{c_1(1+1/q_2)}{4}<c_1\le c_1+\delta_2^-.
\]

The closed bands \(K_0\) and \(K_1\) are disjoint and sit inside \(\overline W\). Along each piece the offset stays below the corresponding \(\mu_d\), so \(T_b(\rho-\varepsilon)=T_b\rho-b\varepsilon\) with no passage through \(0\). The two pull-backs are disjoint closed intervals mapped affinely onto \(\overline W\), and the nested-interval argument produces \(2^{\aleph_0}\) irrationals whose forward orbits miss \(F\).

Endpoints. The cylinder \(0^L\) is \([0,1/Q)\). Avoiding \(F\) keeps every \(b\)-free multiple out of that cylinder, and a factor \(b^v\) only shifts the place. For irrational \(y\), \(\{m(1-y)\}=1-\{my\}\) and \(\{my\}\ne 1/Q\), so \(\{my\}\ge 1/Q\) moves the mirror orbit strictly below \(1-1/Q\). The mirror therefore misses \([1-1/Q,1)\), the cylinder of \((b-1)^L\). On the upper side the argument uses the open cylinder \((w/Q,(w+1)/Q)\). That interval has length \(1/Q\), contains neither representative of \(0\), and must contain some \(my\) with \(1\le m\le M\) once the maximal gap is strictly less than \(1/Q\). The words \(w=0\) and \(w=Q-1\) need no separate case.

The case \(M\le 0\) is vacuous for the lower bound, since \(M_{\mathrm{opt}}\ge 1\). The printed example \(b=4\), \(L=3\), \((5,29)\) gives \(M=-8\). Here \(r_2=3\), so \(L=\max r_i\) sits just outside the theorem’s strict hypothesis \(L>\max r_i\); the direct values \(Q=64\ge 58\) and \(M=-8\) are still right (Nit 7).

## 2. Quantifiers

Theorem A is \(\forall(b,L,w,x)\,\exists m\). The bound is \(1\le m\le b^{L+1}-b-1\), and therefore \(M_{\mathrm{opt}}(b,L)\le b^{L+1}-b-1\). Equality at \((2,1)\) is the definition together with that cap: the cap equals \(1\).

Theorem B’s effective half is \(\exists x\,\forall m\) below the stated minimum, for the single words \(0^L\) and \((b-1)^L\). That yields \(M_{\mathrm{opt}}\ge\min(q_1-(b-1)s_2,\,q_2-(b-1)s_1)\). The limit uses primes \(p_1\mid b^2+1\) and \(p_2\mid b^4+1\). Their gcd divides \(2\), both may be taken odd, and Hensel’s step for odd \(p\) lifts \(b^k\equiv -1\) from \(p^a\) to \(p^{a+1}\). Dirichlet approximation then fixes \(s_i=p_i^{a_i}\) with ratio \(>1-\varepsilon\) before \(L\to\infty\), so the liminf is at least \(1-\varepsilon\). Theorem A supplies the limsup \(1\).

Theorem C is a statement about the trapping cap \(M_{\mathrm{Farey}}^{\mathrm{irr}}\), with \(M\ge Q\) built into the definition. The three-gap lengths, the small-centre radii \(E_s\le 1/(bQ)\), the identity \(E_s=1/(2Q)\) for \(b=2\), and the binary overlap at \(M_0=2Q-3\) were re-derived. The general obstruction \(M\le b(Q-2)\) has numerator gap at least \(b\). For \(b=2\) the same overlap shows that every cap \(M\le 2Q-3\) fails, while \(M=2Q-2\) is trapping, so the threshold is exactly \(2Q-2\).

Theorem D is a finite certificate. Corollary 1 applies Theorem A at \(L=b^N+N-1\) to one word that contains every length-\(N\) block. Then \(L+1=b^N+N\), and the multiplier bound is \(b^{b^N+N}-b-1\). The quantifier is \(\forall x\,\exists m\,\forall w\), the single-multiplier form. It is a Lean-supported paper proof: the kernel supplies the long-word multiplier, and the factorisation into length-\(N\) blocks is the paper step.

These five statements have different quantifier order. The effective lower bound and the universal upper bound are compatible on every row checked below.

## 3. The eight bounds

For each row, \(r_i\) is the unique integer with \(b^{r_i-1}<s_i<b^{r_i}\), \(q_i=s_i b^{L-r_i+1}\), and the theorem’s minimum is \(\min(q_1-(b-1)s_2,\,q_2-(b-1)s_1)\). The hypothesis \(Q\ge 2\max s_i\) holds at the printed threshold and fails at the previous integer. The closed form equals that minimum for every admissible \(L\), and the first value is the evaluation at that threshold.

| \((b;s_1,s_2)\) | \(L\ge\) | Active side | Closed form | First value | \(Q\ge 2\max s\) at \(L-1\) |
| --- | --- | --- | --- | --- | --- |
| \((2;3,5)\) | \(4\) | \(q_2-(b-1)s_1\) | \(\tfrac54\cdot 2^L-3\) | \(17\) | fails (\(8<10\)) |
| \((2;27,29)\) | \(6\) | \(q_1-(b-1)s_2\) | \(\tfrac{27}{16}\cdot 2^L-29\) | \(79\) | fails |
| \((2;59,61)\) | \(7\) | \(q_1-(b-1)s_2\) | \(\tfrac{59}{32}\cdot 2^L-61\) | \(175\) | fails |
| \((2;1019,1021)\) | \(11\) | \(q_1-(b-1)s_2\) | \(\tfrac{1019}{512}\cdot 2^L-1021\) | \(3055\) | fails |
| \((3;7,25)\) | \(4\) | \(q_1-(b-1)s_2\) | \(\tfrac73\cdot 3^L-50\) | \(139\) | fails |
| \((3;25,79)\) | \(5\) | \(q_1-(b-1)s_2\) | \(\tfrac{25}{9}\cdot 3^L-158\) | \(517\) | fails |
| \((4;13,61)\) | \(4\) | \(q_1-(b-1)s_2\) | \(\tfrac{13}{4}\cdot 4^L-183\) | \(649\) | fails |
| \((5;17,23)\) | \(3\) | \(q_1-(b-1)s_2\) | \(\tfrac{17}{5}\cdot 5^L-92\) | \(333\) | fails |

Odd prime factors of \(b^2+1\) and \(b^4+1\) for \(b\in\{2,3,4,5,7,8,9,16\}\) are \((5,17)\), \((5,41)\), \((17,257)\), \((13,313)\), \((5,1201)\), \((5,17)\), \((41,17)\), and \((257,65537)\), with orders \(4\) and \(8\).

The binary comparison table matches these formulas and the Phase 55 column \(\lceil 16\cdot 2^L/7\rceil-1\), which is \(4,9,18,36,73,146,292,585\). The Theorem A column \(2^{L+1}-3\) is \(1,5,13,29,61,125,253,509\). The best Table 1 entry at each \(L\le 8\) is \(17,37,79,187,411\) for \(L=4,\ldots,8\).

## 4. Lean signature and the finite certificate

The declaration at `Phase56ClassicalRecurrence.lean` lines 827–830 is

```text
theorem exists_mul_word_recurrent_farey_sharp {b L w : ℕ} (hb : 2 ≤ b) (hL : 1 ≤ L)
    (hw : w < b ^ L) {x : ℝ} (hx : Irrational x) :
    ∃ m : ℕ, 0 < m ∧ m ≤ b * b ^ L - b - 1 ∧ m < b ^ (L + 1) ∧
      ∃ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n = w
```

The audit note quotes that signature, including the Unicode quantifiers. The paper’s verbatim block is the ASCII transcription its legend describes (`N`, `R`, `<=`, `exists`, `/\`, and “exists-frequently”). `wordAt b L x n` is \(\lfloor b^L\cdot\mathrm{shift}(b,x,n)\rfloor_+\), and `shift` is the fractional part of \(b^n x\). `wordAt_base_mul` is the identity printed in the paper: a factor \(b\) advances the place by one. The kernel proof discards the single multiple \(M=b(Q-1)\) by that identity and returns \(Q-1\). The paper’s route, \(b\mid M\) so the \(b\)-free part is at most \(M-1\), gives the same cap.

`python -I -B scripts/phase56_w1_w_neon.py` exited 0 with `TOTAL_EXACT_CHECKS=131901` and `FAILURES=0`. The receipt includes the tie set \(\{0,19,44,63\}\) at \(M_{\mathrm{opt}}(2,6)=89\), the code-\(0\) list \(1,3,7,17,41,89,195,419\), the witness \(18\cdot 224-139\cdot 29=1\) and \(139\cdot 195\equiv 1\pmod{224}\), the alignment \(M_{\mathrm{opt}}(4,1)=6>3=M_{\mathrm{opt}}(2,2)\), and the four non-binary trapping caps \(5,22,10,57\). Those are the statements of Theorems C and D. The odd plateau identities \(\tfrac32\cdot 2^L-7\) and \(\tfrac74\cdot 2^L-29\) match \(17,41,89\) and \(195,419\).

## 5. Evidence labels

| Statement | Label in the draft | Assessment |
| --- | --- | --- |
| Theorem A, including the cap \(b^{L+1}-b-1\) | Kernel-verified | Matches `exists_mul_word_recurrent_farey_sharp`. Zero external inputs in the statement. |
| Theorem B, limit and closed forms | Paper proof | The argument in §3 is a paper proof. One finite check of \((s_i,-1\in\langle b\rangle)\) feeds each closed form. |
| Table 1 numbers and Theorems C–D instances | Finite certificate | The repository verifier covers the printed caps, the binary catalogue, and the sampled horseshoes. |
| Corollary | Lean-supported paper proof | Kernel bound for one long word, paper recognition of a de Bruijn factorisation. |
| Literature comparison | External input | Primary texts are cited as read or unread exactly as the access log says. |
| Priority | Open | §5 withholds an unconditional novelty claim. The evidence table says Open. |

Conditional is named in the label glossary and is unused, which is accurate: no theorem in this draft is conditional. Finite measurements are kept inside Theorems C and D and the table. They are not used to upgrade the limit. The draft states that it says nothing about normality or a named constant, and that no benchmark status changes.

## 6. Literature priority and the quadratic manuscript

The audit note marks priority Open in §2.4 and tells submission text to wait for a human library check. The draft repeats that withhold in the status box, in §5, and in the evidence table. The searched-source table flags the inaccessible items: the Szüsz–Volkmann 1983 primary text (unread; the 1982 Oberwolfach abstract is the text actually used), the Dubickas PDF at `doiserbia.nb.rs` (unreachable locally and from Hail), MathSciNet (not searched), and Google Scholar (not searched). The matwbn copy of Berend–Boshernitzan returned HTTP 403; the note uses the bibliotekanauki.pl copy and says so. Secondary web summaries are marked as leads rather than evidence.

The draft’s Berend–Boshernitzan Theorem 3.3 is the printed form, an odd integer \(g\ge 5\), with bound \(\tfrac32(g-1)\). Bugeaud’s Theorem 8.13 is quoted as the lower bound \(b^n-1\) and the non-prime-power asymptotic, which is the correction the note requests. The upper-bound question after Example 3.1 is identified as an upper-bound question, and the draft records that the repository’s earlier cap \(b^{L+1}-1\) already gives \(M<b^{L+1}\) for \(b\ge 3\).

Against `papers/candidate-p-quadratic-binary-digits-v4/paper.tex`, which this track did not edit:

- Lines 636–643 are the Phase 51 list. Line 638 still headlines \(\sqrt{21798/10000}>1.476414\), and line 643 calls that the unconditional statement for both digits of \(\sqrt 2\). The abstract, line 46, and the Phase 56 declarations `sqrt_two_binary_digits_strict_23_20` and `golden_ratio_binary_digits_strict_23_20` use \(\sqrt{23/10}>1.516575\). The old sentence remains true and is superseded. The note’s finding is accurate.
- Line 129 cites Dubickas’s Theorem 3 for the eventual bound \(\sqrt{2N}-2\) and a limsup of at least \(\sqrt{8/\pi}\). `PRIORITY_AND_READINESS.md` line 7 cites the same theorem, the strict form \(C_1(N;\sqrt d)>\sqrt{2N}-2\), and page 348. The note correctly leaves those primary-text details unverified. This review also did not retrieve that PDF.
- The quoted Lean statements match `Phase56Quadratic2320.lean` lines 2232–2247: `finite_additive_two_basis_23_20_unconditional` has only the covering hypothesis, and both digit theorems take `RidoutDyadic` as a hypothesis for both \(e<2\). Candidate P v4 does not state the finite \(10/23\) bound.
- Integer comparison gives \(\sqrt{21798/10000}=1.47641457\ldots>1.476414\), \(\sqrt{23/10}=1.51657508\ldots\), \(\sqrt{585561}/500=1.53043915\ldots\), \(\sqrt{8/\pi}=1.59576912\ldots\), and \((40\sqrt 3)^{-4/5}/(6\sqrt{8/\pi}\,2^{3/5})=0.00232147\ldots>1/480\). The note’s decimals agree.

## 7. Artifact hygiene

HEAD is `4b81542`, branch `research/phase-57-classical-digit-distribution`. `papers/manifest.toml`, `papers/SHA256SUMS`, `docs/registry`, `NormalityChecker`, and every previously tracked `papers/*` directory are clean against that commit. The new draft directory is untracked. No commit was made.

| File | SHA-256 | Size |
| --- | --- | --- |
| `paper.tex` | `58a1be7b0dbc3cfc274caadc7dc942a037caeb21418ba8f297d1a573711ccdda` | 37,499 bytes, LF |
| `references.bib` | `b3c6930653d631adac8df7acbbd8702390e07caf179380910a634205261b10df` | 3,226 bytes, LF |
| `paper.pdf` | `26a7c5ce3a76f30d3eb206447e3c56e4deb30ac734f6012348e29bf32b5a8c58` | 482,584 bytes |

The PDF is `%PDF-1.7`, with one `startxref`, one `%%EOF`, and a Flate xref of 380 objects that decompresses. The page tree has `/Count 10`, split into subtrees of 6 and 4 leaves. Every MediaBox is `[0 0 612 792]`. Info records producer pdfTeX 1.40.29, author Christopher Anderson, the paper’s title, and creation and modification dates `D:20261207000000Z`. The compressed text stream of the caption contains the sentence corrected in Finding 1, so the PDF matches this `paper.tex`.

The embedded Appendix A scripts were not executed here. Their closed forms, group hypotheses, and bridge minima were recomputed independently, and the repository verifier above was replayed.

Cross-provider AI review is not independent human peer review.
