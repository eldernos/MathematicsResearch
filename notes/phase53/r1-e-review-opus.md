# R1-E review: Euler's dyadic floor 73/2, shift sparsity and ternary windows (W1-E)

Reviewer: R1-E-Opus (Claude Opus 5.5, high), Phase 53 cross-provider adversarial review.
Under review: [W1-E note](w1-e-limit-transitions-astra.md) and [verifier](../../scripts/phase53_e_limit_transitions_astra.py), base revision fb72071.
Scope: mathematics of §§1–6, the finite certificate of §4, the replay claims of §7, and evidence labels. The reviewer did not edit any W1-E file or benchmark file, and ran no Hail or git command.

**This is a cross-model AI review. It is not independent human peer review.**

## Verdict: **Accept with minor fixes**

The headline theorem \(\liminf_{n\to\infty}2^n\|2^ne\|\ge 73/2\) holds at the claimed evidence level: **Paper proof** plus **Finite certificate**, with Jacobi reciprocity as **External input** and the Phase 52 kernel-verified lattice theorem `pade_odd_half_integer` as input. I rebuilt the 56-branch reciprocity sieve from scratch with independent code. It agrees with the verifier: (73,1) is the only survivor, on even \(k\) with \(N=n+1\equiv9\bmod5544\). The bound \(79/2\) off that class also holds, as does the \(O_U(1+\log^*N)\) shift count, which is correct as stated and is not \(O(\log N/\log\log N)\). The ternary-window theorem also holds. I found no Critical or Major issues. The four Minor findings concern how complete the mechanical checks are and how clearly the paper is presented.

| # | Severity | Finding |
|---|---|---|
| m1 | Minor | The special rows (5,−3), (1,25) and (1,57) apply hand-derived reciprocity reductions without the generic moving-rule code or its CRT symbol cross-check. For (5,−3) the deduction "N odd" from \(r=-1\) is never executed; the script simply tests odd \(N\). |
| m2 | Minor | The verifier locates the 2-adic root classes only by searching \(k<4096\). Extending them to all \(k\) relies on (1)/(1a), which the script checks only on index pairs up to 128. Direct periodicity of \(R_k\) modulo \(2^{14}\) and \(2^{16}\) would close this gap mechanically. I ran that check and it holds. |
| m3 | Minor | The note never says that the theorems are asymptotic, or whether the thresholds are effective. With \(U=37\) the lattice error \(64U^2/k\) drops below 1 only once \(k>87{,}616\). The §7 window scan up to \(n\le150\) is a finite measurement and does not bridge that gap. |
| m4 | Minor | The note never connects \(D_k\) to the continued fraction. In fact \(E_k/D_k=h_{3k-2}/q_{3k-2}\), and the interleaved convergents have denominators \((D_k\pm D_{k-1})/2\), which are the product-one forms. Without this, readers cannot audit the indexing against \([2;1,2,1,1,4,\dots]\). |
| n1 | Nit | In §6, "\(m-5\ge2^{n-5}\)" is stated without derivation. The sharp chain is \(l\ge k+2^{\,n+1-c}\) and \(m\ge l-3\). |
| n2 | Nit | The stdout line "9D[k]+D[k-1] powers … [(2, 6)]" is a string literal. It is guarded by `require(first_survivor == [(2, 6)])`, but it is not produced by formatting the computed value. |
| n3 | Nit | The AST audit would miss a runtime float made by a negative exponent in `**`. The script contains no such expression. |
| n4 | Nit | Parts (c) and (f) could state the full residual class: \(k\equiv386\bmod4096\) and \(N\equiv9\bmod5544\). |
| n5 | Nit | The radix-\(2^\alpha3^\beta\) extension in §6 is very compressed. It does not discuss coordinates that are both even (\(q,p\) both odd) or the role of \(v_p(a)\). The argument is correct but terse. |

## 1. The 2-adic and modular engine of the 73/2 proof

### 1.1 Indexing and recurrence (no off-by-one)

