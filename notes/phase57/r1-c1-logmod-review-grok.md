# R1-C1-LogMod-Grok · Cross-provider review of W1-C1-LogMod

**Verdict: Accept with minor fixes.**

Reviewed [notes/phase57/w1-c1-log2-dyadic-astra.md](w1-c1-log2-dyadic-astra.md) and [scripts/phase57_w1_c1_log2_astra.py](../../scripts/phase57_w1_c1_log2_astra.py) on `research/phase-57-classical-digit-distribution`. No Critical or Major finding. One Minor and one Nit are recorded below. The analytic claims in Theorems 1–3, the fresh-anchor proposition, the signed carry, formula (8), and the conditional transfer re-derive as stated. The finite certificate replays exactly.

**Provenance.** This is a cross-provider AI review. It is not independent human peer review. It changes no evidence label, registry entry, or benchmark status. `OB-12` stays Open. The only file written for this review is this note.

## Exact replay

Local Windows AMD64 CPython 3.13.13, the interpreter named in the lane note. Both processes were started from the repository root. Hail was not re-executed in this review; the local stdout hash is the hash the lane attributes to both hosts.

| Command | Exit | Stderr | Stdout SHA-256 |
| --- | --- | --- | --- |
| `python -I -B scripts/phase57_w1_c1_log2_astra.py` | 0 | empty | `9e16a2953fa5e9c61013c9e2a4d80c852e9eddfa85833b20012afc8e3a85d144` |
| `python -I -B -O scripts/phase57_w1_c1_log2_astra.py` | 0 | empty | `9e16a2953fa5e9c61013c9e2a4d80c852e9eddfa85833b20012afc8e3a85d144` |

The two stdouts are the same 1,577 bytes. Stderr is 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The script file is 18,803 bytes, SHA-256 `a70d42b105564669a064cfa50375ace01ee4fa6ed4ceeb717538a44fd2a8a46a`. All three hashes match the lane receipt.

An independent walk of the source AST, separate from `audit_self`, finds no `ast.Div`, no `ast.Assert`, no `float` or `complex` name or attribute, and no float or complex constant. The same walker rejects the nine probes `float(1)`, `complex(0)`, `1.5`, `3j`, `2/3`, `assert 1`, `x.float`, `x.complex`, and `x /= 2`. Floor division is accepted, which is the integer division the certificate uses. The `-O` run has nothing to strip, and the bytes match.

## Findings

### Critical

None.

### Major

None.

### Minor

1. **Domain of the twelve pair frequencies at \(B_{59049}\).** The lane reports that the pairs \((d(-G_i), b_n)\) occur between 1,100 and 1,176 times apiece, and then says these counts are for the core over the whole packet. The verifier increments that tally only on single-term rows (`good[-1]` in `label_packets`), and it checks that the twelve tallies sum to the selected-row count. Those four label counts sum to 13,836, and \(13836/12 = 1153\), which sits between 1,100 and 1,176. The whole packet has 59,049 starts, so a frequency near 1,153 is the single-term population. The proposition already states the \(1/12\) law on \(\mathcal N(J)\). The finite sentence should say the same: on the single-term rows of the whole packet \(B_{59049}\), the twelve pairs occur between 1,100 and 1,176 times apiece. The BA-260 existence theorem remains restricted to its proportional subwindow, as the next sentence says.

### Nit

1. **The executable discrepancy allowance is one unit looser than Theorem 1.** Theorem 1 bounds the error by \(2\lfloor\log_2 U\rfloor+3\). The checker compares the truncated density bracket with \(2\cdot U.\mathrm{bit\_length}()+2\). For \(U\ge 2\) that allowance is \(2\lfloor\log_2 U\rfloor+4\). The paper constant is the one proved below, and every window tested here lies far inside it. The finite check still certifies formula (2) against a direct count.

## 1. The single-term density

**Paper proof, re-derived.** Let \(E=\operatorname{lcm}(1,\ldots,i)=TM\) with \(T=2^h\) and \(h=\lfloor\log_2 i\rfloor\), and let \(A=EY_i\). The summand of age \(t=i-k\), namely \(2^t E/(i-t)\), has 2-valuation \(h+t-v_2(i-t)\). It is visible modulo \(T\) exactly when \(t<v_2(i-t)\). For \(0<i-t<2^{h+1}\) one has \(v_2(i-t)\le h\), so a visible term needs \(t<h\).

