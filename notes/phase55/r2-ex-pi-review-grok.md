# R2-Ex-Pi review of W2-Ex-Pi (squared-log gap for π) — Grok

**Reviewer:** R2-Ex-Pi-Grok (xAI Grok 4.7), cross-provider adversarial review of the OpenAI Astra exchange.
**Audited:** [w2-ex-pi-bbp-exchange-astra.md](w2-ex-pi-bbp-exchange-astra.md) and [scripts/phase55_w2_ex_pi_astra.py](../../scripts/phase55_w2_ex_pi_astra.py).
**Branch:** `research/phase-55-classical-recurrence-and-discrepancy` at `9407400e45ae9e3b33778b608d69cd4a0f5775ef`. The two audited files are untracked. That commit is the base receipt named in the note.
**Provenance disclaimer:** This is a cross-provider AI review. It is not independent human peer review, and it does not change any evidence label or benchmark status.

## Verdict

**Accept.**

I re-derived the squared-logarithmic gap from the waiting-time estimate, the arc exclusion, and the packing of disjoint blocks. The leading coefficient in (1) is exactly \(1/(\log b\,\log\mu(x))\). The factor \(1/2\) is the sharp constant in a separate case of order \(1\), and it does not enter the liminf. The explicit series of exponent \(3\) attains that coefficient, and the base in the logarithm is \(16\). The \(N=96\) companion bound and the strict discrepancy enclosure match an independent replay. No Critical, Major, or Minor defect.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nits

**N1.** In `models_and_geometry`, the comment says the rational-orbit arc has length \(1/(2m)\), and the test `2*d > b^{h+\mathrm{back}}` is the threshold for that shorter arc. The membership predicate is `(v-start) % m < 1`, which is length \(1/m\). Both lengths contain at most one grid point. I split the executed counter: \(75\) exclusions on the rational orbits and \(3{,}141\) on the period-\(37\) arcs, summing to the stated \(3{,}216\). Every one of those instances satisfied the check that the script ran. This factor \(2\) is local to that finite test. It is not a coefficient in (1).

## Re-derivation of (1)

### The gap

For \(N>0\), the extreme interval discrepancy and its complement satisfy

\[
 G_N(x;b)=1-D_N(x;b)=\inf_I\bigl(|I|+M(I)/N\bigr),
\]

where \(I\) runs over half-open circular arcs and \(M(I)\) is the number of the \(N\) samples lying outside \(I\). An arc and its complementary half-open arc have opposite signed excesses, so the absolute discrepancy is the positive excess. Empty and full arcs contribute \(0\). The same identity is the one checked for the linear empirical distribution function on a fixed grid: every cyclic block score equals \(\mathrm{grid}+\max\mathrm{dev}-\min\mathrm{dev}\). Rotation removes the distinction between a wrapping arc and an ordinary interval.

### Waiting time

Fix a lag \(h\ge 1\), write \(a=b^h-1\), \(z=ax\), and \(s=1/(b+1)\). Call \(n\) a hit when \(d_n=\|b^nz\|\ge s\). For each fixed \(\eta>\mu(x)\) there is \(c>0\) such that \(|z-v/d|\ge c\,d^{-\eta}\) for every pair of integers \(v,d\) with \(d\ge 1\). Dividing an approximation to \(x\) by the fixed integer \(a\) multiplies the constant by \(|a|^{1-\eta}\). Finitely many small denominators are absorbed into \(c\) because \(z\) is irrational.

On a run of nonhits the nearest integers obey \(m_{j+1}=bm_j\). The difference \(bm_j-m_{j+1}\) is an integer of absolute value strictly less than \((b+1)s=1\), so it vanishes. The strict inequality is necessary: a tie at distance \(s\) is a hit, and a non-strict threshold would allow the integer to be \(\pm 1\). A nonhit run from \(p\) through \(q\) therefore yields

\[
 c\,b^{-\eta p}\le\bigl|z-m_p/b^p\bigr|<s\,b^{-q}.
\]

The first hit \(t(p)\ge p\) exists, and \(t(p)\le\eta p+C\) with \(C\) independent of \(p\) and \(N\). This includes the case \(t(p)=p\).

### One anchor excludes a whole block

