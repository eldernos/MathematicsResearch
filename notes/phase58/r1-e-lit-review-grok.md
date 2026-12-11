# R1-E-Lit · Phase 58 Wave I Track E literature audit (Grok)

**Reviewer:** R1-E-Lit-Grok (Grok 4.7, xhigh), cross-provider adversarial review of `W1-E-LitAudit`.
**Audited file:** [w1-e-lit-audit-sonnet.md](w1-e-lit-audit-sonnet.md). This review does not edit that file.
**Cross-checks:** [w1-c-allradix-quad-sol.md](w1-c-allradix-quad-sol.md), [w1-a2-quadratics-words-deg-astra.md](../phase51/w1-a2-quadratics-words-deg-astra.md), [w1-a2-log2-decomp-opus.md](../phase50/w1-a2-log2-decomp-opus.md), [classical.md](../phase18/classical.md), [PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v5/PRIORITY_AND_READINESS.md), [w1-e1-farey-lit-audit-sonnet.md](../phase57/w1-e1-farey-lit-audit-sonnet.md), [w2-ex-quad-ab-astra.md](../phase57/w2-ex-quad-ab-astra.md), [open-problems.toml](../../docs/benchmarks/open-problems.toml), [occurrence-benchmarks.toml](../../docs/benchmarks/occurrence-benchmarks.toml). Primary text re-read for this review: Vandehey, arXiv:1711.01722v1 (HTML of the arXiv source); Bugeaud, *Distribution modulo one and Diophantine approximation*, CUP 2012, the text layer of the copy at `staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf`, Chapter 8. The Kaneko file `b-aryexpansion(revised).pdf` answered from `math.tsukuba.ac.jp` on this host.
**Scope:** repository cross-references, the arithmetic in §2.3, citation discipline for Vandehey Remark 7.1 and Dubickas (2019), and alignment with the completed Track C note. No benchmark status is changed. No commit.

This is a cross-provider AI review. It is not independent human peer review.

## Verdict

**Revise.**

No Critical finding. The source ledger for Vandehey, Bugeaud’s Chapter 8, the open-problem registry, and Phase 50 is usable, and the Dubickas withhold is clean. Two Major defects sit in the decision table and in the Wave III gate: the table denies a \(\sqrt N\)-scale bound the same note later records, and §§2.3 and 5.1 are aimed at the task’s pre-charge constant \(K_b\) while the completed Track C theorem is the strictly larger \(K_b^+\). A third Major sentence misstates which radix bounds `candidate-p` v5 already kernel-verifies. Those three should be repaired before Wave III treats this note as the comparison baseline. The literature reading itself does not need to be redone.

