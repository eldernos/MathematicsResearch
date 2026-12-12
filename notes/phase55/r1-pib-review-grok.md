# R1-PiB review of W1-PiB (lagged discrepancy of π) — Grok

**Reviewer:** R1-PiB-Grok (xAI Grok 4.7), cross-provider adversarial review of the OpenAI Astra lane.
**Audited:** [w1-pi-discrepancy-astra.md](w1-pi-discrepancy-astra.md) and [scripts/phase55_w1_pi_astra.py](../../scripts/phase55_w1_pi_astra.py).
**Branch:** `research/phase-55-classical-recurrence-and-discrepancy` at `9407400e45ae9e3b33778b608d69cd4a0f5775ef`. The two audited files are untracked. The cited mathematics commit `963f0f3592bd89d76ec3077549c71da071d96572` exists.
**Provenance disclaimer:** This is a cross-provider AI review. It is not independent human peer review, and it does not change any evidence label or benchmark status.

## Verdict

**Accept with minor fixes.**

I re-derived the finite displacement lemma from the Lean half-open definition, the uniform \(1/(40N)\) head error, the cofactor orders, the label-zero square identity, and the sparse measure-3 counterexample. I also replayed the verifier and ran a separate exact-arithmetic stress test. No Critical or Major defect. The \(N=96\) bound \(D_{96}(\pi;16)\le 175/192\) is a finite certificate and is not promoted to an asymptotic discrepancy bound.

## Findings

### Critical

None.

### Major

None.

### Minor

**M1. Section 3 is labeled Conditional, but the equivalences are proved.** The statements

\[
 D^-(\pi;16)<1 \Longleftrightarrow \limsup_N R_N^*>0,
 \qquad
 D^+(\pi;16)<1 \Longleftrightarrow \liminf_N R_N^*>0
\]

follow from Sections 1–2 with no extra hypothesis. They are **Paper proof**. The missing positive-density estimate on the rational heads is **Open**, which the last paragraph already says. Put **Paper proof** on the equivalences.

### Nits

**N1.** In the displayed link for \(\Delta H\), a stray vertical bar sits in front of \(\Delta H\). The identity \(\Delta H=(16^h-1)H_n+C_{n,h}\) is true, and \(\Delta H>0\), so an absolute-value reading is numerically the same. Close or delete the bar.

**N2.** The sentence that native head differences are eventually at least \(1/18\) is followed by "Thus" and the discrepancy bound with denominator 17. The \(1/17\) comes from the true orbit \(\|(16^h-1)16^n\pi\|\ge 1/17\). The head lower bound \(1/18\) is a separate approximation statement. Split the two sentences.

**N3.** The inequality \(D_{96}(\pi;16)\le 175/192\) appears in the lead. Section 6, under **Finite certificate**, records the count 68 and the denominator 96 but does not restate the bound. Add the one-line deduction \(68/(8\cdot 96)=17/192\) there.

**N4.** The exponent \(\eta=711/100\) is on the valid side of Zeilberger–Zudilin only because \(\mu(\pi)\le 7.103205334137\ldots<711/100\). Write that comparison next to \(\eta\), as the Phase 54 note does. Salikhov's \(7.6063\) does not justify this exponent.

**N5.** When \(c=c(N)\) is allowed to grow, an infinite set of successes \(A_{N,h(N)}(c(N)x)\ge\delta\) gives \(D^-\le 1-\inf\delta/c(N)\) only when that infimum is positive. The per-cutoff bound \(D_N(x;b)\le 1-\delta_N/c(N)\) is correct for every \(N\), and the fixed menus \(\{1,9\}\) and \(\{1,4,7\}\) have uniform losses 9 and 7. One clause stating the positive-infimum requirement would lock the liminf sentence to those menus.

**N6.** `audit()` does not reject a negative integer power. In Python, `2**-1` is a float and is not an `ast.Div` node. The present source has none: the independent walk found no `ast.Div`, no `ast.Assert`, no float or complex constant, no negative `ast.Pow`, and no reference to the names `float` or `complex`.

## Re-derivation

### Finite displacement

Lean `sampleDisc` is the supremum of \(|\mathrm{frequency}- (c-a)|\) over \(0\le a<c\le 1\), with `frequency` counting `Finset.range N` hits of the half-open interval \([a,c)\) and dividing by \(N\). `arc_le` bounds every circular arc, wrapping or not, and `interval_eq_arc_excess` realises every centered interval excess as a positive arc excess. For \(N>0\) an arc and its complementary half-open arc have opposite signed excesses, so

\[
 G_N=1-D_N=\inf_I\bigl(|I|+(N-k_I)/N\bigr).
\]