The note never uses the partial quotients \(q_k\) of \(e\) directly. It works with the Padé subsequence \(X_{k+1}=(4k+2)X_k+X_{k-1}\), with \(D_0=D_1=1\), \(E_0=1\) and \(E_1=3\). I compared this independently with the convergents \(h_i/q_i\) of \([2;1,2,1,1,4,1,1,6,\dots]\), using 1,500 partial quotients:

- \((E_k,D_k)=(h_{3k-2},q_{3k-2})\) for \(1\le k<400\), with values 3/1, 19/7, 193/71, 2721/1001, ….
- \(E_kD_{k-1}-E_{k-1}D_k=2(-1)^{k-1}\) for \(1\le k<400\).
- The convergent denominators that are powers of two, among the first 1,500, are exactly 1, 1, 4 and 32. These match the note's exceptions 4 and 32.
- The backward recurrence reproduces \(D_{-j-1}=-D_j\) for \(0\le j<29\). I computed it directly rather than assuming the reflection.

The interleaved convergents satisfy \(3=(D_2-D_1)/2\), \(4=(D_2+D_1)/2\), \(32=(D_3-D_2)/2\) and \(39=(D_3+D_2)/2\). So the non-Padé convergents and the semi-convergents \(cD_k\pm D_{k-1}\) are simply forms \(F_{a,b}\) with particular small \((a,b)\). They fall inside the \(|ab|\) enumeration; nothing slips through the lattice reduction (see m4).

### 1.2 The reduction and the factor of two

The basis \((D_k,E_k),(D_{k-1},E_{k-1})\) has determinant \(\pm2\), so it spans \(\{(x,y):x\equiv y\bmod2\}\). With \(q=2^n\) even and \(p\) odd, \((q,p)\) lies outside this lattice and \((2q,2p)\) lies inside it. This gives \(2^{n+1}=aD_k+bD_{k-1}\) with \(a\) and \(b\) both odd, and \(N=n+1\) is the correct exponent.

The Lean statement `pade_odd_half_integer` (ClassicalDigitObstructions.lean:310) has index \(k+1\), sign \((-1)^k\) and error \(64U^2/(k+1)\). The note's "index one greater" remark is therefore correct.

I re-derived the expansion of \(q(qe-p)\) as \(\sigma ab/2+\sigma b^2x/2+r^2D_k\varepsilon_k\), where \(x=D_{k-1}/D_k\). The sign congruence \(\sigma ab\equiv-1\bmod8\) holds whenever \(v_2(F)\ge3\). Products 75 and 77 are excluded for both signs, and \(+73\) is excluded, which leaves \(-73/2\) and \(+79/2\) as the next candidates.

Every hit with \(C_n\le U\) and an odd nearest numerator gives some representation with \(|ab|\le2U+1\) at the scale-selected \(k\). The representation exists for every \(k\); its content is the bound on \(|ab|\). The sieve excludes \(F_{a,b}(k)=2^N\) at every large \(k\), so it does not matter which \(k\) the reduction picks.

The coordinates are odd because of parity. Opposite signs are covered because \(b\) ranges over \(\pm\). We may take \(a>0\) because \(D_k/D_{k-1}\to\infty\), and the pair is primitive because an odd common factor would divide \(2^N\). The reduction for even numerators, \(C_n=4^vC_{n-v}\), is correct and gives \(\ge146\).

Sanity check: \(73D_2+D_1=512=2^9\) corresponds to \(n=8\). At \(n=8\) the nearest numerator is 696, which is even, not the numerator 695 from the form, and \(C_8\approx30.68\) comes from the exceptional denominator 32. This is consistent with the note's finite exceptions.

### 1.3 Independent re-implementation of the sieve (stdin, `python -I -B -`, no files left)

I wrote the following independently of the verifier's code and used only its row data (moduli, periods and anchors) as certificate input.

