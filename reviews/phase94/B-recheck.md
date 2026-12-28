# Phase 94 Package B recheck

**Overall: ACCEPT** · **0 Blocker, 0 Major, 0 Minor**

The repaired upper-test budget is exact. Expanding the centered shell square produces the three charges \(8QN^2/(H\mu)\), \(4QN^2 E/(H\mu^2)\) and \(4E/\mu^2\). The restored near-pair remainder is summed by the same geometric majorant as the leading near-pair term, and the five-term tail is the budget used by scalar, box and finite-union selection. The logarithmic window, the LS-82 discrepancy onsets and the Temur citation now meet the resolution tests of the first review. The isolated finite verifier matches its recorded transcript.

This is a fresh independent cross-family recheck of Package B at commit `165e2ac1f6387be89bf6453531f07817c7c5dd85`, tree `bb4b9820eb265e418f6d2b2c246d63014bf63b78`. The first review, [B-review.md](B-review.md), audited `072c13accb2391f84c9f5c947953b736b709ec1d` and recorded **0 Blocker, 1 Major, 3 Minor**. The files read in full are [README.md](../../notes/phase94/Typicality/README.md), [Selection.md](../../notes/phase94/Typicality/Selection.md), [verify.py](../../notes/phase94/Typicality/verify.py) and [expected.txt](../../notes/phase94/Typicality/expected.txt), together with the repair diff and the cited LS-82 and LS-44 notes. Finite checks certify only the stated finite inputs. Cross-model review is not independent human peer review.

| Prior item | Disposition | Recheck |
| --- | --- | --- |
| Major 1 | Closed | Selection (4)–(5) now carry \(4QN^2 E/(H\mu^2)\) and \(4AQ S_L(1/(2R))\). The same tail is required on every ordinary row. |
| Minor 1 | Closed | Lines 144–150 insert \(\log((1+\lambda)/(1-\lambda))\le 8\lambda/3\le 4\lambda\). |
| Minor 2 | Closed | README lines 113–138 write \(M_S(b,h,\gamma)\), \(N_0(b,\epsilon)\) and the finite-maximum schedule. No exponential-rate upgrade is claimed. |
| Minor 3 | Closed | The Temur comparison is pinned to the version DOI `10.5281/zenodo.23031283`, with priority still unverified. |

## Findings

**Blockers:** 0.

**Major:** 0.

**Minor:** 0.

No new defect was found in the repaired budget, the propagated selector, the LS-82 onset deduction, the citation, or the finite replay.

## Major 1. Near-pair remainder

After centering, the shell test is
\[
U_N=\frac4{H^2\mu^2}\Bigl(\sum_{H\le b<2H}(W_b-\mu)\Bigr)^2.
\]
The shell contains \(H\) bases. A far pair has integral at most \(E\). A near pair is charged \(2\mu+E\), using \(\lvert W_c-\mu\rvert\le 1\), \(\lvert W_b-\mu\rvert\le W_b+\mu\) and \(\int W_b\,d\nu\le\mu+E\). There are at most \(HQN^2\) ordered near pairs and at most \(H^2\) ordered pairs altogether. Expanding the square therefore gives exactly the three-term display at [Selection lines 173–176](../../notes/phase94/Typicality/Selection.md):
\[
\int U_N\,d\nu
\le\frac{8QN^2}{H\mu}+\frac{4QN^2 E}{H\mu^2}+\frac{4E}{\mu^2}.
\]
The first-review omission is restored. Charging every ordered pair as far and then adding the near-pair excess is an upper bound, so the double count does not weaken the estimate.

The comparison \(C_+^2 H^{-\sigma\delta_+/2}\le 1/(2a^2)\) yields \(E\le A(2a^2)^{-N}\), because \(m\le N\) and \(s-1\ge\delta_+ N/2\). Combined with \(\mu\ge a^{-N}\) this is \(E/\mu^2\le A\,2^{-N}\). With \(H\ge R^N\) the three charges simplify to the printed (4):
\[
\int U_N\,d\nu\le 8QN^2(a/R)^N+4AQ N^2(2R)^{-N}+4A\,2^{-N}.
\]
The middle summand is the restored remainder. It is not absorbed by the other two terms when \(R\) is close to \(1\) and \(QN^2>R^N\).