Every Stoneham index is odd. At an even shift its age is odd, the denominator is odd, and the valuation is at least \(h+1\), so the term vanishes modulo \(T\). The same valuation kills every odd age. For even \(t\ge 2\) the visibility condition is the ray
\[
i=t+2^{t+1}k,\qquad k\ge 1.
\]
The restriction \(k\ge 1\) leaves the generator itself in \(\mathcal S\). At \(i\equiv 2\pmod 4\) the terminal term is \(E/i=(T/2)\cdot(\text{odd integer})\), hence \(A\equiv T/2\pmod T\) on \(\mathcal S\).

The residue class \(i\equiv 2\pmod 4\) has density \(1/4\). The least visible older age of a failed candidate lies in \(\mathcal S\): an older survivor of that generator would be an older survivor of the candidate. Distinct generators have disjoint rays, because a common point would put the earlier generator on the later one. Therefore
\[
\delta=\frac14-\sum_{t\in\mathcal S}2^{-t-1},
\]
and formula (2) is the exact interval count. An independent implementation of (2) agreed with a direct count on all \(1{,}125{,}750\) subintervals of \([1,1500]\), and on the lane's window across \(2^{80}\), where both counts are 23 in a width of 274.

The even ages \(t=2k\) contribute at most \(\sum_{k\ge 1}2^{-2k-1}=1/6\), so \(\delta\ge 1/4-1/6=1/12\), and the density among even shifts is \(2\delta\ge 1/6\).

For the sharp form, the ray at \(t=2\) is \(i\equiv 2\pmod 8\) with the point \(i=2\) retained. Its density is \(1/8\). Every later element of \(\mathcal S\) is \(6\pmod 8\). Summing \(2^{-t-1}\) over the whole class \(t=8j+6\) gives
\[
\frac{2^{-7}}{1-2^{-8}}=\frac{2}{255},\qquad \frac18-\frac{2}{255}=\frac{239}{2040}.
\]
The generator \(t=134\) satisfies \(134=6+2^{7}\), so it lies on the ray of \(t=6\) and is absent from \(\mathcal S\). Putting its density back yields
\[
\delta\ge\frac{239}{2040}+2^{-135}>\frac{239}{2040}.
\]
The lane's truncation at 150 is the same list obtained here, \((2,6,14,\ldots,126,142,150)\), with 134 absent, and the truncated lower bound exceeds \(239/2040\). Through generators \(t\le 4000\), the exact partial density exceeds \(239/2040\) by about \(2^{-135}\), as the next restored rays sit at much higher ages. Every primitive through 400 is \(6\pmod 8\) except \(t=2\), and none lies on an earlier ray.

**Endpoint error.** Let \(W=U-L+1\) and \(H=\lfloor\log_2 U\rfloor\). The class \(i\equiv 2\pmod 4\) contributes an error strictly less than 1. A ray with \(t\ge H\) has no point in \([1,U]\), because its first point is at least \(2^{t+1}\ge 2^{H+1}>U\). The omitted series is at most \(W\cdot 2^{-H}<2\). Each retained ray with \(t<H\) differs from its density by less than 2, and there are at most \(\lfloor(H-2)/4\rfloor+1\le(H+2)/4\) such ages. The resulting bound is at most \(2H+3\). On complete \(B_q\) the binary interval \([q+1,3q-1]\) has length \(2q-1\), so the single-term count is \(2\delta q+O(\log q)\).

The constant is loose. On the windows with right endpoint at most 4,000 that were compared with a density bracket through \(t\le 4000\), the largest absolute error found was about \(2.36\), against an allowance of 25 at that endpoint.

## 2. Equidistribution of the four labels

**Paper proof, re-derived.** For \(i\in[q+1,3q-1]\) the core denominator in the packet is exactly \(q\), and \(\{G_i\}=a/q\) with \(3\nmid a\). Between consecutive starts inside the packet the residue advances by multiplication by 4. At the last start, \(3G_{i+2}=12G_i+2/q\). Since \(12G_i\in(3/q)\mathbb Z\) and \(2/q<3/q\), the extra term preserves the floor. Elsewhere \(3G_{i+2}=12G_i\). The tail bound \(C_i<1/(6q)+2^{-6q}/(9q)<1/(5q)\) gives \(12C_i<3/q\), so the same floor is the true label. Each value of \(\lfloor 12\{G_i\}\rfloor\bmod 4\) occupies three twelfths.