1. **Root classes without (1)/(1a).** I iterated the Möbius map \(R_{k+1}=4k+2+R_k^{-1}\) from \(R_0=-1\) and checked that \(R_{4096}\equiv R_0\bmod2^{14}\) and \(R_{16384}\equiv R_0\bmod2^{16}\). Because the coefficients have those periods, \(R_k\) is periodic modulo those powers for every \(k\). I then found the roots of \(aR_k+b\) over a full period. Each even pair has exactly one even root modulo 4096 at precision \(2^{14}\). Each odd branch has exactly one class modulo 4096 at precision \(2^{16}\). Examples: (73,1) has root 386, (9,1) has 2098 (which is 50 modulo 128, as the note says), and (1,9) has 1998.
2. **Branch roster.** Pairs with \(a>0\), \(\gcd(a,b)=1\), \(9\le|ab|\le73\) and \(a\equiv b\bmod8\) give **48** even pairs. Pairs with \(64\mid a+b\) give 4 pairs on 2 classes each, so **8** odd branches. That is 56 in total, matching the rows exactly. Every other primitive pair with \(|ab|\le73\) has \(v_2\le2\) on even \(k\) and \(v_2\le5\) on odd \(k\); I checked this over \(k<600\) as well as by the proof.
3. **Prime images.** For each modulus I ran the actual recurrence over \(k\in[0,2p)\). I checked that the state returns to \((D_0,D_{-1})\) at step \(2p\), and that it equals \((-D_0,-D_{-1})\) at step \(p\). That sign flip at \(p\) is exactly the interpolation \(F(k)\equiv(-1)^{k-r}F(r)\bmod p\) used in (4a). I also confirmed primality and \(2^L\equiv1\bmod p\).
4. **Moving modulus.** I computed \(G=(-1)^{k-r}F(r)\) from the backward-extended \(D\), factored \(G\) completely, took its squarefree kernel, and read off \(t\) from the root (\(t\le9\) in every case). For each tuple I built a CRT lift and computed \(\big(\mathrm{kernel}/w\big)\) **directly** with my own Jacobi routine, which I tested against Euler's criterion and multiplicativity. I did not use the note's reciprocity-reduced formula. I also iterated the projection over the anchors until it stopped changing, which is at least as strong as the verifier's single pass.
5. **Separate check of the interpolation.** I verified \(\big(F(k)/w\big)=\big(G/w\big)\) and \(F(k)\equiv G\bmod p\) for every odd \(p\mid w\). The test covered 9 pairs, anchors \(-6\le r\le6\) and \(k<700\): 80,613 instances, with no failures.

Results, all identical to the verifier:

| Branch | Result |
|---|---|
| 46 SMALL rows | empty, except (1,57) → [6] mod 504 and (73,1) → **[9] mod 5544** |
| 8 ODD rows | empty, except (1,63; k≡3) → [9] mod 504 and (65,−1; k≡3) → [6, 1854, 2778] mod 5544 |
| (5,−3), L = 41832, anchors −1, 3 (S = {167}) | empty (the anchor −1 forces N odd automatically) |
| (1,25) | stage 1 → [5] mod 2520; stage 2 at L = 27,160,560, anchor 5 (S = {21557}) → empty |
| (1,57) at L = 57960 | **58** of 115 lifts pass the 25/47 rule at r = 3; the remaining primes then empty the list |
| (1,63; 3) lift, L = 5544, anchors −5, 4 | empty (G kernels 7·19·67 and 7·17·23, as the note states) |
| (65,−1; 3) lift, L = 626472, anchor 2 (G = −2·227) | empty |

I checked the worked examples by hand. For (9,1) at \(r=3\), \(G=-646\) and the condition is \(((k-3)/17)((k-3)/19)=1\); at \(N=6\) the only images are \(k\equiv2\) at both 17 and 19, and that product equals \(-1\). The signs for (3,−5) at \(r=-1\), for (5,−3) with \(N\) odd and 167, and for (1,25) with 21557 all match.

### 1.4 Small indices and pairs with \(|ab|\le79\)