For the tail, \(t=a/R\) and \(\beta=1/(2R)\) satisfy \(0<\beta<t\), because \(a>1\). The successive ratios of \(N^2 x^N\) from \(N=L\) onward are at most \((1+1/L)^2 x\). The hypothesis \((1+1/L)^2 t<1\) therefore also covers \(\beta\), and
\[
\sum_{N\ge L}N^2 x^N\le S_L(x)=\frac{L^2 x^L}{1-(1+1/L)^2 x}.
\]
Summing (4) produces \(8Q S_L(t)+4AQ S_L(\beta)\). The far-pair series remains \(\sum_{N\ge L}4A\,2^{-N}=8A\,2^{-L}\). Display (5) is therefore the five-term tail
\[
T(L)=\frac{J(1+A)\alpha^L}{1-\alpha}+8Q S_L(t)+4AQ S_L(\beta)+8A\,2^{-L}+\frac{C_0}{L-1}.
\]
The first-review geometric sum of \(8Q N^2 t^N\) is unchanged, and the new term tends effectively to zero with the others.

Propagation is explicit. [Selection §7](../../notes/phase94/Typicality/Selection.md) searches \(L(i,l)\) with all five terms of (5), including \(4AQ S_L(1/(2R))\), for scalar and box rows alike, on the restricted cylinder law of §6 or the weighted limit law of §8. Nonnegativity gives \(\int F_{il}\,d\lambda\le 2^{i+5}T_i(L(i,l))\le 1/l^2\). The first review’s alternative repair \(H\ge QN^2\) is unnecessary once the remainder is present. No new comparison, missing factor or unsummed remainder appears in the scalar laws, the box laws or the finite-union selector.

The synthetic control uses \(A=3\), \(Q=49\), \(a=2\), \(R=4\) and \(N=L=3\). Then \(H=64\), \(\mu=1/8\), \(E=3/512\) and \(QN^2=441>H\). Independent rational arithmetic recovers the ordered-pair charge \(57963/128\), equal to both the unsimplified expansion and the simplified (4). The five-term tail is \(510309/128\). Deleting the remainder \(1323/128\) from (4), or its tail contribution \(1701/128\) from (5), changes those values. The verifier tests both deletions.

## Minors 1–3

**Logarithmic window.** Opposite leading terms give \(\lvert U-V\rvert\le\lambda(U+V)\) with \(\lambda\le 1/2\), hence \(\lvert\log(U/V)\rvert\le\log((1+\lambda)/(1-\lambda))\). The inserted identity
\[
\log\frac{1+\lambda}{1-\lambda}=\int_0^\lambda\frac{2\,dx}{1-x^2}\le\frac{2\lambda}{1-\lambda^2}\le\frac{8\lambda}{3}\le 4\lambda
\]
is valid: \(\lambda^2\le 1/4\) gives \(1/(1-\lambda^2)\le 4/3\). The subsequent width \(8\lambda/j\) for \(\log c\), the shell width \(16H\lambda\) and the printed \(Q=K_+^2(1+16(2K_++1))\) are unchanged and remain valid.

**LS-82 onsets.** The rewritten paragraph records a computable map \((b,\epsilon)\mapsto N_0\) for the original LS-82 partition. Column height one makes the LS-44 slope test \(6Td^2 3^{-n}/n\le\eta/2\). The stage threshold uses \(216\) from LS-82 together with the LS-44 permanent-activity cutoffs. The substitutions \(2/r\), \(10r/n\) and \(1\) are those of LS-44 §6, and LS-82 §2 supplies \(e_r\le 2/r\) from shell \(216\). The length \(M_S(b,h,\gamma)=\lceil 4\cdot 3^{r_0}/\gamma\rceil\) is the cited modulus: at most \(2\cdot 3^{r_0}\) earlier starts cost at most \(\gamma/2\), and the later shell scales sum to at most \((3/2)M\log_3 b\), which costs at most another \(\gamma/2\) because the shell bound is \(\gamma/(3b)\) and \(\log_3 b<b\).

