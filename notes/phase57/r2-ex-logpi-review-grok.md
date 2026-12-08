# R2-Ex-LogPi-Grok · Review of the same-row logarithm and π exchange

**Reviewer:** R2-Ex-LogPi-Grok (Grok 4.7), cross-provider audit of W2-Ex-LogPi (Astra xhigh).
**Targets:** [w2-ex-log-pi-astra.md](w2-ex-log-pi-astra.md), [phase57_w2_ex_log_pi_astra.py](../../scripts/phase57_w2_ex_log_pi_astra.py).
**Scope:** The adaptive coprime-head rejection, the fixed atanh series with at most \(\sqrt i\) surviving classes, the single-term unwrapped floor seeded by \(T/2\), the BBP band \(3n<p\le 4n\), and the overlapping-lag condition \(p\nmid(16^h-1)\). This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, Minor, or Nit finding. Every nonzero class on a C2 grid is rejected by one coprime head at the entry row. One fixed lacunary atanh series keeps at most \(\sqrt i\) classes on each selected row, and a late avoiding arc contains at most one of them. On a C1 single-term row the dyadic half \(T/2\) recovers the full unwrapped numerator, with the signed error in \((-1/8,\ 1/(4(i+\ell+3)))\). Every prime \(3n<p\le 4n\) meets exactly one reduced BBP coefficient. In the overlapping band that prime stays in the lag denominator exactly when \(p\nmid(16^h-1)\). `OB-07`, `OB-12`, \(D^-(\ln 2;4)<1\) and \(D^-(\pi;16)<1\) stay Open.

## Coprime head and the square-root bound

**Theorem 2.** Let \(A_*\) be the factor of \(E_r\) coprime to \(210\), and let \(P\) be divisible by the radical of \(A_*\). For \(u=2^{t+3}P\) and \(a=u/(3u+1)\), each odd denominator \(d=2k+1\) satisfies \((d-1)v_p(u)\ge v_p(d)\) at every \(p\mid u\), while \(3u+1\) is a \(p\)-unit. Every retained term is \(p\)-integral, so the denominator \(D\) of \(F_{\log}(P,t)\) is coprime to \(A_*\). Thus \(\mathcal G_{A_*}\cap\mathcal G_D=\mathcal G_1\). An exact signed match at entry forces the old shift into that intersection, so only the zero class survives. Since \(A_*\) is odd, multiplication by \(4^s\) is bijective on \(\mathcal G_{A_*}\), and the same class is the only survivor on every later row of the packet. The same mask argument applies to the atanh-only grid and to the BA-260 grid.

**Fixed series, (4).** The partial sums \(f_j=F_{\log}(P_j,t_j)\) increase to \(\ln 2\), and the first differences have denominator lcm \(\Lambda_k=\operatorname{lcm}(\operatorname{den}f_1,\ldots,\operatorname{den}f_k)\). Sums and differences recover one another, so passing to first differences does not drop or add primes. The recurrence takes \(q_j>3\Lambda_{j-1}\) and \(q_j>\Lambda_{j-1}^2\). For \(q_j=3^a\) this gives
\[
\Lambda_{j-1}\le 3^{a-1}-1\le\bigl\lceil(q_j+1)/3\bigr\rceil
\]
and \(\Lambda_{j-1}\le\sqrt{q_j+1}\). Every positive integer \(N\le r\) divides \(\operatorname{lcm}(1,\ldots,r)\), because each exact prime power \(p^e\parallel N\) satisfies \(p^e\le N\le r\). Earlier denominators are coprime to \(210\): the head is integral at \(2,3,5,7\). Therefore \(\Lambda_{j-1}\) divides \(A_*=E_r^{>7}\). Every later head is integral at the primes dividing \(A_*\), since those primes divide \(u\). Binary scaling preserves the odd part. Hence
\[
\gcd(A_*,\Lambda_k)=\Lambda_{j-1}\le\sqrt{q_j+1}\le\sqrt i
\]
on every binary row \(i\) of the packet, which starts at \(i=q_j+1\). Also \(0<f_j<\ln 2<1\), so \(\operatorname{den}f_j>1\), and that denominator is coprime to \(\Lambda_{j-1}\). The value in (4) is \(1\) at the first stage and strictly larger afterwards.