| # | Severity | Where | Finding |
| --- | --- | --- | --- |
| 1 | Major | Decision table, row 1 | The bold sentence says no published \(\sqrt N\)-scale nonzero-digit bound for a fixed base \(b\ge 3\) was found. §2.2 item 3 and §2.4 correctly record Bugeaud’s Theorem 8.5 and the Ridout refinement, which are \(\sqrt n\)-scale in every base. |
| 2 | Major | §2.0, §2.3, §5.1.5, against [w1-c-allradix-quad-sol.md](w1-c-allradix-quad-sol.md) | The audited arithmetic is the task’s \(K_b\). The completed theorem uses \(K_b^+\), equal to \(K_b\) only at \(b=2,3\) and strictly larger for every \(b\ge 4\), together with the certificate liminf \(\sqrt{\beta_2 K_b^+}\). The print list in §5.1.5 gives the smaller constants. |
| 3 | Major | §5.1 item 2 | The sentence “v5 states radix results at Paper proof/not formalized” covers two different statuses. v5 kernel-verifies the binary limsup \(\sqrt{8/\pi}\) and one weaker base-four bound. The empty-run constants are the part that is a paper proof and unformalized. |
| 4 | Minor | §2.3, base 4 | The Phase 51 column uses the direct endpoint \(\kappa_0=2/3\). The same Phase 51 note raises the base-four endpoint constant to \(1\) by binary grouping. |
| 5 | Minor | §2.3, \(b=2\) liminf | The displayed Ridout comparator \(1.48573\) is the Phase 51 Wave II threshold. v5’s own paper liminf is \(\sqrt{585561}/500\approx 1.53044\). |
| 6 | Minor | §2.2 item 7 | §9 of Vandehey’s arXiv v1 compares \(\sqrt 2\) with \(3\sqrt 2\). The note writes \(\sqrt[3]{2}\). |
| 7 | Minor | §1 and §5.2 | Theorems 8.11 and 8.13 are listed as verified primary text, and §5.2 says those pages were not re-read. The multiplier list inserts `[163]`, which is Bugeaud–Evertse, *Acta Arith.* 133 (2008), 221–250, a complexity paper, and is absent from the Phase 57 multiplier list. |
| 8 | Nit | §2.2 item 7 | The arXiv source of the integral in Remark 7.1 is `\sqrt{1/x(1-x)}`. The note’s parentheses give \(\sqrt{1/(x(1-x))}\). |
| 9 | Nit | §4.2 | “No novelty claimed” is Phase 50’s description of the joining argument in Theorem A. The same paragraph says the threshold and the sharpness in Theorem C are the new parts. |
| 10 | Nit | §4.3 | \(1-\log_4 3\approx 0.20752\) is \(\log(4/3)/\log 4\). Phase 50 also prints \(\log(4/3)\approx 0.28768\) nats and \(\approx 0.41504\) bits. |
| 11 | Nit | §3 | `EOP-13` and `EOP-14` occupy lines 380–438 of `open-problems.toml`. The note says 380–436. |
| 12 | Nit | §7 | The §2.3 table is a floating-point evaluation of exact formulas, to five decimals. The repository’s usual Finite certificate is an exact integer check. The note’s own gloss states the distinction. |

## 1. Decision table against Bugeaud’s Theorem 8.5

Row 1 asks whether Track C’s all-radix bounds are already published. The bold answer says that no published \(\sqrt N\)-scale nonzero-digit bound for fixed \(b\ge 3\) was found. The same note, §2.2 item 3, states Bugeaud’s Theorem 8.5,

\[
\mathrm{NZ}(n,\xi,b)\ge\frac1{b-1}\left(\frac{n}{2(d+1)A_d}\right)^{1/d},
\]

and the Ridout refinement with \((1-\varepsilon)/(b-1)\) in place of the effective factor, and concludes that a monic quadratic satisfies \(\liminf \mathrm{NZ}/\sqrt n\ge 1/(b-1)\).

That formula is the one in the book. For \(\sqrt 2\) in base \(2\), degree \(2\) and leading coefficient \(1\), it is \(\sqrt{N/6}\), which is the numerical consequence the book prints for \(N\ge 10^{12}\). The Ridout display on the same page is \(((1-\varepsilon)/(b-1))(n/A_d)^{1/d}\), ineffective. Theorem 8.7 is \(\mathrm{DC}(n,\xi,b)\ge(\log n)^{5/4}\) on printed page 182. The Mahler sentence is on printed page 176: Theorem 8.3 is too weak to confirm Mahler’s conjecture `[473]` that the middle-third Cantor set contains no algebraic irrational. Bibliography `[18]` is Adamczewski–Faverjon, *C. R. Acad. Sci. Paris* 350 (2012), 1–4. The note’s identifications of these four items match the book.

The repair of row 1 is to keep Bugeaud as published \(\sqrt n\)-scale prior art in every base, with constant \(1/(b-1)\) under Ridout, and to confine the “not found” claim to a constant of size \(K_b^+\) and to a Ridout-free argument of Vandehey type for \(b\ge 3\). Adamczewski–Faverjon’s constant remains unread. §2.4 already says this; the decision table should say the same thing.

## 2. Alignment with the completed Track C note

[w1-c-allradix-quad-sol.md](w1-c-allradix-quad-sol.md) defines both constants. \(K_b\) is \(b/(b-1)\) for even \(b\) and \(2b^2/((b-1)(2b+3))\) for odd \(b\). The proved bounds use