If \(u_m\) and \(u_{m+h}\) both lie in an arc of length \(\ell\), then \(\|au_m\|\le\ell\). For an arbitrary sample in the same arc the circle triangle inequality gives

\[
 \|au_j\|\le(a+1)\ell=b^h\ell.
\]

The constant \(b^h\) shifts the block length by \(O_h(1)\) only. The multiplication rule \(d_n\le b^k d_{n-k}\) rearranges to \(d_{n-k}\ge b^{-k}d_n\). A hit \(n\) therefore pushes all \(K\) indices \(n-K+1,\ldots,n\) outside \(I\) as soon as \(n\ge K-1\) and \(s\,b^{-(K-1)}>b^h\ell\). Every one of those lower bounds is at most \(s\le 1/2\), so none of them asks a toroidal distance to exceed \(1/2\).

### Where the factor \(1/2\) sits, and where it does not

If \(I\) contains no lag-\(h\) pair, each of the \(N-h\) pairs meets an outside sample, and each sample index is the left end of at most one pair and the right end of at most one pair. Hence \(2M(I)\ge N-h\), that is

\[
 M(I)\ge(N-h)/2.
\]

The constant \(1/2\) is sharp. For \(b\) arbitrary, \(h=1\), and \(N=5\), the outside set \(\{1,3\}\) meets all four consecutive pairs and has size \((N-h)/2\). This case produces \(G_N\ge(N-h)/(2N)\), which tends to \(1/2\). After multiplication by \(N/(\log N)^2\) it tends to infinity. It does not contribute to the liminf in (1).

The binding case is an arc of length at most \(L_N=(\log N)^3/N\) that does contain a lag-\(h\) pair. Set

\[
 K=\bigl\lfloor\log_b\bigl(s/(b^h L_N)\bigr)\bigr\rfloor.
\]

Then \(b^K\le s/(b^h L_N)\), so \(s\,b^{-(K-1)}\ge b\cdot b^h L_N>b^h L_N\). The exclusion is strict for every \(\ell\le L_N\), including equality in the floor. For large \(N\),

\[
 K=\frac{\log N}{\log b}-3\frac{\log\log N}{\log b}+O_h(1),
\]

and therefore \(K/\log N\to 1/\log b\). The base is the radix of the orbit. For hexadecimal shifts that radix is \(16\), so the logarithm in the denominator of (1) is \(\log 16\). A logarithm in base \(4\) would describe a different map.

### Disjoint blocks add with coefficient \(1\)

Define \(t_1=t(K)\) and \(t_{i+1}=t(t_i+K)\), continuing past \(N\). The recurrence \(t(p)\le\eta p+C\) gives

\[
 t_{j+1}\le\eta t_j+(\eta K+C).
\]

With \(B=\eta K+C\) and \(t_1\le B\),

\[
 t_j\le B\frac{\eta^j}{\eta-1}.
\]

For \(K\ge 1\) and \(\eta>1\) this is at most \(C_1 K\eta^j\) with \(C_1=(\eta+C)/(\eta-1)\) independent of \(N\) and \(K\). There is no extra factor \(1/2\) in the closed form. The hits with \(t_i<N-h\) therefore number at least

\[
 \frac{\log((N-h)/(C_1 K))}{\log\eta}-O(1).
\]

The excluded block for \(t_i\) is the index interval \([t_i-K+1,t_i]\). The next hit is at least \(t_i+K\), so the next block starts at index \(t_i+1\) or later. The blocks are disjoint and lie inside \(\{0,\ldots,N-1\}\). Each contributes \(K\) distinct outside samples. In the anchored case

\[
 M(I)\ge K\Bigl(\frac{\log((N-h)/(C_1 K))}{\log\eta}-O(1)\Bigr).
\]

The product of the two logarithms is

\[
 \frac{K}{N}\cdot\frac{\log((N-h)/(C_1 K))}{\log\eta}
 =\frac{(\log N)^2}{N\log b\,\log\eta}\,(1+o(1)).
\]

Arcs longer than \(L_N\) contribute at least \((\log N)^3/N\) through their length alone. Together with the no-anchor bound of order \(1\), they are of strictly larger order than \((\log N)^2/N\). The liminf is therefore carried entirely by the disjoint-block sum:

\[
 \liminf_{N\to\infty}\frac{N G_N(x;b)}{(\log N)^2}\ge\frac{1}{\log b\,\log\eta}.
\]

The constants \(C\) and \(C_1\) may depend on \(\eta\). Sending \(N\to\infty\) first, at that fixed \(\eta\), and only then sending \(\eta\downarrow\mu(x)\), yields (1).

### The exponent-\(3\) series attains the constant

Let \(x=r+\sum_{k\ge k_0}b^{-3^k}\) with \(r\) a terminating base-\(b\) rational. Truncation at \(Q=b^{3^k}\) leaves a tail strictly between \(Q^{-3}\) and \(2Q^{-3}\). For large \(k\) the numerator of the truncation is \(1\bmod b\), hence coprime to the denominator \(Q\), and \(\mu(x)\ge 3\).

For the matching upper bound on the measure, take the first spike denominator \(Q\ge(4d)^{1/2}\). The preceding spike cubes to \(Q\), so \(Q<(4d)^{3/2}\). If the truncation equals \(v/d\), the reduced denominator forces \(d\ge Q\) and the tail is greater than \(d^{-3}\). Otherwise the two rationals differ by at least \(1/(dQ)\), and \(Q^2\ge 4d\) gives

\[
 \frac1{dQ}-\frac2{Q^3}\ge\frac1{2dQ}\gg d^{-5/2}.
\]

Thus \(\mu(x)=3\).

For the discrepancy upper bound, take \(t=\lceil\log_b N\rceil\) and the arc \([0,2b^{-t})\) at zero. After finitely many shifts have cleared \(r\), every sample whose next spike is at least \(t\) places ahead has fractional part at most \(b^{-t}/(b-1)\) and lies in the arc. The length term satisfies \(N\cdot 2b^{-t}\le 2\). Each spike removes at most \(t\) samples, and the spikes up to \(N+t\) number at most \(\log(N+t)/\log 3+O(1)\). Large spikes are separated by \(2\cdot 3^k\), which is larger than \(t\), so overlap among early spikes contributes only \(O(\log N\,\log\log N)=o((\log N)^2)\). Therefore

\[
 \limsup_{N\to\infty}\frac{N G_N(x;b)}{(\log N)^2}\le\frac{1}{\log b\,\log 3}.
\]

The matching liminf is (1) at \(\mu(x)=3\). The limit exists and equals \(1/(\log b\,\log 3)\). Replacing the exponents \(3^k\) by \(2^k\) and importing the Wave I bound \(\mu\le 3\) gives the same order without the same sharp constant, which is the \(\Theta((\log N)^2/N)\) statement for that sparse model.

### Specialization to π

Zeilberger–Zudilin, arXiv:1912.06345v2, is used only as the external bound \(\mu(\pi)\le 7.103205334137\ldots<711/100\). Logarithms are increasing, so

\[
 \frac{1}{\log 16\,\log\mu(\pi)}\ge\frac{1}{\log 16\,\log(711/100)}.
\]

The displayed inequality for \(\pi\) is the weaker rational form. Either fixed lag gives it; the cofactor-cancelling lags \(h=5\) and \(h=11\) are two instances, not a restriction of the argument. Salikhov's larger exponent does not justify the rational \(711/100\). The resulting lower bound still tends to zero after division by \(N\), so it does not produce a fixed positive margin.

### Companions, cofactors, and poles

For \(r=1/9\), the translation \(\tau=16^n(16^h-1)/9\bmod 1\) depends on \(h\bmod 3\) and not on \(n\): it is \(0\), \(2/3\), or \(1/3\) according as \(h\equiv 0,1,2\pmod 3\). Both \(5\) and \(11\) are \(2\bmod 3\), so \(\tau=1/3\). I checked the three residue classes directly from \(16\equiv 7\pmod 9\). Since \(9\tau\in\mathbb{Z}\), the two lifts of an unsigned companion observation \(e=\|z+\tau\|\) satisfy \(\|9z\|=\|9e\|\). The reverse triangle inequality gives

\[
 \min_\pm\|-\tau\pm e\|=|e-\|\tau\||,
\]