Over all odd pairs with \(a>0\) and \(|ab|\le73\), including non-primitive ones, and \(1\le k\le20\), powers of two occur at \(k=1,2,3,4\) with 47, 21, 3 and 1 choices. At \(k=3\) the pairs are \((1,-9),(1,-1),(1,63)\), and at \(k=4\) the pair is \((1,-15)\). I checked \(D_k-73D_{k-1}>2^{16}\) for \(20\le k<1200\), so \(N\ge17\) for \(k\ge21\) and the root-class sieve applies there. The classification for \(|ab|<73\) is therefore complete.

Of the four pairs with \(|ab|=73\):

- (73,1) survives.
- (1,73) is excluded by its row.
- \((1,-73)\) and \((73,-1)\) have bounded \(v_2\).

So attaining \(73/2\) is equivalent to infinitely many solutions of \(73D_k+D_{k-1}=2^{n+1}\). Both directions check out, including \(E_kq-D_kp=\sigma\), which forces \(p\) odd. Products 75 and 77 are excluded by the sign congruence. Product 79 enters only through \((1,-79)\) and \((79,-1)\) on even \(k\). The note claims nothing beyond the lower bound \(79/2\) there, which is consistent.

## 2. The \(O_U(1+\log^*N)\) shift count is correct

The concern was that factorial growth of \(D_k\) inverts to \(\log N/\log\log N\). That inversion governs only the relation between \(k\) and \(n\) within a single hit, \(k=O(n/\log n)\), and the proof needs only the weaker \(k\le n+3\).

The tower comes from the 2-adic isometry *between two hits*. Take hits \(n<m\) with the same pair and the same index class, at indices \(k\) and \(l\). Then \(v_2(aR_k+b)=n+1<m+1=v_2(aR_l+b)\). The ultrametric equality gives \(v_2(R_l-R_k)=n+1\), and (1)/(1a) give \(v_2(l-k)=n+1-c\) with \(c\in\{2,4\}\). Since \(0<k\le n+3<2^{n+1-c}\) for large \(n\), we get \(l\ge2^{\,n+1-c}\). From \(D_l\le4\cdot2^m\) and \(D_l\ge2^{l-1}\), \(m\ge l-3\ge2^{n-3}-3\). The exponents therefore grow at least like an iterated exponential, so each of the finitely many pair/class choices contributes \(O(\log^*N)\) hits.

Even numerators add only boundedly many translates (\(v\le V(U)\)). The argument is sound; n1 only asks for the sharp inequality. The radix-\(2^\alpha3^\beta\) extension is correct for the same reason: \(v_3(R_l-R_k)=v_3(l-k)\) on classes mod 3, all \(D_i\) are units, and the fixed \(v_p(a)\) term is absorbed (n5).

## 3. Ternary windows \([n+1,2n]\) contain a transition

- **Digit bounds.** A run of length \(h\ge n\) starting at position \(n+1\) gives:
  - for zeros or twos, \(3^n\|3^ne\|<1\);
  - for ones, \(2\cdot3^n\|2\cdot3^ne\|\le2\), because the fractional part lies within \(3^{-h}/2\) of \(1/2\).

  Positions start at 1, and the window \([n+1,2n]\) has exactly \(n\) digits. The indexing is correct.
- **Estimate (5).** Both bounds contradict (5), \(\liminf q\|qe\|\ge5/2\) over \(q=s2^u3^v\). The proof of (5) is sound:
  - \(\gcd(D_j,6)=1\), so \(D_j\nmid s\) for large \(j\) and the coordinates are nonzero;
  - equal parity rules out \(|ab|=2\);
  - for \(|ab|\in\{1,4\}\) the \(\{2,3\}\)-part is \(O(k^4)\), using the Phase 51 valuations and (4);
  - for \(|ab|=3\) it is at most 4;
  - all of these are far smaller than \(2q/s\ge D_k/(2s)\).
