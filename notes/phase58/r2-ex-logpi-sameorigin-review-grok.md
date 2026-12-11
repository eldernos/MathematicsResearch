# R2-Ex-LogPiSameOrigin-Grok · Cross-provider review of W2-Ex-LogPiSameOrigin

**Verdict: Accept.**

Reviewed [notes/phase58/w2-ex-logpi-sameorigin-astra.md](w2-ex-logpi-sameorigin-astra.md) and [scripts/phase58_w2_ex_logpi_sameorigin_astra.py](../../scripts/phase58_w2_ex_logpi_sameorigin_astra.py). No Critical, Major, Minor, or Nit finding. A one-sided enclosure of width \(16^{-N}\) leaves at most two hexadecimal words, and a carry changes each quarter-distance count by at most one, including a full-word wrap and the exact value \(-1/4\). Finite strict windows admit a sparse continuation with discrepancy tending to 1; unbounded unwrapped comparisons with a shrinking residual force the origin to be \(\pi\). At \(q=243\) one translated origin keeps all 721 overlapping prime incidences and has no separated lag on the 29 window pairs, while literal \(\ln 2\) has 9 negative and 7 positive hits there. The full-prefix bounds \(D_{128}(\pi;16)\le74927/100000\) and \(D_{169}(\ln 2;4)\le74645/100000\) are finite certificates. \(D^-(\pi;16)<1\), \(D^-(\ln 2;4)<1\), `OB-07`, and `OB-12` stay Open. No benchmark status changes.

**Provenance.** This is a cross-provider AI review. It is not independent human peer review. It changes no evidence label, registry entry, or benchmark status. The only file written for this review is this note.

## Exact replay

Local Windows AMD64, CPython 3.13.13, the interpreter named in the lane note. Both processes were started from the repository root. Stdout was captured as the script's raw bytes, without a shell re-encoding.

| Command | Exit | Stderr | Stdout bytes | Stdout SHA-256 |
| --- | --- | --- | --- | --- |
| `python -I -B scripts/phase58_w2_ex_logpi_sameorigin_astra.py` | 0 | empty | 706 | `cfd4a6e618f06c824b05d773e50b1b1d3da54f732f9e403c25660a0146be8064` |
| `python -I -B -O scripts/phase58_w2_ex_logpi_sameorigin_astra.py` | 0 | empty | 706 | `cfd4a6e618f06c824b05d773e50b1b1d3da54f732f9e403c25660a0146be8064` |

The two stdouts are byte-identical, LF-terminated ASCII. Stderr is 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The script file is 20,693 bytes, SHA-256 `698725563fff02849abec5afeda74ac35789185dccd4673bf65e8eb4b9c4338b`. All three hashes match the lane receipt. The script bytes were unchanged by the runs.

An independent walk of the source AST, separate from the script's own guard, finds no `ast.Div`, no `ast.Assert`, no `float` or `complex` name, attribute, or constant. The eight probes `float(1)`, `complex(1)`, `a.float`, `a.complex`, `0.1`, `1j`, `1/2`, and `assert 1` are rejected. Floor division is exact and remains allowed. The `-O` run has nothing to strip, and the bytes match.

A second program, which does not import the audited verifier, recomputed the signed counts from a positive BBP tail and a positive Taylor tail. It reproduces 34 and 33 for \(\pi\), 42 and 43 for \(\ln 2\), the floors 25073 and 25355, the window counts 9 and 7, the pins \(-356934/10^6\) and \(-335253/10^6\), the prime totals 721, 753, and 4,536, the filtered counts 7 and 6, six literal label matches, and zero translated matches. Every instance of (4) on the 721 incidences holds, and every translated window lag, including \(302\to328\), lies strictly inside \((-1/4,1/4)\).

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## 1. Two words, and one change under a carry

**Paper proof, re-derived.** For an open interval \((l,r)\) and scale \(s=Lb^m\), the integers \(\lfloor sx\rfloor\) are exactly \(\lfloor sl\rfloor,\ldots,\lceil sr\rceil-1\). The number of words is \(\min(b^m,\lceil sr\rceil-\lfloor sl\rfloor)\), and an interval of width \(\varepsilon\) contributes at most \(1+\lceil s\varepsilon\rceil\). Thus \(s\varepsilon\le1\) leaves one or two words. The native scale \(16^N\) meets this bound at width \(16^{-N}\). Each lag scale \((16^h-1)16^{N-h}\) is strictly smaller, so the same width still leaves at most two words. A symmetric neighborhood of radius below one cell can meet three words; the tested interval \((19/64,25/64)\) meets the cells 4, 5, and 6 at scale 16. The joint scales 256 and 240 on an interval of width below \(1/256\) produce the three pairs \((0,0),\ (1,0),\ (1,1)\).

