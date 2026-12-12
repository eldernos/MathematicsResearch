# R1-C2-LogRep-Grok · Review of the literal ln 2 companion lattices

**Reviewer:** R1-C2-LogRep-Grok (xAI Grok 4.7), cross-provider audit of Sol xhigh.
**Targets:** [w1-c2-log2-paired-sol.md](w1-c2-log2-paired-sol.md), [phase57_w1_c2_log2_sol.py](../../scripts/phase57_w1_c2_log2_sol.py).
**Cross-checks:** [Phase 56 absolute anchors and BA-260](../phase56/w2-ex-log-pi-cofactors-astra.md), [Wave I Lambert control](../phase56/w1-log-pi-paired-sol.md), [C1 exchange](w1-c1-log2-dyadic-astra.md), [D2 exchange](w1-d2-pi-cofactors-astra.md).
**Scope:** The four companion identities and scaled tails, the rough-lattice reduction, the rejection of the published \(q=243\) translate, the shared-grid zero-hit construction and its proportional extension, the complementary numerator sent to Wave II, the evidence labels, and the exact replay. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, Minor, or Nit finding. The corrected atanh prefactor is \(2/(3(2m+1)9^m)\). The joint rough lattice is exactly \(E_{r_0}^{>7}\), and the atanh-only lattice is exactly \(E_{2r_0-1}^{>7}\). Those cuts force the stated ranges \(0<c<1/3\) and \(0<c<2/3\). The published \(q=243\) origin is vetoed by every companion, and the replacement origins have 31 and 62 consecutive zero-hit starts. The numerator identity recovers \(E_i Y_i\). The hit-density target stays Open, and so does `OB-12`.

## Replay

Local Windows AMD64, CPython 3.13.13, captured the child process stdout as bytes (no text-mode redirection):

```sh
python -I -B scripts/phase57_w1_c2_log2_sol.py
python -I -B -O scripts/phase57_w1_c2_log2_sol.py
```

Both processes exited 0. Stderr was empty. The two stdout streams are the same 1,084-byte ASCII transcript with LF endings and no CR. An independent walk of the syntax tree found no `ast.Div`, no `ast.Assert`, and no float or complex constant, name, attribute, or import. The process calls `audit_self` before any arithmetic, so the nine negative controls ran.