One dyadic progression has residues \(a4^{dt}\bmod q\) with \(3\nmid a\) and \(d\) a power of 2. For a frequency of exact 3-power \(3^e\) in the denominator, \(e\ge 2\), set \(\ell=\lceil e/2\rceil\), \(L=3^{\ell-1}\) and \(B=3^{e-\ell}\). Cubing \(1+3^sw\) with \(3\nmid w\) and \(s\ge 1\) raises the valuation of the difference from 1 by exactly one, and a further exponent coprime to 3 preserves it. Thus \(4^{dL}=1+c3^\ell\) with \(3\nmid c\). Splitting \(t=r+Lv\) makes the binomial linear modulo \(3^e\). Each inner sum is geometric of slope \(b/B\) with \(b\) a unit, and its magnitude is at most \(B/(2\min(b,B-b))\). The order of \(4^d\) modulo \(B\) is \(B/3\), checked here for \(3^1\) through \(3^7\). Each slope occurs at most \(3^{2\ell-e}\le 3\) times, and the harmonic sum of reciprocal distances is \(O(B\log(2B))=O(\sqrt q\log(2q))\).

The two frequencies of reduced modulus 3 have normalized coefficients \(O(1/q)\) and trivial orbit sums at most \(N\). An interval has normalized coefficient at most \(1/(2\min(k,q-k))\). Fourier inversion therefore costs \(O(\sqrt q\log^2(2q)+N/q)\) on one progression, uniformly in the unit, the dyadic stride, and the endpoints. Formula (2) writes the selected rows as one baseline progression minus \(O(\log q)\) rays. Intersection with a residue class modulo a power of 2 preserves a dyadic stride. Summing the progression bounds produces (6), with an absolute implied constant. A label is three intervals, so the same \(O\) covers it. On a complete packet \(\#\mathcal N(B_q)=2\delta q+O(\log q)\), and the main term per label is \(\delta q/2\).

At \(q=59049\) the replay gives the four selected counts \(3458,3453,3436,3489\), sum \(13836\). The density bracket through \(t\le 4000\) places \(2\delta q\) at about \(13835.991\) and \(\delta q/2\) at about \(3458.998\). The \(O(\log q)\) packet error and the \(1/4\) law are both visible at this height. The \(O(\sqrt q\log^3(2q))\) envelope remains a paper bound; this one packet does not evaluate its implied constant.

## 3. The signed carry and the odd complement

**Paper proof, re-derived.** On every row, \(0\le v/M<1\) gives \(\{Y_i\}=(j+v/M)/T\), so \(j=\lfloor T\{Y_i\}\rfloor\). On \(\mathcal S\), \(A\equiv T/2\pmod T\). Because \(M\) is odd, \(M\cdot(T/2)\equiv T/2\pmod T\), and the two writings \([T/2-vM^{-1}]_T\) and \([(T/2-v)M^{-1}]_T\) agree. The raw quarter is exactly \(d_0=\lfloor j/(T/4)\rfloor\) once \(T\ge 4\).

The positive tail satisfies \(0<\tau_i<R_i<1/(i+1)\), hence \(T\tau_i<1\). The sum \(v/M+T\tau_i\) is strictly less than 2, so it can cross a quarter only from the last subcell \(j\equiv T/4-1\pmod{T/4}\), and it crosses by exactly one. Equality \(v/M+T\tau_i=1\) lands on the upper boundary, where the floor takes the next digit. The indicator in (4) is the right one, including wraparound. A symmetric distance to the nearest quarter would erase that direction.

For a jump of \(d\) steps, \(s=2^d T'/T\) is an integer. Expanding \(T'Y_{i'}=s\cdot TY_i+T'L\) leaves the fractional part \(\{sv/M+T'L\}\) and the displayed residue for \(j'\). The verifier checks every successive even step through 8,200. Separate exact checks of the jumps \(10\to 14\), \(14\to 20\), and \(22\to 30\) matched both the integer residue and the least fractional part.

**Formula (8).** For each maximal odd prime power \(P\parallel M\), terms with \(p\nmid k\) vanish in the local ring, and \(u_P=[Ta_P]_P\). If \(L_i=\sum u_P/P\), then \(ML_i\equiv A\pmod M\), so \(\{L_i\}=v/M\). Reducing \(v=M(L_i-\lfloor L_i\rfloor)\) at the odd inverse of \(M\) modulo \(T\) produces
\[
[vM^{-1}]_T=\Big[\sum_{P\parallel M}u_P P^{-1}-\lfloor L_i\rfloor\Big]_T.
\]
The equivalent splitting \(\{Y_i\}=\{[AM^{-1}]_T/T+\sum a_P/P\}\) follows by multiplying through by \(E\), and on \(\mathcal S\) the dyadic summand is \(1/2\). At the single-term row \(i=6\), where \(E=60\), \(T=4\), \(M=15\), \(v=4\) and \(j=2\), both sides of (8) are \(0\) and \(v/M=4/15\). The verifier repeats the identity on its 17 sample rows. The empty sum at \(M=1\) is the zero carry, as stated.

## 4. The BA-260 barrier and the restored anchors

**Theorem 3, re-derived.** The row lattice and the completed conditions \(\Delta\in p\mathbb Z_{(p)}\) for \(3<p\le i_0-1\), together with \(\Delta\in 9\mathbb Z_{(3)}\), are the Phase 56 corollary: \(\eta=2^{i_0}\Delta\) runs through \((K/T_0)\mathbb Z\), and \((K,T_0)=1\) makes the circle a complete set of \(T_0\) points. At offset \(s\), the dyadic residue is preserved exactly when \(4^s\eta\) is an integer, because the odd part of \(E_{i'}\) cannot cancel a dyadic denominator. The solutions modulo \(T_0=2^{h_0}\) number
\[
\gcd(T_0,4^s)=2^{\min(2s,h_0)}.
\]
This count was compared with a direct enumeration for every \(1\le h_0\le 12\) and \(0\le s\le h_0+1\). Each survivor has integral phase at that row, so it has the literal numerator \(V\) and the literal corrected digit there. A later offset multiplies an integer by a further power of 4, so the agreement persists. With no dyadic observation yet, every grid class has become integral once \(2s\ge h_0\), hence after at most \(\lceil(\log_2 T_0)/2\rceil\) corrected places. Omitting the factor 9 leaves the 3-part of \(E_{i_0}\) in the denominator; the lane's separation of that hypothesis matches the Phase 56 corollary.

**BA-260 exclusion.** The packet translate has the shape \(\eta=z/Q\) with \(Q\mid E_{i_0}\) and \(Q\) coprime to 210. Propagation preserves the residue modulo every later \(T_{i'}\). If the reduced denominator is \(d>1\), any prime factor of \(d\) is at least 11 and at most \(i_0\). The entry \(i_0\) is even, so that prime is at most \(i_0-1\) and is a completed absolute anchor, which a negative valuation fails. The argument is per packet and does not use the mod-nine condition. If \(d=1\), the phase is integral and the corrected digits are the literal digits. Thus every BA-260 translate that changes the circle phase is excluded. An integer change of origin can still move an absolute test while leaving the circle alone; the lane states that limitation, and the exclusion does not depend on a hit count.

**Fresh-anchor proposition, re-derived.** Under the published phase bound \(1/(20q)\), \(\{G_i\}\) stays at least \(1/(4q)\) from every quarter and the signed core tail is strictly less than \(1/(5q)\). The translated corrected digit is \(d(-z)\). For \(q\ge 9\) the point \(z\) is strictly inside a twelfth, because \(12z\in\mathbb Z\) would force \(3\mid a\). With \(r=\lfloor 12z\rfloor\),
\[
(d(-z),b_n)=(3-\lfloor r/3\rfloor,[r]_4).
\]
The twelve values are \((3,0),(3,1),(3,2),(2,3),(2,0),(2,1),(1,2),(1,3),(1,0),(0,1),(0,2),(0,3)\): every off-diagonal pair once, and no diagonal pair. Formula (6) on twelfths gives the count \(\#\mathcal N(J)/12+O(\sqrt q\log^3(2q))\) for each off-diagonal cell and count zero on each diagonal cell. The raw quarter agrees outside the \(2/q\)-neighborhood of the four boundaries. Each neighborhood holds at most five grid points, the orbit of 4 has length \(q/3\), and a complete packet visits each orbit point three times, for at most 60 exceptional rows. Marginal quarters of both coordinates are uniform of mass \(1/4\) in the limit, while the diagonal mass is zero.

The finite window is the one in the receipt. Starts 122 through 183 are the 62 starts \(n\in[122,183]\). An independent sieve finds the same 20 fresh primes from 251 through 367. The replay reports pole 11, 51 earlier vetoes, translated raw and corrected counts \((0,0)\), 13 literal corrected hits, and 15 single-term rows. Those are the hashed stdout figures, and the internal checks require the fresh anchors, the dyadic residues, the zero translated hits, and the off-diagonal pairing on those 15 rows.

## 5. The joint inequality, the transfer, and the open statement

**Paper proof, re-derived.** On the selected rows of \(J\), every start with \(b_n=f_q(n\bmod P)\) lands in \(H_J\) or in \(D_f\). Formula (6) on the \(P\) dyadic classes counts these matches as \(N_J/4+O(P\sqrt q\log^3(2q))\), which is (7). For \(P=o(\sqrt q/\log^3(2q))\) a zero-hit trajectory disagrees with every such packet-dependent table on at least \(N_J/4-o(q)\) selected rows. A table with at most \(N_J/4-\epsilon q\) disagreements, \(\epsilon>0\) fixed and \(P\) inside that range, forces \((\epsilon-o(1))q\) genuine hits. The lane is explicit that neither the carry recurrence nor the incomplete sum supplies the missing upper bound on the literal disagreements. The period-16 exhaustion at \(B_{2187}\) checks the combinatorial half \(H+D\ge M\) for every table, by maximizing \(M-D\) separately on each residue and comparing it with the 139 single-term corrected hits. It does not claim the Fourier main term.

The exchange paragraph uses the least representative in (3) and (5), and the coprime splitting \((u+w/C)/D\) is the same phase as Lemma 2 of the Phase 56 cofactor note. The signed errors are \(+R_i\) and \(-C_i\), added before the digit. That sign is the sign proved for (4).

**Conditional, and Open.** A packet of \(q\) starts ends at prefix length \((3q+1)/2\). At least \(\gamma q\) hits inside the packet give upper prefix density at least \(2\gamma/3\) along those endpoints. The Phase 55 fourth-label transfer then contributes a factor \(3/16\), and
\[
\frac{3}{16}\cdot\frac{2\gamma}{3}=\frac{\gamma}{8},
\]
so the stated bounds are \(D^-(\ln 2;4)\le 1-\gamma/8\) and, in prefix density \(\lambda\), \(1-3\lambda/16\). The step uses normality of the Stoneham core and is marked **Conditional**, with the external citation in place. The same paragraph is marked **Open** on both infinitely many genuine literal hits and an asymptotic discrepancy improvement.

`OB-12` asks whether every base-4 digit of \(\ln 2\) occurs infinitely often. The lane proves neither a literal hit on infinitely many packets nor \(D^-(\ln 2;4)<1\). The benchmark row stays Open. Nothing in the note promotes a finite count to a benchmark status. The labels used for the proved statements are **Paper proof** and **Finite certificate**, and the unfinished implication is **Open**.

The replay's other printed measurements match the note: \(B_{243}\) has 57 single-term rows, 14 raw hits and 13 corrected hits on those rows, and 56 corrected hits on the packet; \(B_{2187}\) has 513 single-term rows, 139 corrected hits on those rows, and 558 corrected hits on the packet; the signed-crossing counter through shift 8,200 is 11; the ternary splitting suite has 120 cases. The packet raw counts 56 and 559 are present in the stdout and are compatible with the corrected counts the note quotes.

## Scope of this review

The re-derivation covers the density, the \(O(\log q)\) packet error, the \(1/4\) label law, the twelve off-diagonal cells, the restored-anchor kernel, and the exclusion of every BA-260 translate that changes the circle phase. The finite certificate was re-executed in both interpreter modes and checked by a separate AST walk. Cross-provider AI review is not independent human peer review.
