# Phase 93 · Package H1 · Independent Adversarial Proof & Code Review

**Verdict: ACCEPT WITH MINOR NOTES.** Findings: **0 Blocker, 0 Major, 4 Minor.** The three H1 claims survive line-by-line reconstruction: the full-state fibre eventually contains at most four prime words, the truncated conditional entropy is \(k-o(k)\) if and only if \(m=o(k)\), and one continuous 2-adic offset preserves the increasing primes, every truncated boundary state and every exact boundary slope while forcing the `01` covariance to \(1\). The genuine zero-offset covariance and `BC-48` remain **Open**. Isolated bytecode-free replays of `verify.py` under `-I -B` and `-I -B -O` match `expected.txt` byte-for-byte (913 B, SHA-256 `117e53a26d9eb161566b0576dd00f351bf68493e7d09cefbe778188773f64bd4`) with empty stderr and an integer-only, `assert`-free AST.

**Reviewed revision.** Base commit `bc4cea046e5687a3b782a0357049c4058a782c0c`:
- [README.md](../../notes/phase93/Primes/README.md) (14,396 B, pure LF, SHA-256 `b2642af37412049380fc7b5af2f9b291cc40d3a49b7e93569f63daf20bea3e89`)
- [verify.py](../../notes/phase93/Primes/verify.py) (7,190 B, pure LF, SHA-256 `ada653735fadbb13550616cc657b7b6777385421765e2bf83bd66406d0c2e3f9`)
- [expected.txt](../../notes/phase93/Primes/expected.txt) (913 B, pure LF, SHA-256 `117e53a26d9eb161566b0576dd00f351bf68493e7d09cefbe778188773f64bd4`)
- [.gitattributes](../../notes/phase93/Primes/.gitattributes) (`* text eol=lf`)
- Checked against [AGENTS.md](../../AGENTS.md), [docs/phase93-dispatch.md](../../docs/phase93-dispatch.md) (§H1), [GF-662 / BA-358](../../notes/phase92/Continuing/README.md), [GF-651](../../notes/phase91/Collatz/Core/README.md), [GF-652](../../notes/phase91/Collatz/Primes/README.md) and the Harper notes cited for Siegel–Walfisz / Bombieri–Vinogradov ranges. No repository file other than this review was modified.

**Standing of this review.** Independent adversarial review by a T3 review sub-agent (Grok 4.7). **Finite checks certify only the finite inputs actually tested; the fibre, entropy and offset-obstruction statements rely on the paper proofs. Cross-model review is not independent human peer review.**

---

## 1. Findings

### Blocker

None.

### Major

None.

### Minor

**m1. Recorded package base is older than the H1 parent.** [README.md](../../notes/phase93/Primes/README.md) records base `4ac16ebfe03d8d07e7358e634b10d613763a2c72`. The H1 commit `d6952cb60baee9b39b8970427db72255d306eb3e` has parent `9d23de6ac5bc860be4de771b9adfadb735c55ba9`. Documentary only.

**m2. The finite checker still records the old six-word cap.** [verify.py](../../notes/phase93/Primes/verify.py) asserts `maxima[-1] <= 6` at full precision. The new paper bound is four words for large \(k\). On the committed range \(k\le 12\), and on an independent replay through width 16, every genuine full fibre has size 1, so the improvement is not stressed by the certificate. Finite measurements only.

**m3. The success-tail sentence overstates the join.** [README.md](../../notes/phase93/Primes/README.md) says the fixed-precision success tail \((01)^r 1^s 0^{\ldots}\) “adds exactly \(r\) occurrences including the join.” For \(r\ge 1\) that tail begins with `0`, so the junction with the preserved prefix is `00` or `10` and never contributes a `01`. The block count is \(f+r\). The passing construction still lands in the \(\varepsilon=1/8\) window, and `verify.py` checks the actual `01` status. The covariance-to-one control uses the sorted tail \(1^u 0^v\), where the join can contribute and the printed bound \(\lfloor m_k/2\rfloor+1\) remains valid.

**m4. The entropy upper bound skips one comparison.** From the fibre cap and \(d_m=2^{m-2}\) for \(m\ge 3\), the estimate \(H(W\mid U_i)\le k-m+O(1)\) needs \(kn/d_m=O(2^{k-m})\). This is immediate from the declared prime-number-theorem input \(kn/2^k\to 1/(2\log 2)\), but the line is not written. The equivalence itself is unaffected.

---