Empty and full arcs contribute 0. An optimizing half-open arc need not be attained; the supremum still equals this infimum.

For \(1\le h<N\) and circle distance \(d_{j,h}\), both endpoints in an arc of length \(\ell\) lift into one real interval of length \(\ell\), including a wrap through 0, so \(d_{j,h}\le\ell\). Otherwise \(d_{j,h}\le 1/2\). With \(e_i=1\) off the arc,

\[
 \sum_{j=0}^{N-h-1}d_{j,h}
 \le (N-h)\ell+\tfrac12\sum_{j=0}^{N-h-1}(e_j+e_{j+h}).
\]

The index windows \([0,N-h)\) and \([h,N)\) inject into \([0,N)\) for every \(h\), including \(h=N-1\) and \(2h>N\). Each outside-count is at most \(N-k_I\), and the factor \(1/2\) absorbs a double count. Hence the sum is at most \((N-h)\ell+N-k_I\). Dividing by \(N\) leaves a slack of \(h\ell/N\) and no additive endpoint term. A boundary point excluded by the half-open convention only increases the right-hand side. Therefore \(A_{N,h}\le G_N\).

The coefficient 1 is sharp. For base 3 and \(y=1/4\), the orbit alternates between \(1/4\) and \(3/4\). At odd \(N=2s+1\), an independent arc computation gives \(A=G=s/N\) (checked at \(N=3,5,7\)). At even \(N\), \(A/G=1-1/N\) (checked through \(N=96\)). The same ratio holds for \(y=8/255\) in base 16 at even \(N=2,4,6\), with gap \(8/17\). At \(N=2\), points at distance \(d\le 1/2\) have \(G_2=d\) and \(A_{2,1}=d/2\). Replacing the denominator \(N\) by \(N-h\) fails at \(N=3\): the alternating sum of distances is 1, division by \(N-h=2\) produces \(1/2\), and \(G_3=1/3\).

Constant samples give \(A=G=0\). Wraparound pairs \((1/10,9/10)\) give \(A=1/10\le G=1/5\). Degenerate samples, \(h=N-1\), and every word of length 2 through 4 on grids of size \(1,2,3,4,5,6\) (and length 2 on size 8) satisfy \(A_{N,h}\le G_N\). On those grids the note's sorted-distribution gap equals this arc supremum.

`discDist_natMul_le` with second argument 0 is the kernel inequality \(G_N(cx)\le c\,G_N(x)\) for each cutoff and each natural number \(c\), with no requirement that \(c\) be independent of \(N\). Combined with \(A\le G\),

\[
 A_{N,h}(cx)\ge\delta \Longrightarrow D_N(x;b)\le 1-\delta/c
\]

holds at that same \(N\) when \(h\) and \(c\) both depend on \(N\). The menus \(\{1,9\}\) and \(\{1,4,7\}\) lose at most the factors 9 and 7. A fixed pair \((\delta,c)\) on an infinite set of cutoffs bounds \(D^-\); the same pair on every large cutoff bounds \(D^+\). See N5 for the growing-multiplier clause.

The separated-set bound \(G_N\ge\min(p,q,s)\) is the same arc estimate: an arc shorter than \(s\) misses one of the two sets, and a longer arc pays length at least \(s\). It is sharp for two atoms. A window of \(w\) starts contributes at most \(w/(2N)\) to \(A\), and at most \(2w\) lag pairs meet that window.

The converse is the integral of the survival function. An open ball of radius \(r<G_N/2\) sits in a half-open arc of length \(2r\), so its mass is at most \(2r+D_N\). The mass at distance at least \(r\) is at least \(G_N-2r\). Integrating and using that \(P(d>r)\) and \(P(d\ge r)\) differ on a finite set gives mean distance at least \(G_N^2/4\) from each sample point. The ordered-pair mean is \(2\sum_h A_{N,h}/N\), and dividing by \(N-1\) lags produces

\[
 \frac{N}{8(N-1)}G_N^2\le \max_{1\le h<N}A_{N,h}\le G_N.
\]

For \(y=1/11\), the order of 16 modulo 11 is 5, so the lag-five displacement is identically 0 while the hexadecimal orbit is nonconstant.

### True heads and the \(1/(40N)\) error

The decomposition

\[
 a_i=\frac{6}{v(v+3)}+\frac{4}{v(v+4)}+\frac{5}{v(v+5)},\qquad v=8i+1,
\]

