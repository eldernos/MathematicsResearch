# Phase 94 Package G2 independent adversarial review

**ACCEPT WITH MINOR NOTES** — **0 Blocker / 0 Major / 1 Minor**. The growing-lag equivalence, the whole-prefix signed carry-phase criterion, the \(2^{k-o(k)}\) approximation limitation, and the finite certificates survive reconstruction. The single minor note is a covariance-scope sentence that does not change any displayed theorem.

I audited commit `4a8726e240b1a534363409a6214d97b5271e45d4` (tree `4dfad092c7b072ed51c176c36f300a5bf25b227b`). The commit message is “Reduce continuing prime covariance to signed carry sums and bound phase approximation”. The package records base `08b0ee98d904eb35add3838b6618a78c3519f707`, tree `c1a9df61a77a84996270759b5d0000759b7eb261`, which is an ancestor of the audited commit. I read `AGENTS.md`, `docs/phase94-dispatch.md` (§G / G2), every file under `notes/phase94/Primes/`, and `notes/phase93/Primes/README.md` (`GF-672`). Package files are pure LF:

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `README.md` | 28103 | `b96f72ce5ff669b329be297f6d72c9a6bf5b14bb9b990e8f6f2d79d043f256ac` |
| `verify.py` | 9189 | `fbb1008d80c52c45b512a26f7d565cb3d07c07c48802fab5f61c22196244816e` |
| `expected.txt` | 3561 | `08c5b63cdb69842aefbd63425cb94173a871ed220e4fadf804118b2505b367cc` |
| `.gitattributes` | 19 | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |

This was an informed cross-family review by Grok 4.7 of the proofs, inherited `GF-672` conventions, code and dispatch §G2. I used repository sources and independent mathematical and computational reconstructions. I did not retrieve the external BV/EH/GRH PDFs. Finite checks certify only finite inputs. Cross-model review is not independent human peer review.

## Findings

### Blocker

None.

### Major

None.

### Minor

1. **Covariance comparison omits the `GF-672` input-alphabet distinction** (`notes/phase94/Primes/README.md:43-59`). After defining \(a_i\) for an input, output or aligned-pair test, the note states that the `GF-672` covariance tends to zero exactly when \(B/n\) does, because the independently sampled subtraction is \(O(k e^{-ck})\). `GF-672` (`notes/phase93/Primes/README.md:58-59`) records that the input-only covariance is identically zero. For an input test the failure indicator depends only on the prime word, so the subtracted term equals \(B/n\) and the covariance vanishes whether or not \(B/n\to 0\). The lag criterion of §1 and the signed-sum criterion of §2 do not use this sentence. For input tests one still has \(B=o(n)\) by the elementary count of atypical \(k\)-bit strings and \(n\sim 2^k/(2\log 2^k)\), which is a different argument.
   - **Resolution test:** Restrict the \(O(k e^{-ck})\) subtraction and the covariance equivalence to output and aligned-pair tests, and restate the `GF-672` input-only vanishing. Confirm that §1–§2 continue to treat every alphabet through the raw indicators \(a_i\).

## 1. Growing-lag equivalence