## 2. Challenge of the four-word fibre bound

Conventions match Phase 92 F1. Printed high-first prime words are consumed as chronological low-first bits, \(X(w)=\sum_{j<k}2^j w_j\), so \(X(1011)=13\). The unreset state starts at \((C,M)=(0,1)\) and updates by \(e=(C+Mb)\bmod 2\), \((C',M')=((3^e(C+Mb)+e)/2,3^e M)\). Then \(M=3^J\) for the cumulative output-one count \(J\), and the next \(k\) parities depend only on \((C,M)\bmod 2^k\). Independent replay of the first primes recovers incoming states \((1,3)\) at \(p=3\) with output `01` and \((8,9)\) at \(p=5\) with output `100`.

Let \(n\) be the number of width-\(k\) primes, listed in the continuing run after the whole smaller-width past. Write \(U_i=(C_i,M_i)\bmod 2^m\) and \(d_m=\operatorname{ord}_{2^m}(3)\), equal to \(1,2,2^{m-2}\) for \(m=1,2,m\ge 3\). The order values were recomputed through \(m=16\).

The fibre bound

~~~math
 2^{k-m}+1+\lfloor k(n-1)/d_m\rfloor
~~~

holds by a partition of the fibre.

- A slot that emits \(0^k\) satisfies \(C_i+M_i X(w_i)\equiv 0\pmod{2^k}\), hence \(X(w_i)\equiv -C_i M_i^{-1}\pmod{2^m}\). The residue \(X(w)\bmod 2^m\) is the first \(m\) chronological bits, equivalently the first \(m\) printed bits. All such slots in one truncated fibre therefore share those \(m\) bits, so at most \(2^{k-m}\) distinct words occur. Independent checking through width 16 found no mismatch between a \(0^k\) output and the congruence \(C+MX\equiv 0\pmod{2^k}\), and no full-precision fibre containing two zero-output slots.
- Every remaining slot raises \(J\) by at least one. Those incoming exponents are strictly increasing, hence distinct. They also lie in one class modulo \(d_m\), because the slopes agree modulo \(2^m\). Across the width, \(J\) increases by at most \(k\) per completed prime, so the incoming exponents of the \(n\) slots span at most \(k(n-1)\). An arithmetic progression of difference \(d_m\) and span at most \(k(n-1)\) has at most \(1+\lfloor k(n-1)/d_m\rfloor\) terms.

The two classes are disjoint, so the displayed cap follows. The same counting uses neither increasing order inside the width nor the distinguished offset zero: any sequential consumption of the width-\(k\) words has nondecreasing \(J\) and the same span bound.

At full precision \(m=k\) and \(k\ge 3\), the cap is \(2+\lfloor k(n-1)/2^{k-2}\rfloor\). The prime number theorem gives \(kn/2^k\to 1/(2\log 2)\), hence

~~~math
 k(n-1)/2^{k-2}\to 2/\log 2\approx 2.88539<3.
~~~

Eventually the ratio is strictly less than 3, the floor is at most 2, and every full fibre has size at most 4. Then \(H(W\mid S_i)\le 2\), which sharpens the BA-358 bound \(\log_2 6\). The older six-word count charged two slots to each of three exponents. The new count charges every \(0^k\) slot once, because full-precision zero output determines \(X(w)\) uniquely.

**Five-word search.** A five-word full fibre would need either two zero-output slots, which full-precision uniqueness forbids, or at least four distinct non-zero incoming exponents, which needs ratio at least 3. Independent counts give:

| Range | Result |
| --- | --- |
| Exact \(n_k\) for \(3\le k\le 28\) | maximum ratio \(2.977051\) at \(k=14\); the ratio never reaches 3 |
| Genuine increasing run, widths \(2\le k\le 16\) | every truncated fibre obeys the cap; maximum full fibre \(=1\) |
| Reversed and 30 random shuffles of each width, \(2\le k\le 12\), genuine past retained | maximum full fibre \(=2\) |

No five-word counterexample appears in these ranges, and the asymptotic counting forbids one for all large \(k\). The bound 4 is an upper bound; attainment is not claimed.

The covariance identity was reconstructed independently. Summing \(\operatorname{Cov}(\mathbf{1}_{S_i=s},A(s,w_i))\) over residues yields \(B/n-n^{-2}\sum_i\sum_j A(S_i,w_j)\), including when residues repeat. At width 12 the genuine `01` row is 19 bad blocks, product numerator 5848 and covariance numerator \(-1003\), matching the certificate. The fixed-state row estimate remains \(O(k e^{-ck})\) by GF-651 / Phase 92 F2, injectivity of the prime words, and the same prime-number-theorem input. High conditional entropy of the word given the whole state remains unavailable.