matches \(a_i\) for every \(0\le i<80\), and \(a_i\) times the odd denominator \((8i+1)(2i+1)(8i+5)(4i+3)\) equals \(120i^2+151i+47\). Each reciprocal product \(1/(v(v+k))\) is at most \(1/v^2\), and its derivative has magnitude at most \(2/v^3\). The mean-value bound on a step of \(8h\) is \(0<a_i-a_{i+h}<240h/v^3\). The largest ratio \(v^3(a_i-a_{i+h})/h\) seen for \(i<30\) and \(h\in\{1,2,5,11,40\}\) is about \(222.6<240\).

The tail \(T_n-T_{n+h}\) is therefore strictly less than both \(1/(8n+9)^2\) and \(16h/(8n+9)^3\). The alternating difference \(L\pi-\Delta J\) is a positive-first alternating series of strictly decreasing magnitudes, so it lies strictly between 0 and \((e_{2n+1}-e_{2n+2h+1})/4\). Both enclosures refer to the same unwrapped multiple \((16^h-1)16^n\pi\).

Distance to the nearest integer is 1-Lipschitz, and the head error is strictly less than \(1/(8n+9)^2\), independently of \(h\). The comparison

\[
 \frac{1}{(8n+9)^2}<\frac{1}{(8n+5)(8n+13)}=\frac18\Bigl(\frac{1}{8n+5}-\frac{1}{8n+13}\Bigr)
\]

telescopes to \(1/40\). The partial sum through \(n<5000\) lies strictly under the partial telescoping sum, which lies strictly under \(1/40\). Every nonempty partial sum is therefore strictly under \(1/40\), and

\[
 \bigl|R_{N,h}-A_{N,h}(\pi)\bigr|<\frac{1}{40N}\qquad(1\le h<N).
\]

The error does not grow with \(h\). Hence \(D_N(\pi;16)\le 1-R_{N,h}+1/(40N)\).

### Label zero, cofactors, and fresh primes

For \(t=j/(Kq)\),

\[
 K^2 q\bigl((x+t)^2-x^2\bigr)=2jKx+j^2/q=2jK(x+t)-j^2/q.
\]

Both sides vanish at \(j=0\) for every \(x\). Exact linear combinations of true-label rows remain zero. Checked for several rational \(x\), several \(K\), and \(q\in\{1,11,23\}\), including \(j=0\).

The displacement coset of a label modulo \(q\) has \(d=q/\gcd(q,16^h-1)\) points. The greatest lower bound valid for every label is \(\|dv\|/d\le 1/(2d)\). Complete removal of the label is exactly the case \(d=1\), that is \(q\mid 16^h-1\). The order of 16 modulo 11 is 5, and modulo 23 is 11. Both exponents are prime and \(16\not\equiv 1\), so these are the least such lags. In particular \(16^5\equiv 1\pmod{11}\) and \(16^{11}\equiv 1\pmod{23}\), while \(16^5\equiv 6\pmod{23}\).

For a prime \(p=8i+1\), the numerator \(120i^2+151i+47\equiv 1920\pmod p\). Since \(1920=2^7\cdot 3\cdot 5\) and \(p\ge 17\), the factor \(p\) survives in the reduced denominator, and it does not divide \(E_{i-1}\). Under \(8(n+h)+6<2p\) no other denominator in either head is divisible by \(p\). The native residue is \(4(16^h-1)16^{n-i}\) and the alternating residue is \(2(16^h-1)16^{n-i}\), after multiplication by \(p\). The sign on the alternating term \(e_{2i}\) is positive. The verifier accepts all 11,397 admissible triples with \(n<96\).

A projected square residue \(w\) at a large integer \(M\) forces a separation of at most \(w/(2M)\). That limitation is correctly stated.

### Sparse counterexample and the finite bound

For \(x=r+\sum_{k\ge k_0}16^{-2^k}\) with \(r\) a terminating hexadecimal and \(x<4\), the binary popcount is subadditive under addition, truncation only drops bits, and the square tail contributes less than \(8/15<1\), so a final carry raises the popcount by at most 1. The linear and square prefixes have \(O_r(\log t)\) and \(O_r(\log^2 t)\) ones. Both one-frequencies tend to 0, and intermediate binary cutoffs differ from hexadecimal cutoffs by at most three bits. The phases concentrate in \([0,\varepsilon)\), so \(D_N(x;16)\to 1\). The same concentration holds for each fixed positive integer multiple, because \(\{cu\}\le c\{u\}\).

The irrationality bound uses the least spike denominator \(Q=16^{2^k}>4d\). For every large \(d\) the preceding denominator is \(\sqrt Q\le 4d\). The truncation numerator is odd once the last spike lies beyond \(r\), so the reduced denominator is \(Q\) itself. No fraction of denominator \(d<Q\) equals that truncation. The omitted tail is strictly less than \(2/Q^2\), and \(Q>4d\) gives