\[
K_b^+=
\begin{cases}
(3b-2)/(2(b-1)) & b\text{ even},\\
(b^2+D_b)/\bigl((b-1)(2b+3)/2+D_b\bigr) & b\text{ odd},
\end{cases}
\qquad
D_b=b^3-2(b-1)^2-1.
\]

The note states that the two agree at \(b=2,3\) and that \(K_b^+>K_b\) for every \(b\ge 4\). The theorem, with zero external arithmetic inputs, is

\[
\liminf A(N)/\sqrt N\ge\sqrt{K_b^+},\qquad
\limsup A(N)/\sqrt N\ge 2\sqrt{K_b^+/\pi},
\]

and the interval form also gives \(\liminf A(N)/\sqrt N\ge\sqrt{\beta_2 K_b^+}>\sqrt{(585561/500000)\,K_b^+}\).

The audit’s header is accurate: `notes/phase58/` was empty when that audit started, and every comparison is conditional on the task statement. The task’s \(K_b\) is the pre-charge constant still defined in Track C. The Wave III instructions in §5.1.5 are written as the constants to print, and those values are the smaller ones.

Every cell of the §2.3 table was recomputed from the printed \(K_b\) formulas. To five decimals they match, including \(\sqrt{8/\pi}=1.59577\), \(2\sqrt{12/(13\pi)}=1.08411\), \(2\sqrt{8/(7\pi)}=1.20629\), and \(4/\sqrt{3\pi}=1.30294\). The diagnosis of the task slip “\(K_8=8/7\,(\approx 1.084)\)” is right: \(1.08411\) is the Phase 57 base-eight limsup, and \(1.20629\) is the Phase 57 base-four limsup. That diagnosis stays. It is the wrong final print for the completed theorem.

Recomputed from \(K_b^+\), to five decimals:

| \(b\) | \(K_b^+\) | \(\sqrt{K_b^+}\) | \(2\sqrt{K_b^+/\pi}\) | \(\sqrt{\beta_2 K_b^+}\) |
| ---: | ---: | ---: | ---: | ---: |
| 2 | \(2\) | 1.41421 | 1.59577 | 1.53044 |
| 3 | \(1\) | 1.00000 | 1.12838 | 1.08218 |
| 4 | \(5/3\) | 1.29099 | 1.45673 | 1.39709 |
| 5 | \(117/118\) | 0.99575 | 1.12359 | 1.07759 |
| 8 | \(11/7\) | 1.25357 | 1.41450 | 1.35659 |
| 10 | \(14/9\) | 1.24722 | 1.40734 | 1.34972 |

Here \(\beta_2\) is the manuscript threshold \(585561/500000\), so the last column is the number Track C writes as a strict lower bound. At \(b=2\) and \(b=3\) the elementary columns agree with the audit. For \(b\ge 4\) they do not. In particular the base-four limsup to print is \(2\sqrt{5/(3\pi)}\approx 1.45673\), the base-eight limsup is \(2\sqrt{11/(7\pi)}\approx 1.41450\), and the base-ten limsup is \(2\sqrt{14/(9\pi)}\approx 1.40734\).

Two further statements in Track C are absent from the audit’s large-base paragraph. Along even bases, \(K_b^+\to 3/2\), so the limsup coefficient tends to \(\sqrt{6/\pi}\approx 1.38198\) and the elementary liminf coefficient tends to \(\sqrt{3/2}\approx 1.22474\). Along odd bases, \(K_b^+\to 1\) and the limsup coefficient tends to \(2/\sqrt\pi\approx 1.12838\). The symbol \(K_{k,L}\) in [w2-ex-quad-ab-astra.md](../phase57/w2-ex-quad-ab-astra.md) and in Track C §5 is the weight in the limsup \(2\sqrt{K_{k,L}/\pi}\). It equals \(8/7\) at \((k,L)=(2,1)\) and \(12/13\) at \((k,L)=(3,2)\), and \(K_{k,L}\to 1\). The limsup coefficient is the quantity that tends to \(2/\sqrt\pi\).