The ramp parameters \(\tau=\epsilon/8\), \(L=\lceil(4/(\epsilon\tau))^2\rceil\) and \(\gamma=\epsilon/(8L)\) give
\[
2\tau+\frac1{2\tau\sqrt L}+2L\gamma\le\frac\epsilon4+\frac\epsilon8+\frac\epsilon4=\frac{5\epsilon}8<\epsilon.
\]
A fixed eligible tuple uses the Selection grid and the scalar onsets of the nonconstant forms \(h\cdot\mathbf S\). The finite-maximum schedule \(A_B=\max_{2\le b\le B}N_0(b,\epsilon)\) returns a diverging lower bound for all four ranges. The same paragraph and the LS-85 paragraph still refuse the exponential law and a logarithmic-in-base discrepancy onset for the original values. No unsupported rate upgrade is present.

**Temur citation.** DataCite records `10.5281/zenodo.23031283` as the version DOI of Faruk Temur, *Computable Construction of Absolutely Normal Numbers with Non-Normal Reciprocals*, a preprint submitted on 26 September 2026 and issued on 29 September 2026. The concept DOI is `10.5281/zenodo.23031282`. The note cites Theorem 1 and §§2–4, retains the manuscript date 23 September 2026 from the earlier public text, and keeps journal publication and priority unverified. The comparison is not a proof premise. The Zenodo PDF itself was not retrieved in this recheck; the DOI metadata and the publicly indexed abstract agree with the overlap statement.

## Isolated verifier replay

The two replay files were copied to an empty temporary directory and run under CPython 3.13.13. Standard output was captured as raw bytes. The recorded transcript is 416 bytes, with 7 LF endings, a final newline and no CR byte.

| Command | Exit | stdout | stderr | Match to `expected.txt` |
| --- | ---: | ---: | --- | --- |
| `python -I -B verify.py` | 0 | 416 bytes, 0 CR | empty | yes |
| `python -I -B -O verify.py` | 0 | 416 bytes, 0 CR | empty | yes |
| `python -I -B verify.py --check expected.txt` | 0 | 416 bytes, 0 CR | empty | yes |
| `python -I -B -O verify.py --check expected.txt` | 0 | 416 bytes, 0 CR | empty | yes |
| `python -I -B verify.py --check verify.py` | 1 | empty | `rejected: expected transcript mismatch` | n/a |
| `python -I -B -O verify.py --check verify.py` | 1 | empty | `rejected: expected transcript mismatch` | n/a |
| `python -I -B verify.py --check bad_expected.txt` | 1 | empty | `rejected: expected transcript mismatch` | n/a |
| `python -I -B -O verify.py --check bad_expected.txt` | 1 | empty | `rejected: expected transcript mismatch` | n/a |

Here `bad_expected.txt` is `expected.txt` with the first byte flipped. An AST walk found no `assert` nodes, no true-division nodes, and no float or complex literals. The names `float` and `complex` occur only as strings in the script’s denylist. The fifteen internal corruptions, including deletion of the near-pair remainder from either budget, are rejected on the successful path. Independent recomputation confirmed the 16 column tails with the five-term budget, the interpolation thresholds already accepted in the first review, and the synthetic identity \(QN^2>H\) at \(N=3\). Those checks certify only the stated finite identities. They do not certify Fourier decay, an infinite selection, or an asymptotic onset.

The four package notes and the two replay files contain no CR bytes.

## Standing disclaimers

Finite checks certify only finite inputs. Cross-model review is not independent human peer review. No benchmark status, Lean claim, or conclusion about an unchanged classical constant follows from this recheck.