The avoiding arc has length \(2a=1/(10q\,4^W)\) with \(W=\lfloor c i_0/2\rfloor\) and \(0<c<1/3\). Its survivors are spaced \(1/\Lambda_{j-1}\) apart. For large \(j\), \(2a<1/\Lambda_{j-1}\), so the arc contains one survivor exactly when \(\|\Lambda_{j-1}u_0\|<\Lambda_{j-1}a\), and otherwise none. A reduced class of order \(d\) lies on this survivor grid exactly when \(d\mid\Lambda_{j-1}\).

The comparison \(A_*\ge 2^r/((r+1)r^4)\) is the elementary engine of the exponential count. The \(\{2,3,5,7\}\)-part of \(E_r\) is at most \(r^4\), and \(\operatorname{lcm}(1,\ldots,r)\ge 2^{r-1}\), so
\[
A_*\ge 2^{r-1}/r^4\ge 2^r/((r+1)r^4)
\]
for every \(r\ge 1\). Direct computation of the ratio through \(r=1200\) has minimum \(1\), attained at \(r=1\). With \(r=\lceil i_0/3\rceil\) and \(c<1/3\), the arc length times \(A_*\) grows like \(2^{(1/3-c)q}\) up to a polynomial factor. An open arc of length \(2a\) on a grid of order \(A_*\) contains at least \(\lceil 2a A_*\rceil-1\) points, and the exact test passes at most the zero class.

Equation (5) is the same propagation with a closed tolerance \(0\le\epsilon<1/(b+1)\). The centered errors then satisfy \(e_{s+1}=b e_s\), because a nonzero integer carry would have absolute value at least \(1\) while \(|b e_s-e_{s+1}|<(b+1)\epsilon<1\). The window test is therefore equivalent to \(|e_0|\le\epsilon b^{-W}\). For fixed old class the minimum is \(\|Dz/A\|/D\). The residues of \((D/g)z\) modulo \(A/g\) occur \(g\) times, and an open count of both endpoints produces (5), including the cases where \(A/g\) is even or \(1\). At \(\epsilon=0\) the count is exactly \(g\).

## The half-integer seed

On a row \(i\equiv 2\pmod 4\), \(v_2(i)=1\) and \(T=2^{\lfloor\log_2 i\rfloor}\). The terminal summand contributes \(E_i/i\equiv T/2\pmod T\), since every odd unit times \(T/2\) is \(T/2\) modulo \(T\). If it is the only active summand, \(A=TK+T/2\) and \(MY_i=K+1/2\).

Let \(X\) be the parenthetical expression in (1), \(\varepsilon=\ln 2-F_{\log}(M,t)\), and let \(\rho\) be the Taylor tail after \(\ell+2\) terms. Then \(MX=MY_i+M\rho-M2^i\varepsilon\). The tail satisfies \(0<\rho<2^{-\ell-2}/(i+\ell+3)\). The parameters \(m=2\lceil(t+4)/4\rceil\) and \(u\ge 2^{t+3}\) give \(\varepsilon<4\cdot 2^{-2m}+2/u\le 2^{-t}/2\), so
\[
0<M2^i\varepsilon<M2^{-\ell-3}\le 1/8.
\]
The signed error therefore lies in \((-1/8,\ 1/(4(i+\ell+3)))\). Adding this error to the half-integer \(K+1/2\) lands in \((K+3/8,\ K+1/2+1/(4(i+\ell+3)))\), inside \((K,K+1)\). The floor is \(K\), and (1) never reads \(v\) or the full numerator \(A\).

Division of \(A=TK+T/2\) by \(M\) gives both expressions for \(j\) in (2). They agree because \(M^{-1}\) is odd, so
\[
M^{-1}(T/2-v)\equiv T/2-vM^{-1}\pmod T.
\]
The fractional part is \((J+1/2)/M\). Replacing \(T/2\) by a general dyadic seed \(w\) and \(1/2\) by \(\theta=w/T\) keeps the same open interval of length \(1/2\) around the integer \(K\), which is the all-start lift. The hit inequality (3) is the statement that \(\lfloor 4((J+1/2)/M+\tau_i)\rfloor\equiv b_n\pmod 4\), including a carry across \(1\). The conditional discrepancy bound uses the Phase 55 fourth-label constant: a packet has exactly \(q\) starts, the prefix through its right edge has upper density at least \(2\gamma/3\), and \(3/16\cdot 2\gamma/3=\gamma/8\).