and \(\|9e\|\le 9|e-\|\tau\||\) holds for every \(e\in[0,1/2]\) because \(\|9e\|=\|9(e-\|\tau\|)\|\). Row by row, the additive return dominates the scaled \(9\pi\) return. The identity was also checked by the verifier on every \(k/m\) with \(m\le 24\) at lags \(1,3,5,11,55\).

The records of \(x\) and \(-x-2/9\) agree because both the additive coordinate and the multiple \(9x\) change sign. The constants \(0\) and \(-2/9\) have the same unsigned records, while for \(3\mid N\) their discrepancies are \(1\) and \(1/3\). Unsigned companions do not determine \(D_N\).

The orders are exact: \(16^5\equiv 1\pmod{11}\) and \(16^{11}\equiv 1\pmod{23}\). The least single lag killing both primes is \(\mathrm{lcm}(5,11)=55\). Also \(\gcd(16^5-1,16^{11}-1)=16^{\gcd(5,11)}-1=15\). On a common label modulo \(253=11\cdot 23\), the kernel has size \(\gcd(253,15)=1\), so the signed pair of slopes is injective and has \(253\) image vectors. The verifier checks the image count \(q/\gcd(q,15)\) at all six listed moduli.

The Bellard weight sum is \(32+1+256+64+4+4+1=362\), and every denominator in the general term is at least \(4j+1\). The geometric tail \(\sum_{t\ge 0}2^{-10t}=1024/1023\) therefore produces the strict bound

\[
 b_n=\frac{362\cdot 2^{r_n}}{64\cdot 1023\cdot(4k_n+5)}
\]

used for both the absolute series and the scaled heads. The fresh-prime window \(4(n+h)+3<p\) is the note's condition \(8(n+h)+6<2p\). At lags \(5\) and \(11\) this forces \(4n+9<p\), so the Bellard weight at the earlier index vanishes, while the later index can still carry the last summand. The replay counts \(1{,}026\) eligible triples and \(10\) present Bellard poles.

The comparisons with Wave I Theorem 4 are consistent with the reviewed normalization. Counting \(2N\) base-\(4\) places gives \(\max H\ge\log(2N)/(2\log\eta)-O(1)\) on \(H=C_{(3)}+C_{(4)}\), hence coefficient \(1/(4\log\eta)\) on \(C_{(3)}\). Phase 54's coefficient on that same statistic is \(1/(8\log\eta)\). The ratio of the two coefficients is \(2\). Neither statement selects \(\pi\).

The kernel file states the translation bound and the triangle inequality used for \(G_N\). `discDist_isGreatest` gives \(|D_N(x+r)-D_N(x)|\le G_N(r)\). Applying `discDist_triangle` in both directions, with \(G_N(y)=\mathrm{discDist}(y,0)\), gives \(G_N(x)\ge|G_N(x+r)-G_N(r)|\). At \(r=1/9\) and \(3\mid N\) the three atoms are equally spaced, so \(D_N(r)=1/3\) and \(G_N(r)=2/3\). At \(r=k/15\) one has \(16^n\equiv 1\pmod{15}\), so the shift is constant on the prefix and \(D_N(x+r)=D_N(x)\).

## Finite certificate

The replay prints the same fractions as the note. Cross-multiplication gives the strict decimal window:

\[
 \frac{27879868304347}{211106232532992}\cdot 10^9-132065585\cdot 211106232532992=207731379719680>0,
\]

\[
 132065586\cdot 422212465065984-\frac{55759736608697}{422212465065984}\cdot 10^9=6746705626624>0.
\]

The two rational endpoints differ by exactly \(2^{-47}=2\cdot 2^{-48}\). Each phase lies in a half-open bin of length \(2^{-48}\), so a forward span errs by less than \(2^{-48}\). The code requires the winning block to beat the runner-up by more than \(2/2^{48}\) in excess. The true maximizing block is the printed one, of size \(74\), from shift \(47\) to shift \(32\), and

\[
 0.132065585=\frac{132065585}{10^9}<D_{96}(\pi;16)<\frac{132065586}{10^9}=0.132065586.
\]

The equality \(D_{96}=74/96-\{(16^{32}-16^{47})\pi\}\) is the value of that supremum, including the half-open endpoint convention. It is a statement at one cutoff.

The additive lag-\(5\) return is the floor \(1348\), normalized by \(96\). Thus \(A_{96,5}(\pi)\ge 1348/10000\), and \(A\le G\) gives