The binary prior-art conclusion survives, because \(K_2^+=2\). Track C’s elementary liminf \(\sqrt 2\) is the Ridout-free bound and lies below v5’s Ridout liminf. Track C’s binary limsup \(2\sqrt{2/\pi}=\sqrt{8/\pi}\) is the constant already in v5. For \(b\ge 3\), \(K_b^+\) is further above Bugeaud’s \(1/(b-1)\) than the audit’s factor \((b-1)\sqrt{K_b}\). At base \(10\) that factor is about \(11.22\) for \(K_{10}^+=14/9\), against about \(9.49\) for \(K_{10}=10/9\).

Phase 51’s direct endpoint constant \(\kappa=\gcd(2,b)/(b-1)\) is correctly quoted, and the audit’s columns \(\sqrt{\kappa_0\beta_2}\) and \(2\sqrt{\kappa_0/\pi}\) match \(\beta_2=110369/100000\). The same Phase 51 paragraph improves the base-four endpoint from \(2/3\) to \(1\) by grouping binary digits. The grouped liminf threshold is \(\sqrt{\beta_2}\) and the grouped limsup coefficient is \(2/\sqrt\pi\approx 1.12838\). Those are the Phase 51 comparators at base \(4\). Both still lie below \(\sqrt{5/3}\) and \(2\sqrt{5/(3\pi)}\). The \(b=4\) cells \(0.85778\) and \(0.92132\) are the direct constants only.

The \(b=2\) cell \(1.48573\) equals \(\sqrt{2\cdot 110369/100000}\). [PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v5/PRIORITY_AND_READINESS.md) states the stricter paper liminf \(\sqrt{585561}/500\approx 1.53044\), with the 435-leaf certificate and Ridout. Track C’s elementary \(\sqrt 2\) remains below that number. The comparison paragraph for v6 should cite \(1.53044\).

## 3. What v5 already formalizes

[PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v5/PRIORITY_AND_READINESS.md) separates the statuses. Lean proves, with zero external inputs, that the ones of the larger root and the zeros of the smaller root exceed \(c_1\sqrt N\) for every \(c_1<\sqrt{8/\pi}\), infinitely often, for every real irreducible monic integer quadratic and every such quadratic whose leading coefficient is a power of two, together with the base-four bound \((\sqrt{8/\pi}+17/200)/\sqrt 2\). That base-four value is about \(1.18848\). The same file says the empty-run constants \(2\sqrt{8/(7\pi)}\) and \(2\sqrt{12/(13\pi)}\), and \(K_{k,2}>2/k\), are paper proofs and are not formalized.

Track C records the same split: the Phase 57 kernel bound is weaker than \(2\sqrt{8/(7\pi)}\), which is weaker than \(2\sqrt{4/(3\pi)}\) and \(2\sqrt{5/(3\pi)}\), and the kernel theorems do not verify \(K_b^+\). §5.1 item 2 should say that. The elementary \(K_b^+\) bounds stay Paper proof until a Lean receipt exists. The \(\beta_2\) liminf imports the existing certificate and its Ridout input; it is a separate statement from the Ridout-free \(\sqrt{K_b^+}\).

## 4. Citation checks that hold

**Vandehey, arXiv:1711.01722v1.** Theorem 1.1 is \(\mathrm{nz}(N)\ge\sqrt 2\, N^{1/2}(1+o(1))\). Theorem 1.2 is the limsup coefficient \(2/\sqrt{2\sqrt 2-1}\), and the paper evaluates it as \(1.47908\). Remark 7.1 says that by breaking into \(m\) intervals and letting \(m\) tend to infinity, “it appears that we can show” \(\mathrm{nz}(N)\ge(\sqrt{8/\pi}-\varepsilon)N^{1/2}\) for infinitely many \(N\), and that the argument is not written out. The introduction also says the Theorem 1.2 constant could possibly be improved up to \(\sqrt{8/\pi}\approx 1.59577\). [PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v5/PRIORITY_AND_READINESS.md) cites Theorems 1 and 2 and the 18 May 2021 slide, and does not mention Remark 7.1. That omission is real. The remark is an announcement without a written proof. It is not a theorem, and it does not disturb the Phase 56/57 proofs of the same leading constant. The published *Integers* page number was not re-checked in this review. Section 9 of the arXiv concerns \(3\sqrt 2\), the triple of \(\sqrt 2\). The cube root in the audit note is a misreading of that section (Minor 6).