## One BBP coefficient in \((3n,4n]\)

The four-term coefficient and the reduced form (6) are identical. Clearing the odd denominator \((8k+1)(2k+1)(8k+5)(4k+3)\) produces the numerator polynomial \(2(120k^2+151k+47)\). Both roots of \(120k^2+151k+47\) are negative, so \(c_k>0\). For \(k\ge 1\) the numerator is at most \(318k^2\) and the denominator is greater than \(512k^4\), hence \(0<c_k<1/k^2\) and \(0<\tau_n<1/(15(n+1)^2)\).

For \(n\ge 6\) and a prime \(p\) with \(3n<p\le 4n\), the index and weight in (7) are the only slot, including when \(p\equiv 3\pmod 4\).

The odd linear factors through \(k\le n\) are at most \(8n+5\). Every such prime satisfies \(p\ge 3n+1\), so \(3p\ge 9n+3>8n+5\). The only odd multiple of \(p\) that can appear is \(p\) itself, and \(p^2>8n+5\). Also \(2k+1\le 2n+1<p\), so \(p\) does not divide \(8k+4=4(2k+1)\). The three remaining progressions are disjoint on odd residues:
\[
8k+1\equiv 1,\qquad 8k+5\equiv 5,\qquad 4k+3\equiv 3\text{ or }7\pmod 8.
\]
Thus there is one index. It lies in \(0\le k\le n\): \((p-1)/8\le(4n-1)/8\) when \(p\equiv 1\pmod 8\), \((p-5)/8\le(4n-5)/8\) when \(p\equiv 5\pmod 8\), and \((p-3)/4\le(4n-3)/4=n-3/4\) when \(p\equiv 3\pmod 4\).

The even value \(2p\) does lie in \([1,8n+6]\) throughout this band, since \(2p\le 8n\). It is the denominator of the same coefficient already counted, and only in the class \(p\equiv 3\pmod 4\). There \(k=(p-3)/4\) and \(8k+6=2p\), with weight \(-1/2\). It is not a second index. The other even denominator cannot match it: \(8k+4\equiv 4\pmod 8\), while \(2p\equiv 2\) or \(6\pmod 8\). The first prime of this class with index \(n+1\) is \(p=4n+7\). The audited cutoff \(p\le 4n\) stops before that prime. The shell \(4n<p\le 4n+3\) is still unique as well, with \(k\le n\), so the closed endpoint \(4n\) sits inside the uniqueness range rather than on a double root.

At that unique index the other three odd factors are nonzero modulo \(p\), because their differences from the pole are \(3\), \(4\), or \(5\) and \(p>5\). The numerator of the polar term is \(4\), \(1\), or \(1\). Hence \(v_p(c_k)=-1\) and \(p\parallel E_n\). The same count on \(6\le n\le 2000\) covers \(238{,}376\) band primes and \(998\) primes in the shell \(4n<p\le 4n+3\), each with exactly one unreduced slot and the weight predicted by (7).

**Overlapping rows.** For \(3(n+h)<p\le 4n\) the same index is the only pole through row \(n+h\), because every odd factor up to \(8(n+h)+5\) is still \(<3p\) and the residue class fixes \(k_p\le n\). From \(\Delta H=(16^h-1)H_n+U_{n,h}\),
\[
p\,\Delta H\equiv(16^h-1)\,w_p\,16^{n-k_p}\pmod p.
\]
The weight \(w_p\in\{4,-1,-1/2\}\) and the power of \(16\) are units modulo \(p\). The prime remains in the reduced denominator exactly when \(p\nmid(16^h-1)\). Subtraction of \(LF(P,t)\) does not change those valuations, which is (9). The rational cross difference is therefore nonintegral for \(1\le h\le cn\) once \(0<c<1/(3+\log 16)\), while \(|\Delta H-LF|=O(n^{-2})\) under the stated precision.

The circle distance from \(\beta_n\) to \(\{16^n\pi\}\) is at most \(e_n=1/R_n+1/(15(n+1)^2)\). The prime-number theorem supplies \(\log R_n=n+o(n)\) for nonempty bands, so \(\sum e_n\) converges. The Phase 55 mean-displacement equivalence then passes from the true phases to the integers \(J_R\) in (8). A positive lower bound for that limsup is marked Open, and the implication from \(\rho N\) separated pairs to \(D^-(\pi;16)\le 1-\rho\eta\) is marked Conditional.