\[
 D_{96}(\pi;16)\le\frac{8652}{10000}=0.8652.
\]

The comparison with Wave I is the integer \(175\cdot 10000-8652\cdot 192=88816>0\), so \(8652/10000<175/192\). The native lag-\(5\) floor \(2172\) likewise gives \(D_{96}\le 7828/10000\). The head-norm maximum is uniquely at lag \(3\), and the printed lower enclosure has denominator \(96\cdot 2^{32}=412316860416\).

The cutoffs in the absolute enclosures are native index \(164\), Euler index \(2\cdot 164=328\), and Bellard index \(\lfloor 328/5\rfloor=65\). The signed-pair count is \(96\cdot 95/2=4560\). The printed hit vectors are \((60,64,65)\) of \(91\) starts at lag \(5\) and \((58,63,63)\) of \(85\) starts at lag \(11\).

## Evidence labels

| Claim | Label in the note | Audit |
| --- | --- | --- |
| Inequality (1), the exponent-\(3\) equality case, companion identity (2), cofactor arithmetic, pole calculus, positivity equivalences for \(R_N^*\) | Paper proof | Correct. The new argument is not claimed to be kernel-verified. |
| Numerical constant \(711/100\) for \(\pi\), and the BBP / Bellard series | External input, named in §1 and in the provenance paragraph | Correct. The inequality direction uses \(\mu(\pi)<711/100\). |
| \(\|D_N(x+r)-D_N(x)\|\le G_N(r)\) and the triangle bound for \(G_N\) | Kernel-verified, by citation to `DiscrepancyGeometry.lean` | Correct. `discDist_isGreatest` and `discDist_triangle` are the kernel steps. |
| \(D_{96}\) enclosure, companion floors, hit counts, pole counts, \(R_{96}^*\) | Finite certificate | Correct, and not an asymptotic bound. |
| Fixed positive margin, \(D^-(\pi;16)<1\), \(D^+(\pi;16)<1\), a third recurrent quaternary digit | Open | Correct. The squared logarithm tends to zero after division by \(N\). |

No benchmark status is changed. Finite prefix counts stay finite measurements. The note already says that cross-model review is not independent human peer review.

## Replay receipt

Independent of the author's run, on this host:

- Host: Windows AMD64, CPython 3.13.13. Working tree HEAD `9407400e45ae9e3b33778b608d69cd4a0f5775ef`.
- Script SHA-256, \(13{,}533\) bytes: `4172a8c9d44dabfca2c7e7ef9bbd32fcab56e61275c5caf9538b70ae7aacbd59` (matches the note).
- `python -I -B scripts/phase55_w2_ex_pi_astra.py`: exit \(0\).
- `python -I -B -O scripts/phase55_w2_ex_pi_astra.py`: exit \(0\).
- Raw stdout of both processes: \(546\) bytes, ASCII, \(0\) CR bytes, \(8\) LF bytes, byte-identical. SHA-256 `4f0922fc77b63a6b06387358fe8b0b5cbe4afa25e6fa11272ceb5b0e798ab94a` (matches the note).
- Stderr of both processes: \(0\) bytes. SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (matches the note).
- Printed certificate: \(96\) bins on the grid \(2^{48}\); \(4{,}560\) signed pairs; \(169\) reduced heads; \(1{,}026\) fresh-pole triples of which \(10\) have a present Bellard pole; \(R\) maximized uniquely at lag \(3\); lag-\(5\) hits \((60,64,65)\) and additive return \(1348\); lag-\(11\) hits \((58,63,63)\) and additive return \(1117\); discrepancy block \(74\) from shift \(47\) to shift \(32\); \(3{,}216\) predecessor exclusions.
- Independent AST walk of the same source: \(0\) `ast.Div`, \(0\) `ast.Assert`, \(0\) `ast.Pow`, \(0\) float or complex constants, and \(0\) uses of the names `float` and `complex`. The source audit also rejects every power operator, which is stronger than a ban on negative powers only. The two modes agree because the source contains no `assert` for `-O` to remove.

The Hail run recorded in the note was not repeated here. The Windows bytes match the digest the note attributes to both hosts.

No commits, pushes, registry edits, or edits to the audited note or script were made. The only repository file written is this review.