The dispatch asks for \(R_H=o(nH)\) if and only if the bad fraction vanishes when \(H\to\infty\) and \(H<n\), paying the diagonal. The note uses the index convention
\[
P(d)=\sum_{i=1}^{n-d}a_i a_{i+d},\qquad R_H=\sum_{d=1}^H P(d),
\]
with empty sums zero, no wrapping and no inter-width lag (`README.md:47-53`). Groups of size \(H+1\) give the identity
\[
B+2R_H=\sum_r (b_r^*)^2+2E
\]
because every within-group pair has lag at most \(H\). Cauchy–Schwarz yields \(B^2\le g(B+2R_H)\) with \(g=\lceil n/(H+1)\rceil\), and \(R_H\le HB\) by charging at most \(H\) followers to each positive. The hypothesis \(H<n\) gives \(n/(H+1)\ge 1\), hence \(g\le 2n/(H+1)\). The normalized form is
\[
\Bigl(\frac Bn\Bigr)^2\le\frac2{H+1}\frac Bn+\frac{4H}{H+1}\frac{R_H}{nH},\qquad\frac{R_H}{nH}\le\frac Bn.
\]
If \(H\to\infty\) and \(R_H=o(nH)\), then \(B/n\to 0\). The converse needs only \(R_H\le HB\). A fixed \(H\) leaves the diagonal cost, and positives spaced \(H+1\) apart give \(R_H=0\) at density \(1/(H+1)\). Both \(H=\lfloor\log_2 k\rfloor\) and \(S=\lfloor\sqrt n\rfloor\) tend to infinity. The table remark that \(H=2=n\) at width 4 only adds an empty lag is accurate (`README.md:84-85`). Exhaustive checking of every binary row of length \(2\le n\le 10\) found no failure of the identity or the two inequalities.

`GF-672` already contained the same grouping for \(H=\lfloor\sqrt n\rfloor\). The present write-up makes the diagonal payment explicit for every \(H\to\infty\) with \(H<n\).

## 2. Whole-prefix signed sums and the BV/EH/GRH comparison

The inherited conventions match `GF-672`. Primes are printed high bit first from 2, beginning `10 11 101 111 1011`. Those chronological bits are the successive low bits of the auxiliary 2-adic input, so 11 contributes \(1+4+8=13\). The run starts once at \((C,M)=(0,1)\) with unit slope and is never reset across primes or widths. Width-\(k\) classes are the primes in \([2^{k-1},2^k)\), with both 2 and 3 included at width 2. Frequencies use the \(k-\ell+1\) overlapping internal starts, and failure is the strict inequality (`README.md:23-46`, `verify.py:93-97`).

The expanded carry identities
\[
M_t=3^{J_t},\qquad 2^t C_t=3^{J_t}D_t+A_t,\qquad A_{t+1}=3^{e_t}A_t+2^t e_t
\]
hold by induction from the zero offset. An auxiliary lift \(z\) would replace \(D_t\) by \(D_t+z\); that term is absent from the genuine weights. The phase \(\mathrm e_Q(v C_t)\) is exactly \(\mathrm e_{2^{t+m}}(v(3^{J_t}D_t+A_t))\) on the slope class \(J_t\equiv s\pmod{d_m}\).

Inequality (1) reconstructs as follows. For each relative start \(r\), the restricted mean of the \(L=k-m+1\) indicators differs from the full frequency by at most \((h-L)/h=(m-\ell)/h\): after scaling by \(h\), both the missing-mass term and the length correction lie in \([0,m-\ell]\). Averaging over \(r\) preserves the bound and produces the average of the window frequencies. Squaring costs at most twice that change, and the square of the average window error is at most the average of \(F_s\). Exhaustive binary indicator strings for \(\ell\le 3\), \(m\le\ell+4\) and \(k\le m+8\) never exceeded \((m-\ell)/h\), and the comparison \((f-q^{-\ell})^2\le\mathrm{avg}\,F+2(m-\ell)/h\) never failed.

The Walsh signs of a nonempty mask on a uniform \(k\)-bit string are independent fair signs because the linear forms have distinct last nonzero positions. The exponential-moment argument then gives (2). Fourier inversion splits \(F_s\) into \(U_s(c)+V(x)-\mu\) and the mixed terms; the mixed average is \(\mathcal M_{k,m}\). For an output test, \(V\) is constant. For an input test the mixed term vanishes. The output Walsh support claim is also correct: if \(Q/\gcd(v,Q)=2^a\), flipping bit \(a-1\) changes the sign of \(\mathrm e_Q(v 3^s x)\), so only masks with maximum bit \(a-1\) survive. Direct Walsh transforms for \(2\le m\le 5\) found no extra support.

The conditional deduction (3) takes \(k\to\infty\) at fixed \(m\), then a subsequence in \(m\). Target (4) is stronger and is not claimed necessary. The family criterion correctly derives (3) from lag bounds for every word and every rational tolerance, and it claims no converse at one tolerance.