\[
 |x-a/d|>\frac{1}{32d^3}.
\]

Thus \(\mu(x)\le 3\). Logarithmically many separated rows, a finite irrationality measure, and zero one-frequency of \(x\) and of \(x^2\) are compatible with \(D_N\to 1\). The construction sits in every strict finite list of linear and square enclosures around \(\pi\). The odd-denominator correction \(V_n\) preserves fresh-prime residues and does not restore a macroscopic location. This is a limitation on those data, not a statement that \(\pi\) itself has measure 3 or discrepancy 1.

At \(N=96\) the replay counts 68, 60, and 58 true separations at threshold \(1/8\) for lags 1, 5, and 11, with denominator 96. Then

\[
 A_{96,1}(\pi)\ge\frac{68}{8\cdot 96}=\frac{17}{192},
 \qquad
 D_{96}(\pi;16)\le\frac{175}{192}.
\]

The lags 5 and 11 give the weaker numerators 177 and 179 over 192. The bound uses the true orbit, so the \(1/(40N)\) head error is not needed. It is a statement at one cutoff.

## Evidence labels

| Claim | Label in the note | Audit |
| --- | --- | --- |
| Lag inequality \(A_{N,h}\le 1-D_N\), converse, cofactor coset, label-zero identity, sparse countermodel | Paper proof | Correct. The new inequality is not claimed to be kernel-verified. |
| Multiplier transfer \(G_N(cx)\le c\,G_N(x)\) | Lean-supported paper proof | Correct. `discDist_natMul_le` is the kernel step; \(A\le G\) is the paper step. |
| BBP and Euler–Adamchik–Wagon tails | Paper proof, External input | Correct. The series attribution matches Bailey (1)–(2) and the Adamchik–Wagon name. |
| Logarithmic designated-row bound | Paper proof using External input | Correct, once \(\eta=711/100\) is tied to \(\mu(\pi)\le 7.103205334137\ldots\) (N4). |
| Section 3 equivalences | Conditional | Change to Paper proof (M1). |
| Positive head density, fixed asymptotic margin, a prescribed recurrent digit, escape from all six two-letter alphabets | Open | Correct. |
| Verifier counts and \(D_{96}(\pi;16)\le 175/192\) | Finite certificate | Correct, and not an asymptotic bound. Restate the fraction in §6 (N3). |
| Zeilberger–Zudilin | External input | Correct source; display the numerical comparison (N4). |

No benchmark status is changed. Finite prefix counts stay finite measurements. The note already says that cross-model review is not independent human peer review.

## Replay receipt

Independent of the author's run, on this host:

- Host: Windows AMD64, CPython 3.13.13. Working tree HEAD `9407400e45ae9e3b33778b608d69cd4a0f5775ef`.
- Script SHA-256, before the runs: `2269b5e381d8e1c24b690594f12e26fd5bef042f3ff1a51ffe2254ce0cda6771` (matches the note).
- `python -I -B scripts/phase55_w1_pi_astra.py`: exit 0.
- `python -I -B -O scripts/phase55_w1_pi_astra.py`: exit 0.
- Raw stdout of both processes: 460 bytes, ASCII, 0 CR bytes, 9 LF bytes, byte-identical. SHA-256 `cba60b97458b0fe8695b1e78d57b68ab63297bea1cad030effe28be339fc4147` (matches the note).
- Stderr of both processes: 0 bytes. SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (matches the note).
- Printed certificate: geometry \(5456\) words, \(25488\) lags, \(205\) multisets; \(27360\) scaled prefixes; \(4560\) signed rows; \(11397\) fresh-prime triples; \(N=96\) counts \(68,60,58\) and coarse counts \(67,60,58\); \(30996\) origin checks and \(640\) square branches; \(210\) anchored tubes; \(1024\) prefix bounds; \(18\) spike lags; \(32705\) denominators; final line `PASS`.
- Independent AST walk of the same source: 0 `ast.Div`, 0 `ast.Assert`, 0 float or complex constants, 0 negative powers, 0 uses of the names `float` and `complex`.
- Separate exact checker, kept outside the repository: the quadratic numerator, the \(240h/v^3\) bound, the \(1/40\) telescoping sum, both cofactor orders, the label-zero identity, the continuous arc gap against the script's distribution formula, the base-3 and base-16 sharpness ratios, wraparound and degenerate samples, and the multiplier inequality \(G(cx)\le c\,G(x)\) on sample orbits. No failure.

The Hail run recorded in the note was not repeated here. The Windows bytes match the digest the note attributes to both hosts.

No commits, pushes, registry edits, or edits to the audited note or script were made. The only repository file written is this review.