**Dubickas (2019).** The note does not assign a theorem number, a page, or the bound \(\sqrt{2N}-2\). It keeps the relation symbol in \(\lambda(A)^2\,?\,4\mu(A)/\pi\) unresolved, marks the PDF unread, and tells the manuscript to retain the “to be verified” flag. That matches Phase 57 §3.1 and the v5 verification paragraph. The caveat is clean.

**Registry.** `docs/benchmarks/external-open-problems.toml` is absent. `EOP-13` and `EOP-14` are in `open-problems.toml`, both `project_status = "Open"`. `OB-02` is ternary \(\sqrt 2\), every digit, `known_infinite_occurrence = "Open"`. The audit’s conclusion that none of the three is decided is correct. Phase 18 F3.1 says each finite horizontal sum is Rauzy-deterministic and leaves the infinite sum open; Phase 50 Corollary A.2, Corollary A.3’s function \(\varphi\), Corollary A.4’s \(19/20\), and Theorem C match the quotations. The identity \((\log 4-\log 3)/\log 4=1-\log_4 3\) is exact.

**Kaneko file.** The URL the note reported as a 404 returned the PDF on this host. It is a digit-change paper. The odd-prime hypothesis is the one the note describes, and the text says Theorem 2.1 does not apply to \(1/\sqrt 2\) in base \(3\), whose polynomial is \(2X^2-1\). No publication year is printed in the extracted text, so the task’s “Kaneko (2015)” stays unverified. This does not put a monic all-radix nonzero-digit theorem into the literature ledger.

**Phase 57 bibliography.** The multiplier entries Phase 57 recorded are `[73]`, `[74]`, `[75]`, `[469]`, and `[681]`. Theorems 8.11 and 8.13, as printed, are \(M(b,n)\le b^{n+1}+b^n-1\) and \(M(b,n)\ge b^n-1\), with the factor \((1-\varepsilon)b^{n+1}\) when \(b\) is not a prime power. Leaving `candidate-r` untouched is consistent with that ledger. The audit’s addition of `[163]` to that list is the mix-up in Minor 7.

## 5. Repair list before Wave III uses this note

1. Rewrite decision-table row 1 so Bugeaud’s Theorem 8.5 is the published \(\sqrt n\)-scale bound, and the open priority claim is only the size of \(K_b^+\) and the Ridout-free argument for \(b\ge 3\).
2. Retarget §2.3 and §5.1.5 to \(K_b^+\). Print \(2\sqrt{5/(3\pi)}\) at base \(4\), \(2\sqrt{11/(7\pi)}\) at base \(8\), and \(2\sqrt{14/(9\pi)}\) at base \(10\). State that \(b=2\) and \(b=3\) are the cases \(K_b^+=K_b\).
3. Split the liminf: \(\sqrt{K_b^+}\) is the claim with zero external inputs; \(\sqrt{\beta_2 K_b^+}\) imports the 435-leaf certificate. Compare the binary Ridout liminf with \(\sqrt{585561}/500\).
4. At base \(4\), compare with Phase 51’s grouped constant \(1\), and with the kernel bound \((\sqrt{8/\pi}+17/200)/\sqrt 2\), as Track C §5 already does.
5. State the even-base limit \(\sqrt{6/\pi}\) and the odd-base limit \(2/\sqrt\pi\) separately. Keep \(K_{k,L}\) as the weight.
6. Replace the formalization sentence with the v5 split in §3 above. Do not mark \(K_b^+\) kernel-verified.
7. Put Vandehey’s Remark 7.1 in the comparison paragraph as an unproved announcement. Keep Dubickas’s theorem number, page, and \(\sqrt{2N}-2\) unverified until a human reads the full text. Keep Adamczewski–Faverjon’s constant unread. Priority stays **Open**.
8. Correct \(\sqrt[3]{2}\) to \(3\sqrt 2\), and drop `[163]` from the multiplier list.

The human library checks in the audit’s §6 remain the gate on any priority sentence. Cross-model review is not independent human peer review.