The progression comparison keeps the printed-bit moduli \(r_j=2^{k-j-a}\) and aligned intervals of length \(\Delta_j=2^{k-1-j-b}\). Direct evaluation of the masks for \(3\le k\le 9\) confirmed the period, the flip by \(r_j/2\), and constancy on aligned intervals. The table records the standard endpoint quantifiers: Bombieri–Vinogradov as a sum of worst-class errors up to \(Y^{1/2}/(\log Y)^{B_0}\); Elliott–Halberstam as the same aggregate form up to \(Y^\theta\) for each fixed \(\theta<1\); GRH as an individual bound. The note states that about half the columns exceed the Bombieri–Vinogradov range, that Elliott–Halberstam would still leave the history weights, and that an absolute GRH sum over \(\varphi(r)\) classes is \(o(n)\) only for small moduli. The first unsupported implication is that none of these estimates, nor the input bound (2), supplies the signed saving with the genuine weights. Lines 468–469 leave open whether BV, EH or GRH can assist a different proof. That matches the dispatch rule that failure to apply those hypotheses does not prove they cannot imply the target.

The continuing reciprocal-prime sum and decimal Copeland–Erdős (`BC-48`) remain separate from this auxiliary parity stream (`README.md:595-597`). No benchmark status is changed.

## 3. The \(2^{k-o(k)}\) approximation limitation

This is the new obstruction on the actual run. For fixed \(m\ge 2\) and odd \(v\), each genuine slope-labelled vector is one-hot with a unimodular phase. Distinct supports have \(\ell^1\) distance 2, and distinct phases on one support have distance at least \(2\sin(\pi/Q)\), so \(F(w)=(-1)^{s+c}\) and \(G(w)=(-1)^s\) are Lipschitz with constants \(K_m=1/\sin(\pi/Q)\) and \(1\). The McShane extension preserves those constants.

The decoder identity is exact on the genuine trajectory. Since \(d_m\) is even, \(s=J_t\bmod d_m\) determines \(J_t\bmod 2\). The update \(e_t\equiv C_t+b_t\pmod 2\) and \(J_{t+1}=J_t+e_t\) give
\[
F(w_{p,j})G(w_{p,j+1})=(-1)^{b_t}.
\]
I checked this identity on the genuine run through width 8, and the two-bit formulae of §2 on every \((s,c,x)\). The product-difference loss summed over \(L-1\) positions is at most \((1+K_m)\) times the \(\ell^1\) error. For a fixed predicted sequence the \(L-1\) input signs are consecutive bits of the prime, hence independent under the uniform string law, and the exponential moment is at most \((\cosh\lambda)^{L-1}\). Maximizing over a list of size \(N\) and comparing primes with all \(X=2^k\) strings produces (6).

If \(\log N=o(k)\), first \(k\to\infty\) and then \(\lambda\downarrow 0\) give \(\liminf D\ge 1/(1+K_m)\), equal to \(\sqrt2-1\) at \(m=2\). If \(D=o(1)\), then \(\liminf k^{-1}\log N\ge\lambda-\log\cosh\lambda\) for every fixed \(\lambda\), hence at least \(\log 2\). Thus mean absolute error tending to zero requires at least \(2^{k-o(k)}\) candidate sequences. One sequence per prime attains that exponent, and finitely many slope labels may be combined by a Cartesian product because \(m\) is fixed. The limitation concerns absolute approximation of the labelled weights. It permits cancellation in a signed sum, a different combination of labels, or extra information at each position.

The two-bit expansion \(16F_s(c,x)=3+2(-1)^y-4\Re(\mathrm i^y)\) and the identity \(2\mathrm i^y=\mathrm i^c(-1)^{b_{t+1}}(1+\mathrm i^{3^s}+(1-\mathrm i^{3^s})(-1)^{b_t})\) both hold on all 32 triples. The transition sign equals \(\Re((1+\mathrm i)\mathrm i^y)\). On the `BA-362` sorted lift the mean of that sign tends to 1, so the maximum of the four corresponding \(W\) values is at least \(1/4-o(1)\). That rules out uniform (4) over those lifts and supplies no lower bound for any genuine \(W\).