- Script SHA-256 (17,346 bytes, LF): `5edc03ccbb9e5de841dc01205a9ea3244e6dcab306fd909eff59ef1939721c18`.
- Stdout SHA-256 (1,084 bytes): `43c3952364c344aa75d7e1ddb8ee6ca40fbebfa3deed293e2934fa9d9d5dcfbf`.
- Stderr SHA-256 (0 bytes): `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The transcript is the one printed in the lane note. In packet order \(3,9,27,81,243\) the Taylor tube covers \(2,7,25,81,240\) starts and certifies \(0,2,12,24,55\) hits. Each companion, and their intersection, covers every start and certifies \(0,2,12,24,56\) hits. The short atanh cut isolates the rough lift on \(3+2+0+0+0=5\) starts; the deep cut isolates it on all \(363\). Taylor-only poles occur on \(359\) rows of each companion, and a strictly deeper companion denominator occurs on all \(363\). The four rows without a prime \(p>7\) in \((i/2,i]\) are exactly \(i=4,6,8,10\). Raw-to-corrected quarter changes are \(7,0,0,0,1\). The certified upper gap is at least \(2510605/2^{32}\).

The published BA-260 origin on \(B_{243}\) keeps all \(20\) fresh anchors and has \((0,0)\) raw and corrected hits on the \(62\) starts \(122,\ldots,183\). Every companion rejects it at \(i=244\). The first prime of insufficient denominator exponent is \(13,11,11,13\) for atanh, Machin, signed Machin, and the split. The atanh replacement keeps those \(62\) zeros and all \(20\) anchors, on a \(208\)-bit grid, with reduced origin denominator \(447\) bits. The four-companion replacement keeps \(31\) zeros on starts \(122,\ldots,152\) and the \(9\) fresh anchors in that window, on a \(94\)-bit grid, with reduced origin denominator \(320\) bits. Lambert at \(N=2,\ldots,511\) leaves a nonintegral cofactor on \(508\) rows at each origin and crosses the next binary floor on \(10\) and \(16\) rows.

## 1. The four companions

Integrating \(2/(1-z^2)=2\sum_{m\ge0}z^{2m}\) from \(0\) to \(1/3\) produces

\[
\sum_{m=0}^{\infty}\frac{2}{3(2m+1)9^m}=2\operatorname{atanh}\frac13=\ln2.
\]

The factor \(2/3\) is required. With \(r=\lceil i/3\rceil\), the omitted term is \(e=2^{i+1}/(3(2r+1)9^r)\). Consecutive omitted ratios are strictly less than \(1/9\), so the scaled error lies strictly between \(e\) and \(9e/8\). The displayed odd lattice \(3\cdot9^{r-1}\operatorname{lcm}(1,3,\ldots,2r-1)\) clears every retained denominator.

The node products \((9/8)(27/25)^2(10/9)^4\), \((10/9)^7(24/25)^2(81/80)^3\), and \((3/2)(4/3)\) are exactly \(2\). An exact fraction check confirmed all three. For a node of ratio \(a/b\), the tail after \(r\) terms lies strictly between the first omitted term and that term times \(b/(b-a)\); a negative weight swaps the endpoints, and the note's \(\min/\max\) form is the right enclosure. Summing endpoints preserves the strict bounds. For signed Machin, \(7\cdot10^{-(r+1)}>(25/12)25^{-(r+1)}\) at every \(r\ge0\), so the lower endpoint stays positive even after the negative majorant is included. The cuts \(r=\lceil i/3\rceil\) and \(r=\lceil2i/3\rceil\) give \(2^i\le8^r\) and \(2^i\le2^{3r/2}\). Against ratios \(1/9\) and \(1/3\), all four scaled tails decay geometrically. The coefficient formula \(E_r L_0^r/\gcd(E_r L_0^r,2^i)\) is a genuine, possibly unreduced, denominator of the scaled head.

On \(q\le i<3q\), the last core term is a power of \(2\) modulo \(3\), so \(qG_i\) is an integer prime to \(3\) and the distance from \(G_i\) to every quarter is at least \(1/(4q)\). The omitted core satisfies \(2^{i-3q}/(3q)<C_i<2^{i-3q+1}/(3q)\). For \(i\le3q-1\) the first term is at most \(1/(6q)\) and the indices from \(9q\) on contribute less than \(2^{-6q}/(9q)\), hence \(C_i<1/(5q)\). The same bound at the packet endpoint was checked directly for \(q=3,9,27,81\). The true core therefore stays more than \(1/(20q)=1/(4q)-1/(5q)\) from every quarter. The forward Taylor remainder after a lookahead of \(t\) is strictly less than \(2^{-t}/(i+t+1)\), which is twice the first omitted term and is the bound implemented by the verifier. The non-core remainder \(T_i-C_i\) is positive and less than \(1/(i+1)\).

At row \(i+2\), \(3G_{i+2}\) has denominator \(Q/3\) for \(Q\) the latest ternary power in that head, so its distance to the next integer is at least \(3/Q\). The positive multiple \(3C_{i+2}\) is strictly smaller, including on the single row \(i=3q-1\) where the head has already absorbed \(3q\). Thus \(\lfloor3G_{i+2}\rfloor=\lfloor12\cdot2^i S\rfloor\), and \(b_n\) is that residue modulo \(4\).

The quarter test is unwrapped. A companion correction may have either sign; the Taylor correction \(T_i-C_i\) is positive. The distance from a raw head to the next quarter is \((\lfloor4Z\rfloor+1)/4-Z\), and it equals \(1/4\) when \(Z\) sits on a boundary. All twelve cells \(r=\lfloor12z\rfloor\) satisfy \(d(-z)=3-\lfloor r/3\rfloor\neq[r]_4\), so the zero fixed-point label differs from the unused fourth label once the core is clear of the boundaries.

## 2. Prime powers and the Wave II numerator

If the \(p\)-adic denominators of \(H_i\) and \(A_i\) differ, the deeper pole survives in \(p^h(H_i-A_i)\) modulo \(p\), with its original sign. For a Taylor-only prime \(i/2<p\le i\) outside the companion lattice, that residue is \(2^{i-p}\). Atanh has no such factor once \(p>2r-1\) and \(p>3\); either Machin lattice has none once \(p>r\) and \(p>5\). The same congruence was recomputed from the harmonic recurrence at the primes \(5,11,13,17,19,37,41,101\), together with the second absolute anchor.

For atanh at \(2r-1=3^a\), the last denominator has \(3\)-valuation \(2r-1+a\), and every earlier term is smaller by at least \(3\). This exceeds \(v_3(E_i)\) whenever \(i\le3r\). Every \(a\ge1\) contributes an even row: \(i=3r\) when \(a\) is odd and \(i=3r-1\) when \(a\) is even. For the first Machin list, the node \((2,2,27)\) at \(r=3^a\) has unique \(3\)-valuation \(3r+a\), and the node \((4,1,10)\) at \(r=5^a\) has unique \(5\)-valuation \(r+a\). Both exceed the Taylor valuation for every positive exponent. A pole that remains in \(H_i-A_i\) makes the raw circular separation at least \(1/L\). That quantity can be far smaller than a quarter. The signed correction of the difference is exactly \(T_i-U_i=-D/L\), so both corrected totals equal \(2^ix\) and a raw-head gap does not separate them.

The exchange formula is an identity. With \(B=FA_i\) and \(D=L(H_i-A_i)\),

\[
D+(L/F)B-LG_i=L(H_i-A_i)+LA_i-LG_i=LY_i,
\]

and dividing by the integer \(L/E\) returns \(EY_i\). Reducing the numerator modulo \(L\) before that division returns the same least residue \(V_i\). For a known block \(v=V_i\bmod M\) and \(Q=E/M\), the missing integer is \(J=(EY_i-v)/M=Q(A_i-G_i+U_i-T_i)-v/M\). The open endpoints in the note are what remains after replacing \(U_i-T_i\) by its strict bounds \(U_i^--T_i^+\) and \(U_i^+-T_i^-\). The admissible integers are \(\lfloor\ell\rfloor+1\) through \(\lceil u\rceil-1\). When the two agree, \(V_i=v+M[J]_Q\).

The width claim is also exact. The Taylor tube at lookahead \(t\) has width \(2^{-t}/(i+t+1)<2^{-t}\). The atanh tube has width \(e/8\). Under \(3r\ge i+t+2\) and \(9^r>2^{3r}\), that width is less than \(2^{-t}\). Choosing \(2^t>4Q\) makes the lifted interval shorter than \(1/2\), so it contains only the absolute integer \(J\). The reconstruction spends the extra Taylor terms and the atanh numerator. It does not locate \(V_i\) in the moving fourth-label cells. That placement is the Open target, in agreement with the C1 request for \(V\) and with the signed tail that D2 adds before the radix digit.

## 3. The BA-260 grid and the zero-hit translate

Let \(i_0=q+1\), \(r_0=\lceil i_0/3\rceil\), and let \(Q_0=E_{i_0}^{>7}\). Both Machin coefficient lattices have rough part \(E_{r_0}^{>7}\), because their node bases contribute only the primes \(2,3,5\). Atanh contributes every odd prime power through \(2r_0-1\), and the split cut equals \(2r_0-1\) on this ternary family, so those two rough parts are multiples of \(E_{r_0}^{>7}\). Membership of one common shift in all four lattices, at the initial row or at every later even row, is therefore exactly

\[
j\equiv0\pmod{Q_0/Q_*},\qquad Q_*=E_{r_0}^{>7}.
\]

Later cuts only enlarge the rough part, and multiplication by a power of \(4\) does not change it. The atanh-only modulus is the larger group \(E_{2r_0-1}^{>7}\). In both cases the shift changes a companion numerator by a multiple of \(F_i/Q_*\) and the Taylor numerator by a multiple of \(E_i/Q_*\).

The retained proportion is \(Q_*/Q_0\). The central binomial is at least \(2^j/(j+1)\) and divides \(E_j\), since a base-\(p\) addition of two parts equaling \(j\) has no leading carry and hence \(p\)-valuation at most \(v_p(E_j)\). Removing the primes \(2,3,5,7\) costs at most \(j^4\). This is the BA-260 lower bound \(E_j^{>7}\ge2^j/((j+1)j^4)\). In the other direction, \(E_j\) divides \(E_{\lceil j/2\rceil}\binom{j}{\lfloor j/2\rfloor}\): a prime power in \((\lceil j/2\rceil,j]\) leaves its lower power in the half-lcm, and the two halves of \(j\) force at least one carry of that prime into the binomial. The central binomial is at most \(2^j\) for even \(j\) and at most \(2^{j-1}\) for odd \(j\), so induction from \(j=1\) gives \(E_j\le4^j\). Both the divisibility and the two bounds were checked for every \(j\le800\). Therefore

\[
Q_*/Q_0\le(i_0+1)i_0^4\,2^{2r_0-i_0}.
\]

The bound counts residue classes. It is not a sampling statement about the literal origin.

For \(0<c<1/3\) set \(W=\lfloor c i_0/2\rfloor\). The anchor primes are exactly the primes in \([i_0-1,i_0+2W+1]\). For \(m\ge2\), \(i_0-1=q\) is composite and \(i_0\) is even, so every such prime exceeds \(i_0\) and is coprime to \(Q_*\); the forced factor \(9\) is coprime to the rough part as well. The representative \(j_*=K[-\nu K^{-1}]_{Q_*}\), with \(\nu=\lfloor Q_*2^{i_0}x+1/2\rfloor\), satisfies \(j_*\equiv-\nu\pmod{Q_*}\). Adding a multiple of \(KQ_*\) preserves the class and makes the origin nonzero if the representative vanishes. Then \(\Delta_*\in p\mathbb Z_{(p)}\) at each fresh prime and \(\Delta_*\in9\mathbb Z_{(3)}\).

The two anchor lines were recomputed from \((1-1/2)^p\). The binomial identity \(\binom{p}{k}/p\equiv(-1)^{k-1}/k\pmod p\) gives \(\sum_{k=1}^{p-1}2^{-k}/k\equiv f_p\pmod p\), and removing the core gives the first line. Passing to \(p+1\) adds \(2^{-p}+p/((p+1)2^{p+1})\). The expansions \(2^{-p}\equiv(1-pf_p)/2\pmod{p^2}\) and \(((p+1)2^{p+1})^{-1}\equiv1/4\pmod p\) give the second line. A translate changes those lines by \(\Delta_*\) and \(p\Delta_*\), both of which vanish to the required order. The same \(4^s\) propagation preserves head differences, Taylor links, and signed tails relative to \(x+\Delta_*\).

At offset \(s\le W\) the translated total is at most \(4^W/(2Q_*)\) from an integer. For the four-companion grid, \(Q_*\) has about \(2^{i_0/3}\) bits, so any fixed \(c<1/3\) makes this smaller than \(1/(20q)\) for large \(q\). For atanh alone the grid has about \(2^{2i_0/3}\) bits, and the same comparison allows every fixed \(c<2/3\). The core clearance then pins the corrected digit to \(d(-2^iS)\). That is the zero fixed-point label, hence not \(b_n\). Every corrected-hit indicator on the subwindow is zero. The construction moves the companion enclosures with their heads. One literal unshifted companion numerator would force the circular translate to be zero. The all-past-anchor constraint from Phase 56 remains stronger than these fresh tests.

The finite window is the same construction, not a substitute for the asymptotic quantifiers. At \(q=243\), \(i//8=30\) gives the \(31\) starts \(122,\ldots,152\) and the nine primes from \(251\) through \(293\). The atanh run uses the full fresh set of twenty primes and the same \(62\) starts as the published translate. Direct valuation explains the veto: \(11^2=121\le163\) but \(13^2=169>163\), while the Machin cut \(r=82\) stops before \(121\). The published origin therefore meets atanh and the split only up to the first power of \(13\), and meets either Machin lattice only up to the first power of \(11\).

## 4. Lambert control and labels

For \(d_0=2^{\lfloor\log_2 N\rfloor}\) and \(J=2^{d_0/2}+1\), every prime divisor of \(J\) has order of \(2\) equal to \(d_0\). On \(1\le d\le N<2d_0\) the only such pole is \(d=d_0\). The cofactor \(J-2\) is a unit modulo \(J\), and \(J(J-2)=2^{d_0}-1\), so

\[
JH_\ell\equiv -d_0^\ell 2^{(N+s)\bmod d_0}/2\pmod J.
\]

The combination \(H_3-d_0^2H_1\) cancels \(J\), while the multiplier \(d_0^2+1\) retains all of \(J\) because the uncancelled residue is a unit. The omitted first-power combination is an integer: the sums of \(1,k,k^2,k^3\) against \(2^{-k}\) are \(1,2,6,26\). The positive residual is the displayed series. Restarting the Phase 56 majorant at \(N+16\) produces exactly \((88/27)(N+17)^3 2^{s-N-32}\). The verifier's separate heads, termwise difference, composite check at \(641\mid2^{32}+1\), and binary floor comparison implement that argument. The counts are a finite certificate.

Sections 1–4 are Paper proof. The packet counts, the \(q=243\) origins, and the Lambert rows are Finite certificates on their stated ranges. The note does not convert those measurements into a positive lower density of literal hits, nor into \(D^-(\ln2;4)<1\). `OB-12`, infinitely many base-4 zeros of \(\ln2\), is untouched and stays Open. The closing sentence correctly separates author self-review from human peer review.

Cross-provider AI review is not independent human peer review.