---

## 3. Challenge of the truncation threshold \(m=o(k)\)

Let \(W=w_i\) for a uniform width-\(k\) index. The words are distinct, so \(H(W)=\log_2 n=k-\log_2 k+O(1)\). There are at most \(2^{2m}\) truncated labels, therefore

~~~math
 \log_2 n-2m\le H(W\mid U_i).
~~~

The fibre cap and the comparison in m4 give

~~~math
 H(W\mid U_i)\le k-m+O(1),
~~~

with an \(O(1)\) uniform in \(m\).

If \(m=o(k)\), the lower bound is \(k-o(k)\). Combined with \(H(W\mid U_i)\le\log_2 n\), one gets \(H(W\mid U_i)=k-o(k)\). The same holds along subsequences.

If \(m=o(k)\) fails, then \(\limsup m/k=\varepsilon>0\). Along a subsequence with \(m\ge(\varepsilon/2)k\), the upper bound yields \(H(W\mid U_i)\le k(1-\varepsilon/2)+O(1)\), which is not \(k-o(k)\).

**The regime \(m\asymp k\).** The entropy argument uses the total count \(n_k\) of width-\(k\) primes. It does not ask for primes in a prescribed class modulo \(2^m\). For \(m=\lfloor k/2\rfloor\) the fibre cap is \(O(2^{k/2})\), so the conditional entropy is \(O(k/2)\). Independent evaluation of that cap for \(8\le k\le 20\) tracks \(k-m+O(1)\) and stays a positive fraction below \(k\). Direct Shannon computation on the genuine run through width 16 shows the same split: for small \(m\) one has \(H(W\mid U_i)\ge\log_2 n-2m\), while at \(m=\lfloor k/2\rfloor\) the conditional entropy is already \(O(1)\) on those finite widths.

Progression theorems do not repair a cut at this precision. For \(x=2^k\), Siegel–Walfisz in the cited Harper notes controls moduli up to \((\log x)^A\), and Bombieri–Vinogradov gives an aggregate remainder for moduli up to \(\sqrt{x}/(\log x)^B\). Neither statement supplies a small relative error for every large modulus, and modulus \(2^k=x\) separates the primes. Also \(p\bmod 2^m\) reads a printed suffix, while \(X(w_p)\bmod 2^m\) reads the reversed prefix. The README correctly treats those ranges as context only.

When \(k-m=o(k)\), the first \(m\) parities determine a length-\(\ell\) frequency up to \((k-m)/(k-\ell+1)\), so only \(o(k)\) bits of conditional entropy remain. That is the complementary regime to \(m=o(k)\).

The auxiliary claims around the threshold were also checked. With \(h\log k=o(k)\) preceding gaps, at most \(h 2^k/k^3\) slots see a gap larger than \(k^3\), because the width-\(k\) primes span fewer than \(2^k\) integers. The surviving labels take \(2^{o(k)}\) values, and the conditional entropy stays \(k-o(k)\). A representative-row predictor then has positive fraction \(o(1)\) by a union of fixed-state rows, and on the actual trajectory \(\frac1n\sum_i|a_i-\widehat a_i|=\Gamma_k+o(1)\). Vanishing approximation error is therefore equivalent to the missing covariance estimate. The group-pair inequalities \(B^2\le\lceil n/(H+1)\rceil(B+2R_H)\) and \(R_H\le HB\) hold, and the proposed nonlocal input \(R_H=o(nH)\) is correctly left **Open**.

---

## 4. Challenge of the continuous offset control

The observations are the ordered primes and the genuine truncated states \(U_i\) at every prime entrance, including width changes. A trajectory starts at \((z,1)\) for one \(z\in\mathbb{Z}_2\) and uses the same bit update. No measure on \(z\) is used.

**Lifting.** For a fixed input, a prescribed infinite parity string determines the bits of \(z\) uniquely: adding \(2^t\) to the offset preserves the first \(t\) parities and adds the odd slope \(3^J\) at time \(t\), which flips the next parity. Independent checking on a 40-bit prefix confirmed the preserved prefix and the flipped bit. At a cut with fixed slope modulo \(2^m\), agreement of the next \(m\) parities is equivalent to agreement of the incoming offset modulo \(2^m\), because the slope is odd. The truncated observations are therefore exactly the genuine prefix of \(m_k\) parities in each block together with the cumulative output-one count modulo \(d_{m_k}\). Copying a finite initial segment enforces any requested finite precision of the initial zero. Every finite prescription is realized by one nonnegative integer offset.