Proposition 3 has the same shape at a pure power \(r=p^{2m}\). The only factor equal to \(r\) is \(8k_0+1\), every other factor has \(p\)-valuation at most \(2m-1\), and \(r c_{k_0}\equiv 4\pmod p\). The displayed intervals are nonempty only for large enough \(m\), and one such interval already gives lower density at least \(1/(2p^2)\).

The reverse floor is the same nearest-integer argument with mask \(M\) and seed \(w=[MC]_R\). With \(L=\lceil\ell/4\rceil\) and \(0<c_k<4\), the omitted hexadecimal tail contributes less than \((4/15)16^{-L}\), and \(M\le 2^{4L}\). The approximation contributes more than \(-1/4\). The pre-rounding error lies in \((-1/4,\ 4/15)\), so the shifted value lies in \((K+1/4,\ K+23/30)\), a margin \(1/4\) above \(K\) and \(7/30\) below \(K+1\). Thus \(B_n=w+RK_M\).

Theorem 5 is Bézout on the observed slopes. The admissible old classes are \(\mathcal G_{\gcd(Q,\operatorname{lcm}(D,m))}\). For a BA-260 modulus, \(\gcd(Q,15)=1\), so one lag-one comparison leaves a single class. At \(Q=143\), \(\gcd(143,16^3-1)=\gcd(143,4095)=13\).

## Labels

Theorems 1, 2, 4 and 5, Proposition 3, the fixed-series count (4), the tolerance count (5), and the lag support (9) are paper proofs on the ranges stated above. The BBP series, Stoneham normality of the coprime parameters \(2,3\), and the prime-number theorem are external inputs, cited as such. The hit-density and lag-separation implications are conditional. The replay in §6 is a finite certificate on its stated ranges: \(i\le 728\), \(n<192\), twelve atanh stages, and the enumerated tolerance and slope samples. Those measurements do not supply an infinite hit count.

`OB-07` remains the open question of a prescribed base-\(4\) digit of \(\pi\). `OB-12` remains the open question of a prescribed base-\(4\) digit of \(\ln 2\). The note proves neither \(D^-(\ln 2;4)<1\) nor \(D^-(\pi;16)<1\). Both stay Open. Nothing in the lane promotes a finite hit count, a conditional theorem, or this review to a benchmark status.

## Replay

Independent AST walk of the source bytes: no `ast.Assert`, no `ast.Div`, no `ast.Pow`, and no float or complex constant, name, or attribute. Each of the nine negative controls in the source is rejected: `float(0)`, `complex(2)`, `a.float(1)`, `0.25`, `3j`, `a / b`, `a /= 2`, `assert False`, and `2**-1`.

Local Windows AMD64 CPython 3.13.13 ran both commands from the repository root, capturing the raw stdout and stderr bytes:

```sh
python -I -B scripts/phase57_w2_ex_log_pi_astra.py
python -I -B -O scripts/phase57_w2_ex_log_pi_astra.py
```

Both processes exited \(0\). Stderr was empty. The two stdout streams are byte-identical.

- Script, \(16{,}170\) bytes, SHA-256 `9e3e41ae1399300d26eea4e73598eed36a0536e73505ec0322d76c9072991679`.
- Stdout, \(859\) bytes, SHA-256 `a78dc241911e9f6314809555275dc9ab6a3aba87b52e4eeb535aa6da59c6843c`.
- Stderr, \(0\) bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The transcript reports \(364\) full lifts and \(87\) single-term rows through \(i=728\); packet \(B_{243}\) scores \(57/14/13\); the three translated windows are \((62,13)\), \((62,13)\) and \((31,6)\), with four-companion order \(106402857894858299856353\); the BBP prefix has \(186\) nonempty bands, \(2{,}982\) witnesses and \(178\) top-depth pairs; the overlap count is \(6{,}930\) retained poles and \(32\) cancellations; the lag-\(1,5,11\) samples are \((138,135)\), \((132,133)\) and \((128,127)\). The tolerance and slope enumerations are \(1{,}622\) and \(468\). An independent loop count gives the same \(1{,}622\) admissible tolerances, the same \(468\) slope tuples, the same \(87\) single-term rows, and the same band, witness and top-depth totals. The twelve history stages are the small atanh check; they do not instantiate the recursive packets in (4).

Cross-model review is not independent human peer review.