- **Checks I ran.** (4) and \(R_j\bmod3\) for \(k<1200\), and the adjacent identity for \((R_h+1)/h\) exactly at \(h=3,6,\dots,57\).
- **Finite measurement only.** Over \(q\in\{3^n,2\cdot3^n\}\) with \(5\le n<3000\), the minimum of \(q\|qe\|\) is about 41.3. This is consistent with the theorem but is not evidence for it (see m3).

The binary successor-length lists in §6 also check out: the doubled magnitudes \(73,\dots,121\) and \(79,\dots,127\), the identity \(C_n=64(1-\|2^te\|)\), and the length sets \(\{1,2,3,4\}\) and \(\{1,2,3,6,7\}\).

## 4. Replay and AST audit of the verifier

| Check | Result |
|---|---|
| `python -I -B scripts/phase53_e_limit_transitions_astra.py` | exit 0, stderr 0 bytes |
| `python -I -B -O …` | exit 0, stderr 0 bytes |
| stdout | 1,290 bytes each run, byte-identical (`cmp`), ASCII, LF only (0 CR); captured as raw bytes through a Git Bash redirect, not a PowerShell pipeline |
| stdout SHA-256 | `23e0be90ffa7ce4c032763e86342c33b28d316c656070c8c1d3e76aaedfb8ad3`, matching the note |
| script SHA-256, before and after | `99e0b7a48b4fe74900ea98a8cb0d575fa179fab0e2c588ff98a741a4dc007ebb`, matching the note; 21,082 bytes, LF, ASCII |
| AST (independent walk) | Div 0, Assert 0, float/complex constants 0; FloorDiv 6, Pow 10 (all with non-negative integer exponents) |
| Imports | `ast, hashlib, sys, functools.lru_cache, itertools.product, math.gcd, math.isqrt, pathlib.Path` |
| Side effects | reads only its own source (`Path(__file__).read_bytes()`); the only write is `sys.stdout.buffer.write`; no file I/O, eval, exec or subprocess |

Environment: Windows 11, CPython 3.13.13. Each run took about 2.5 s.

## 5. Evidence labels and benchmark hygiene

- Labels are separated correctly:
  - **Paper proof** with a §4 **Finite certificate** for 73/2, 79/2, the shift count and the ternary windows;
  - **External input** for Jacobi reciprocity;
  - **Conditional** for the hypothetical valuation bound in §6;
  - **Open** for attainment of 73/2, divergence of \(C_n\) and a transition coefficient above 1.

  The finite digit scans are presented only as finite measurements. The note correctly says the new results are not Lean-verified, and the Lean names it cites all exist (`pade_odd_half_integer`, `pade_polynomial_mod8192`, `padeDenominator_adjacent`, `eulerEvenDenominator_valuation_even`, `eulerEvenDenominator_power_two_iff`).
- The note says that no benchmark status changed. The session-start working-tree snapshot shows only untracked Phase 53 notes and scripts and no modified tracked files. The reviewer ran no git command and changed no benchmark file. A status change for BC-entries on \(e\) would require registry entries; none is proposed.
- The note states that self-review and cross-model review are not independent human peer review. This review restates it: **cross-provider AI review is not independent human peer review.**

## 6. Requested fixes

1. **m1.** Route (5,−3), (1,25) and (1,57) through `small_cover` with explicit anchors and candidate lists, so the anchor-(−1) parity rule and the 167, 21557 and 5·47 symbols get the CRT cross-check.
2. **m2.** Add the periodicity check \(R_{4096}\equiv R_0\bmod2^{14}\) and \(R_{16384}\equiv R_0\bmod2^{16}\) to the verifier. It makes the root classes independent of (1)/(1a) for all \(k\).
3. **m3.** State that the floors and window theorem hold for \(n\ge n_0\) with \(n_0\) effective but not computed. For example, \(k>87{,}616\) suffices for the half-integer pinning at \(U=37\).
4. **m4.** Add one sentence identifying \(D_k=q_{3k-2}\) and the interleaved denominators \((D_k\pm D_{k-1})/2\).
5. Optional nits n1–n5.
