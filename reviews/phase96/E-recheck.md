# Independent recheck: Phase 96 Package E (Fluctuations)

- **Audited repair commit:** `d6dd7fd5a8164f3da2215aa8fe95b5d68c886c7f`
- **Prior review:** `reviews/phase96/E-review.md` (audited base `e012886d5c19185fff1f12a80607eb79680182f0`, verdict **REVISE**: 0 Blocker, 2 Major, 1 Minor)
- **Package:** `notes/phase96/Fluctuations/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Repair scope:** `git show d6dd7fd5a8164f3da2215aa8fe95b5d68c886c7f` changes only `notes/phase96/Fluctuations/README.md` (12 insertions, 8 deletions)
- **Reviewer scope:** Fresh independent recheck of closure for the two Major findings and one Minor finding in `E-review.md`. Reconstruction used the original resolution tests, the repaired barrier and post-zero paragraphs, and an isolated replay of the frozen finite certificate. Theorem 1 under polynomial Fourier decay was not reopened except to confirm that the repaired clauses remain consistent with the accepted transfer.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, mixed-Poisson limit, Fourier-decay hypothesis, prime-number asymptotic, or claim about an individual unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for `README.md` §§1–9 and **Finite certificate** for §10. The prime-winner equivalents \(1/(NL)\) and \(1/(\varphi(m)NL)\) remain **External input**. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Verdict and finding counts

| Component | Prior verdict (`E-review.md`) | Recheck verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **E1** | ACCEPT WITH MINOR NOTES (0 / 0 / 1) | **ACCEPT** | 0 | 0 | 0 |
| **E2** | ACCEPT | **ACCEPT** | 0 | 0 | 0 |
| **E3** | ACCEPT | **ACCEPT** | 0 | 0 | 0 |
| **UniversalBarriers** | REVISE (0 / 2 / 0) | **ACCEPT** | 0 | 0 | 0 |
| **Verifier** | ACCEPT | **ACCEPT** | 0 | 0 | 0 |
| **Total** | REVISE (0 / 2 / 1) | **ACCEPT** | **0** | **0** | **0** |

Worktree `HEAD` is `d6dd7fd5a8164f3da2215aa8fe95b5d68c886c7f`. All three prior findings meet their resolution tests. Package files `README.md`, `verify.py`, `expected.txt`, and `.gitattributes` are pure LF (0 CR bytes). All 42 README links resolve. `verify.py`, `expected.txt`, and `.gitattributes` are unchanged from both the original audit base and the recorded E-review commit.

## 2. Closure of prior findings

### Major 1 — Top-time bandwidth witness scaling (**CLOSED**)

- **Locator:** `notes/phase96/Fluctuations/README.md` §8, item 1; §10 Module 4 description.
- **Prior defect:** The displayed witness took \(T(H)=\exp\bigl(-\sqrt{\log H}\,\log\log H\bigr)\) and asserted \(T(P^\eta)=\exp\bigl(-\Theta(N\log\log N)\bigr)\) at \(P\asymp H^N=e^{LN^2(1+o(1))}\). Direct substitution gives \(\log(P^\eta)\asymp N^2\), so \(\sqrt{\log(P^\eta)}\asymp N\) and \(\log\log(P^\eta)\asymp\log N\), hence \(T(P^\eta)=\exp\bigl(-\Theta(N\log N)\bigr)\).
- **Repair verified:** The paragraph now records three separate comparisons.
  1. Class hypothesis of \(\mathcal{U}_{\sqrt{\log}}\): each fixed \(A>0\) supplies only \(T(P^\eta)\le\exp\bigl(-A\sqrt{\log(P^\eta)}\bigr)=\exp(-A\,\Theta(N))\), so no fixed \(A\) beats \((2K+1)^N=\exp(\Omega(N\log N))\) rows once \(\log(2K+1)>A\sqrt{\eta L}\).
  2. Slower individual envelope \(T(H)=\exp\bigl(-c\sqrt{\log H}\,\log\log\log H\bigr)\): \(\log\log(P^\eta)=2\log N+O(1)\) and \(\log\log\log(P^\eta)=\log\log N+O(1)\) give \(T(P^\eta)=\exp\bigl(-\Theta(N\log\log N)\bigr)\), which is strictly overwhelmed by \(\exp(\Omega(N\log N))\).
  3. Faster individual envelope \(T(H)=\exp\bigl(-c\sqrt{\log H}\,\log\log H\bigr)\): \(\sqrt{\log(P^\eta)}\,\log\log(P^\eta)=2\sqrt{\eta L}\,N\log N(1+o(1))\), hence \(T(P^\eta)=\exp\bigl(-\Theta(N\log N)\bigr)\). This matches the \(N\log N\) scale of \((2K+1)^N=\exp\bigl((D_1+3)N\log N+O(N)\bigr)\) at \(k=1\), so the comparison is constant-against-constant.
- **Independent substitution at \(\log(P^\eta)=\eta L N^2(1+o(1))\):**
  - \(\sqrt{\log(P^\eta)}=\sqrt{\eta L}\,N(1+o(1))\).
  - For the slower envelope, the extra factor is \(\log\log\log(P^\eta)=\log\log N+O(1)\), producing exponent \(\Theta(N\log\log N)\).
  - For the faster envelope, the extra factor is \(\log\log(P^\eta)=2\log N+O(1)\), producing exponent \(\Theta(N\log N)\).
  - At the original review probe \(N=256\), \(L=1\), \(\eta=1\), one has \(\sqrt{\log P}\,\log\log P\approx 2839\), \(N\log\log N\approx 439\), \(N\log N\approx 1420\), and \(\sqrt{\log P}\,\log\log\log P\approx 616\). The repaired slower witness sits on the \(N\log\log N\) scale; the faster envelope sits on the \(N\log N\) scale.
- **Auxiliary claims checked:** Replacing \(\log(m+2)\) by \(\log\log(m+16)\) in the dyadic mixture makes the Fourier tail exponent \(\sqrt{m_0}\,\log\log(m_0+16)\) with \(m_0=\lfloor j/2\rfloor\). Since \(\log H\asymp j\), this is the slower envelope of order \(\sqrt{\log H}\,\log\log\log H\). The sample weights remain strictly decreasing for \(m\ge 1\) because \(17>e^e\). The original \(\mu_*\) tail \(\sqrt{\lfloor j/2\rfloor}\,\log(\lfloor j/2\rfloor+2)\) dominates \(\frac12\sqrt{\log H}\,\log\log H\) on the tested dyadic range, matching the claim that \(\mu_*\) satisfies the faster envelope at \(c=1/2\). The certificate line `ln(2N+1) > 6 > 4 >= A*sqrt(L)` at \(A=4\), \(N=256\) records the fixed-\(A\) row-count comparison; \(\ln 513\approx 6.240>4\).
- **Resolution test:** The displayed evaluation is corrected, a slower class witness with exponent \(\exp(-\Theta(N\log\log N))\) is present, and the fixed-\(A\) comparison against \(\exp(\Omega(N\log N))\) rows is recorded separately.

### Major 2 — Intermediate stretched-exponential thresholds (**CLOSED**)

- **Locator:** opening paragraph; §8 separated-threshold paragraph; §10 first unresolved implication.
- **Prior defect:** The note treated \(\beta>1/2\) as enough for Theorem 1 and called the intermediate regime super-polynomial. Bandwidth at top time does close for \(T(H)\le\exp(-c(\log H)^\beta)\) once \(\beta>1/2\), because \((\log P)^\beta\asymp N^{2\beta}\) then dominates \(N\log N\). The small-base residue remainder \(C_0^\ell T(2^s)\) with \(\ell\asymp n/D_0\) and \(s\asymp\delta n\) is not beaten for \(\beta<1\), since \(n^\beta=o(n/D_0)\). An untuned union of size \(e^{\gamma N-\Omega(N^\beta)}\) fails to tend to 0 for \(\beta<1\). The polynomial case is \(\beta=1\).
- **Repair verified:**
  - The opening paragraph states that top-time main-shell bandwidth closes for \(\beta>1/2\), while the uniform small-base residue split and union below an exponential base cutoff require \(\beta>1\), with \(\beta=1\) the polynomial case \(\sigma=c\) proved by tuning \(D_0\) and \(\gamma\), and with \(1/2<\beta<1\) left open.
  - §8 splits the discussion into main-shell bandwidth \(\beta>1/2\) and small-base residue/union \(\beta>1\). It states that \(\beta>1/2\) alone does not suffice for Theorem 1.
  - For \(\beta<1\), \(T(H)\) is labelled sub-polynomial, slower than every \(H^{-\sigma}\). The word super-polynomial is reserved for \(\beta>1\).
  - \(\beta=1\) is identified with \(H^{-c}\) and the already proved tuning \(\frac{\log C_0}{D_0}<\frac12 c\delta\log 2\) and \(0<\gamma<\min(c_0,L)/2\).
  - The gap \(1/2<\beta<1\) is recorded as open for the small-base union and the \(o(1/N)\) prime-winner error.
  - §10 no longer claims that prefactor transfer closes for \(\beta>1/2\).
- **Independent threshold check:**
  - Bandwidth: level-\(d\) decay \(\exp(-c(\xi N d)^\beta)\) against \(\exp(O(d\log N))\) is uniform for \(1\le d\le M_N\) when \(\beta>1/2\). For \(\beta\le 1\) the binding level is \(d\asymp N\), where \(N^{2\beta}\) is compared with \(N\log N\). At \(\beta=1/2\) one has \(N\) against \(N\log N\), so the comparison fails.
  - Small bases: for \(\beta<1\), \(C_0^\ell T(2^s)=\exp\bigl(\Theta(n/D_0)-\Theta(n^\beta)\bigr)\) does not tend to 0. For \(\beta>1\), \((\log H)^\beta/\log H\to\infty\), so \(\exp(-c(\log H)^\beta)\le C_\sigma H^{-\sigma}\) for every \(\sigma>0\) and Theorem 1 applies. At \(\beta=1\) the decay is polynomial of exponent \(c\).
- **Resolution test:** Bandwidth and small bases are separated; \(\beta>1/2\) is withdrawn as a sufficient condition for Theorem 1; \(\beta=1\) is the polynomial case; \(1/2<\beta<1\) remains open.

### Minor 1 — Post-zero comparison probability (**CLOSED**)

- **Locator:** §1, definition paragraph before Theorem 1; Theorem 1(2); Proposition 3 closing parenthetical.
- **Prior defect:** Theorem 1(2) asserted that on post-zero coordinates the \(\mu\)-probability of failure is \(a_{N,\mathrm{pos}}(1+O(N^{-B}))\) independently of \(\mu\), without defining \(a_{N,\mathrm{pos}}\) or a failure event that omits \(y_0=\{x\}\).
- **Repair verified:** For \(N\ge 2\), \(a_{N,\mathrm{pos}}\) is defined as the independent-model failure probability of the auxiliary post-zero test with time zero omitted, using the positive-time excess \((n-1)^{-1}\sum_{i=1}^{n-1}\mathbf{1}_A(U_i)-|A|\) on \((U_1,U_2,\dots)\) alone. Instantaneous and persistent forms are both named, and \(a_{N,\mathrm{pos}}=a_{N-1}\). Theorem 1(2) then defines \(X_{b,\mathrm{pos}}\) as the orbit indicator that omits \(y_0=\{x\}\) and tests the same positive-time excess, and states \(\mathbb{E}_\mu[X_{b,\mathrm{pos}}]=a_{N,\mathrm{pos}}(1+O(N^{-B}))\) independently of \(\mu\). The retained-\(y_0\) prefactor \(\int W\,d\mu\) is kept for the actual test \(X_b\).
- **Independent check of \(a_{N,\mathrm{pos}}=a_{N-1}\):** An instantaneous post-zero test at horizon \(N\) uses \(N-1\) free uniform samples, hence has probability \(a_{N-1}\). A persistent post-zero test asks whether some \(n\ge N\) fails on \(n-1\) free samples, equivalently whether some \(m\ge N-1\) fails on \(m\) independent samples, which is the persistent probability \(a_{N-1}\). Neither quantity depends on \(\mu\).
- **Resolution test:** The post-zero comparison probability is defined on the independent model with time 0 omitted, and Theorem 1(2) names both \(a_{N,\mathrm{pos}}\) and \(X_{b,\mathrm{pos}}\) before using them.

## 3. Untouched accepted scope

Relative to `e012886d5c19185fff1f12a80607eb79680182f0`:

- Lemma 2, Proposition 7, Theorem 1(1), Theorem 1(3), Theorem 1(4), and Theorem 1(5) are unchanged.
- The Proposition 3 statement is unchanged. The proof of (3) gained only the parenthetical that omitting \(\tilde Y_0\) and \(h_0\) at \(k=1\), \(j=0\) yields the post-zero estimate of Theorem 1(2).
- Theorem 1(2) changed only to name \(X_b\) and to define \(X_{b,\mathrm{pos}}\).
- The \(\mu_*\) small-base witness in §8 item 2 is unchanged.
- `verify.py` blob `3e91cb6d730c7b264f1f6bb0f4d36f0c5ec091fe`, `expected.txt` blob `e91c1a0d4f41f5218e8b556b9b1227baae1d8d44`, and `.gitattributes` blob `fcadb2cf97913f58a2523f535336e725c6b59d1f` match the original audit base, the E-review commit `6222c9e2614c28bd3801c596e886994396d8a788`, and `HEAD`.

The accepted polynomial-decay transfer, Hölder upgrade, small-base lemma, marked fourth-moment argument, \(\mu_*\) refutation of Lemma 2(1), and E3 interface therefore stand as in `E-review.md`.

## 4. Frozen certificate replay

`verify.py` and `expected.txt` are unchanged since `E-review.md`. Isolated copies were replayed from an empty scratch directory under CPython 3.13.13:

| Command | Exit | stdout | stderr |
| --- | ---: | --- | --- |
| `python -I -B verify.py` | 0 | 3,952 B, SHA-256 `1aa4daba107b2dabc2d6b1ae261a013366c94b06a479b8f43141b055bcd3e4a5` | empty |
| `python -I -B -O verify.py` | 0 | identical bytes and hash | empty |
| `python -I -B verify.py --check expected.txt` | 0 | identical bytes and hash | empty |
| `python -I -B -O verify.py --check expected.txt` | 0 | identical bytes and hash | empty |
| `--check` after one mutated transcript byte | 1 | empty | `transcript mismatch` |

Working-tree digests at the repair commit:

| File | Bytes | CR | SHA-256 |
| --- | ---: | ---: | --- |
| `README.md` | 91,417 | 0 | `9b8e2f4283affdb875ee7ff139d474e95f07b9c2df832d0fea435261d3057960` |
| `verify.py` | 40,784 | 0 | `01d7ef4f5600292880b47f7eaf6a85967f65ad9dff76ef7cd052b29f84181ed6` |
| `expected.txt` | 3,952 | 0 | `1aa4daba107b2dabc2d6b1ae261a013366c94b06a479b8f43141b055bcd3e4a5` |
| `.gitattributes` | 14 | 0 | `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9` |

The finite certificate checks only those finite inputs. It does not prove Theorem 1, polynomial Fourier decay, or the prime-number equivalents.

## 5. Recheck conclusion

**ACCEPT — 0 Blocker / 0 Major / 0 Minor.** Major 1, Major 2, and Minor 1 from `reviews/phase96/E-review.md` are closed at `d6dd7fd5a8164f3da2215aa8fe95b5d68c886c7f`. The remaining open item is the mathematical gap \(1/2<\beta<1\) recorded in the repaired note, which is an unresolved implication of the paper rather than a defect in the repair.