Adjacent terminal integers differ by a single pivot digit followed by a run of fifteens against a run of zeros, or by the full-word wrap of \(16^m-1\) against 0. Digits 0 and 15 lie outside both quarter alphabets \(\{4,5,6,7\}\) and \(\{8,9,10,11\}\). Digit 12 contributes to the closed test \(\|d\|\ge1/4\) only when the remaining digits vanish, and that happens only at the pivot of an \(11\to12\) carry. On a proper suffix the centered displacement is \(\pm16^{n-m}v\) with magnitude at most \(1/16\). Each one-sided indicator, and their union, therefore changes in at most one coordinate. The full wrap changes none. A direct enumeration of every pivot, including that wrap and the exact value \(-1/4\), has worst change 1. The true word is one of the two candidates, so on every subinterval each candidate count is within one of the count for \(\pi\).

The same carry gives the stronger suffix formula for the original digit word. For \(j<n<n+h<N\) both candidate displacements lie in \((-1/16,1/16)\). A pure sign test still separates the positive and negative suffixes; the quarter test does not. Discarding \(d\) terminal digits until the shortened scale satisfies the one-word-width bound spreads each threshold count by at most \(\min(m,d+1)\). The circle distance to zero is 1-Lipschitz, so two origins in an enclosure of width \(16^{-N}\) have lag-distance sums differing by less than \(1/15\).

The fixed head is the Phase 57 denominator-profile truncation. With \(q=2^{t+3}P\), \(m=2\lceil(t+4)/4\rceil\), and \(F=4(A_m(q/(2q+1))+A_m(q^2/(3q^2+3q+1)))\), the omitted third angle and the two alternating remainders give
\[
0<\pi-F<4\cdot2^{-2m}+2/q<2^{-t}.
\]
Each reduced summand denominator is prime to \(P\). The audited bracket of \(F(E_{127},544)\) lies on the same side of the positive BBP enclosure, and the coarser width \(16^{-126}\) meets exactly 257 native words and 241 lag-one words.

## 2. Finite windows, and the comparisons that recover \(\pi\)

**Paper proof, re-derived.** Adding \(V_n=16^{n-a}z/G\) changes the unwrapped native residual by exactly \(V_n\). An allowed error \(\delta_n\) therefore forces \(|z|\le G\min 16^{a-n}\delta_n\). Inside one splice packet the lag residual changes by \((16^h-1)16^{n-a}z/G\), so one exact unwrapped comparison forces \(z=0\). Modulo one, the surviving classes on an odd grid are the stated gcd. A pure circle comparison is unchanged by the translate \(k/[16^{n_0}(16^h-1)]\) at every later start of that lag.