I found no hidden appeal to a reset origin, no replacement of the genuine state by a truncated entrance, and no rewriting of the desired covariance as the limitation itself.

## 4. Finite measurements and controls

The fixed test is the `GF-672` output word `01`, \(\ell=2\), \(\varepsilon=1/8\), with strict failure \(2|4u-(k-1)|>k-1\). Independent packed iteration through width 12 reproduced the genuine zero-offset rows, including 19 bad blocks of 255 and 18 pairs through lag 15. Independent affine-cut reconstruction through width 21 reproduced the zero, plus and fifth rows of `expected.txt`. An independent modulo-four cut predictor reproduced the cut rows at widths 12 and 21, including the two-bit agreement with the genuine output.

The \(+1\) perturbation coalesces with the zero run at exactly \(t=6186\). Direct iteration on the packed prefixes gives equal carries and slopes, 3084 ones in each record, and a differing parity at bit 6185. The first equality of the two shortcut carries occurs at time 6186, after 6064 bits through width 12 and 122 further bits. Widths 14 through 21 then have identical zero and plus rows, while width 13 still differs. The fifth start remains unmerged at that time. These are finite certificates for the indicated prefixes only.

The width-12, width-21 and width-24 table entries match the integer rows:
- width 12 zero: \(19/255\), \(2/765\), \(18/3825\), lag-1 count 0;
- width 21 zero: \(1976/73586\), \(198/294344\), \(14249/19941806\), lag-1 count 55;
- width 24 zero: \(7599/513708\), \(467/2054832\), \(80135/367814928\), lag-1 count 114.

At width 24 the cut predictor has 7438 bad slots against 7599 on the genuine run, and 2107 pairs through lag 4 against 467. The note labels every such figure a finite measurement and infers no trend or limit (`README.md:471-518`). Default replay stops at width 21; widths 22–24 are documented as a longer `--extended` measurement.

## 5. Isolated verifier replay

I copied `verify.py` and `expected.txt` into an empty temporary directory and ran CPython 3.13.13.

| Command | Exit | Stdout | Stderr | Match |
| --- | ---: | ---: | ---: | --- |
| `python -I -B verify.py` | 0 | 3561 bytes | empty | byte-identical to `expected.txt` |
| `python -I -B -O verify.py` | 0 | 3561 bytes | empty | byte-identical to `expected.txt` |
| `python -I -B verify.py --extended` | 0 | 4353 bytes | empty | SHA-256 `b42c81212e8d36311fb13a1ee2748de012d8666f405b882d833ccfb4a3b030f8` |
| `python -I -B -O verify.py --extended` | 0 | 4353 bytes | empty | same hash; rows through width 21 agree with the default transcript |

AST inspection of `verify.py` found zero `assert` statements, zero float or complex literals or constructors, and zero true-division operators. All checks use `check`, which raises `ValueError` even under `-O`.

Deliberate corruptions failed cleanly:
- `self_test()` succeeded in both modes, including rejection of the planted false pair totals;
- `diagonal([1,0,1,0,1], 1, 99)` raised `diagonal identity` in both modes;
- flipping the first genuine output bit from 1 to 0 was rejected as `wrong continuing parity` in both modes;
- replacing the merger time 6186 by 6185 was rejected as `no merger`;
- `verify.py --nope` exited 1 with empty stdout and `ValueError: usage: verify.py [--extended]`.

The default successful runs already execute the built-in origin and pair-count corruptions before printing `OK`.

## Scope

The package proves a paper equivalence, a paper reduction, and a paper limitation, together with finite integer certificates. Cancellation of the mixed sums for the zero start remains open, as the note states. Finite checks certify only the finite inputs actually tested. Cross-model review is not independent human peer review.