**Exact slopes and the `01` test.** Fix \(\ell=2\) and \(\varepsilon=1/8\). In every late block keep the genuine prefix of length \(m_k=o(k)\) and replace the tail by \(1^u 0^v\), where \(u,v\) are the genuine tail counts of ones and zeros. Each block then has the genuine number of ones, so every later slope is exact. The prefix parities and those slopes force every truncated incoming state to match. The input words remain the increasing prime words. The constructed output has at most \(\lfloor m_k/2\rfloor+1\) occurrences of `01`, so its frequency tends to 0 and every late block fails. The row term is still \(O(k e^{-ck})\), hence \(\Gamma_k=1-O(k e^{-ck})\).

Independent reconstruction for all primes below 4096, with \(m=2\) and widths below 10 copied, produced a nonzero offset divisible by \(2^{\mathrm{early}+2}\). Every truncated cut matched modulo 4, every exact slope matched, every block-one count matched, and all 467 blocks of width at least 10 failed the `01` test. At width 12 the sorted control reproduced 255 bad blocks, product numerator 6089 and covariance numerator 58936, matching `expected.txt`.

The same lift realises the printed transition converse: a completion with the prescribed totals exists exactly when \(a\le\min(u,v+b)\). Exhaustive checking through tail length 12 confirmed the maximum \(\min(u,v+\mathbf{1}_{\mathrm{last}=0})\) and the synthesis formulae. At fixed precision with \(2^{m_k}=o(k)\), truncated slopes can be retained while any late pass/fail pattern is prescribed; that is a predictor obstruction, and it still leaves the genuine run untouched.

**What remains open.** The lift uses one offset chosen for the whole observed run. The actual initial offset is exactly zero. With the exact start and the exact prime input there is only one trajectory, so a second trajectory preserving both cannot exist. The README states that vanishing covariance for the distinguished zero lift is **Open**, and that there is no conclusion for a reciprocal-prime sum or for `BC-48`. The standing roster entry `BC-48` remains the decimal Copeland–Erdős constant, normal in base 10 by the published theorem already recorded there. No benchmark status is changed.

The obstruction is a limitation of arguments that see only the truncated boundary trace, even after exact slopes and exact gaps are restored. It does not exclude an estimate that uses the exact origin, a bound on the full integer carry, or observations inside a block.

---

## 5. Isolated replay and code audit

`verify.py` was copied into two clean temporary directories containing no other package files.

| Command | Result |
| --- | --- |
| `python -I -B verify.py` (clean temp dir 1) | Exit `0`, stdout `913` B, stderr `0` B, SHA-256 `117e53a26d9eb161566b0576dd00f351bf68493e7d09cefbe778188773f64bd4`, byte-for-byte match with `expected.txt`, pure LF |
| `python -I -B -O verify.py` (clean temp dir 2) | Exit `0`, stdout `913` B, stderr `0` B, same SHA-256 and byte-for-byte match |
| AST inspection of `verify.py` | `assert` nodes: `0`; `float` constants: `0`; true-division operators: `0`; `float` names: `0` |
| Line endings | `README.md`, `verify.py`, `expected.txt`, `.gitattributes` all pure LF |

Corrupted-input rejection: mutating the history check, the origin-lift check, or the truncated fibre cap each produced a nonzero exit and a `ValueError` traceback. A one-byte change to `expected.txt` is detected by the byte comparison. The checker uses `ValueError` through `check()` and never `assert`, so `-O` does not disable the tests.

The certificate follows every prime below 4096, checks the whole-input orbit, and reports finite `01` counts only. Those numbers do not establish the asymptotic fibre, entropy or covariance statements.

---

## 6. Summary verdict

**`ACCEPT WITH MINOR NOTES` (0 Blocker, 0 Major, 4 Minor).** Package H1's four-word fibre bound, the exact entropy threshold \(m=o(k)\), and the continuous offset obstruction with covariance tending to 1 on `01` are mathematically sound at the stated scope. Genuine increasing-prime covariance and `BC-48` remain open. Finite replay matches the committed certificate; that replay is a finite check, and this review is not independent human peer review.