The normalized lag residual at a varying lag \(h_n\ge1\) is \((e_{n+h}-16^{-h}e_n)/(1-16^{-h})\), where \(e_n=16^{-n}(H'_n-H_n)\). If the heads converge to \(y\) and to \(\pi\), this expression converges to \(y-\pi\), because the denominator is at least \(15/16\). A residual \(o(16^{n+h}-16^n)\) therefore forces \(y=\pi\). The same conclusion follows from native residuals \(o(16^n)\), and from origin enclosures whose widths tend to zero. Reducing the lag on the circle discards the integer that carries this limit.

In the other order, any finite list of strict BBP inequalities has positive clearance at \(\pi\). Appending \(\sum_{k\ge0}16^{-2^k}\) after a long enough literal prefix preserves those inequalities, keeps the tested heads, and produces an irrational distinct from \(\pi\). Through position \(N\) the tail has \(O(\log(2N))\) spikes. Summing backward from each spike is a geometric series, so \(\sum_{n<N}\|16^ny\|=O_y(\log(2N))\) after the fixed prefix is charged once. The normalized distance to zero tends to 0, and the triangle inequality gives the same limit for every lag. Hence \(D_N(y;16)\to1\). A separate continuation for each finite test supplies no single real that survives every shrinking absolute test.

The BBP tail bound used in the note is true for every \(n\ge0\). The rational function \(1/k^2-c_k\) has positive numerator for every integer \(k\ge1\): after the shift \(k=t+1\) every coefficient is nonnegative and the leading coefficient is 3136. The limit is \(k^2c_k\to15/64\). Therefore
\[
0<\tau_n=\sum_{j\ge1}c_{n+j}16^{-j}<\sum_{j\ge1}(n+j)^{-2}16^{-j}<1/(15(n+1)^2).
\]
The series identity \(16^n\pi=H_n+\tau_n\) remains the cited external input.

## 3. The removal window and one translated origin

**Paper proof, re-derived.** For \(p>7\) in the band \(i/2<p\le i\), the index \(p\) is retained and \(2p\) lies beyond \(i\), so the slot is unique and \(pY_i\equiv2^{i-p}\pmod p\). On a pair \(j=i+2h\) the same prime in \(j/2<p\le i\) contributes
\[
E(Y_j-Y_i)\equiv(E/p)(4^h-1)2^{i-p}\pmod p,
\]
which is (4). Seeding the dyadic-ternary factor and the overlapping primes of nonzero residue leaves the complementary modulus \((M_j/q)/U\). For fixed lag the cancelled primes divide the fixed integer \(4^h-1\), so the prime-number theorem still gives \(\log m_*=j/2+o(j)\). The denominator profile alone therefore leaves a grid fine enough to pass within \(1/(2m_*)\) of any prescribed circle point. The exact tail identity (6) recovers one integer once both lookaheads share a terminal index. Replacing those tails by a common finite cutoff changes the lag by a negative quantity smaller than \((2^j-2^i)2^{-d}/(d+1)\).

The paired shift \(\Delta=z/(2^{i_0}G)\) is integral at every new single-slot prime, because every prime factor of \(G\) is at most \(\lceil i_0/3\rceil\). Its denominator divides \(M_i/q\) and is prime to the seed \(T_i(q/3)U\). The distance \(1/(200q)\) is the estimate already proved for this grid in the paired-window argument; a lag of two such shifts is at most \(1/(100q)\). The binomial lower bound \(G_a\ge2^r/((r+1)r^4)\) is the central binomial coefficient divided by at most \(r^4\), and it produces the packet error \(\ll a^5 2^{-a/12}\). The resulting sparse series preserves the retained prime powers: a new maximal power at an entry has strictly larger valuation than the adjustment denominator, and every smaller power is already present.

At the audited packet \(q=243\), which lies outside the asymptotic ratio strip and is checked directly, there are 30 rows \(244,246,\ldots,302\), each with 3-part exactly 81. They contribute 753 single-slot incidences. The 29 adjacent pairs contribute 721 overlapping incidences, and (4) holds at each of them. Literal \(\ln 2\) has 9 negative and 7 positive quarter hits on those pairs. The filtered series has 7 and 6. The literal label-match count is 6. The odd part of the four-companion grid through 82 has bit length 94. The audited nonzero class modulo that grid makes every translated lag on the 29 pairs, and the cross-insertion lag \(302\to328\), strictly smaller than \(1/4\) in absolute value. The same origin has no label match on the 47 even shifts \(244,\ldots,336\). The only new 5-ray index between 302 and 328 is 320, and its head contribution is \(2^8/320=4/5\). The global control changes coefficients at 193, 247, and 313, and the 4,536 prime incidences from shift 193 through 372 are the single-slot count on that range.

## 4. The two finite discrepancy bounds

**Finite certificate, re-derived.** Let \(S\) be the sum of the \(N-1\) consecutive circle distances, and let \(\#I\) count the \(N\) prefix points in an arc of length \(\ell\). A step with both ends in the arc has length at most \(\ell\). Each of the \(N-\#I\) complementary points meets at most two steps, and assigning every remaining step to one such point charges it at most \(1/2\). Hence
\[
S\le\ell(N-1)+(N-\#I),\qquad S/N\le\ell+1-\#I/N.
\]
The complementary arc gives the opposite deviation, so \(|\#I/N-\ell|\le1-S/N\). Therefore
\[
D_N\le1-N^{-1}\sum_{n<N-1}\|b^{n+1}x-b^nx\|.
\]
The inequality holds for every tested configuration of at most eight explicit points, including clustered points, equally spaced points, and the two antipodal points.

The audited lower sums round down to 25073 and 25355 in units of \(1/100000\). An independent enclosure, tight enough that its lower and upper distance sums have the same floor, reproduces those two integers. Thus \(S/N\) is at least the displayed fraction, and
\[
D_{128}(\pi;16)\le74927/100000,\qquad D_{169}(\ln2;4)\le74645/100000.
\]
The first 128 hexadecimal shifts have 34 displacements below \(-1/4\) and 33 above \(1/4\). The first 169 quaternary shifts have 42 below \(-1/4\) and 43 above \(1/4\). The displacement at \(35\to36\) lies strictly between \(-356934/10^6\) and \(-356933/10^6\). The displacement at \(302\to328\) lies strictly between \(-335253/10^6\) and \(-335252/10^6\). The older prime-bearing subcount is 120 pairs, 1,314 incidences, split 33 and 32, with mean floor 24092 and the weaker bound \(75908/100000\).

These are bounds at two finite prefixes. A positive lower density of separated pairs on unbounded prefixes is not proved. \(D^-(\pi;16)<1\), \(D^-(\ln 2;4)<1\), and prescribed base-4 digit occurrence for \(\pi\) (`OB-07`) and for \(\ln 2\) (`OB-12`) remain Open.

## Scope

The two-word count, the carry bound, the rigidity of unwrapped comparisons, the sparse obstruction, the slot congruence (4), and the charging bound for \(D_N\) are Paper proof. The BBP series and the prime-number theorem are External input, used where the note cites them. The numerical prefix counts, the two discrepancy fractions, the window \(q=243\), and the delayed and global controls are a Finite certificate. No asymptotic discrepancy target and neither open digit problem changes status. Cross-provider AI review is not independent human peer review.
