# Phase 97 Package F review

**REVISE · 0 Blocker · 6 Major · 6 Minor**

Reviewed commit `6ee942b2f3e08167b81fc882a491b971998f30c1` at the requested pin. This is an informed, cross-family adversarial review of the supplied argument and code. Cross-model review is not independent human peer review. All line numbers below refer to the pinned files under `notes/phase97/NativeSearch/` unless a dependency is named.

The integral conjugate pairing, the polynomial permutation defeat below one half and the monic two-gap solver survive. The printed choice of exponent violates the advertised sharp output cap. Several claimed barriers go beyond what the arguments establish, including a factorial claim with an integral counterexample.

| Component | Verdict | Reason |
|---|---|---|
| QuadraticTrace | REVISE | The error and scheduling arguments work. Correct the output slope and the norm −1 assertions. |
| TwoGapSolver | ACCEPT WITH MINOR NOTES | Both analytic ranges and all claimed sufficient finite ranges check out. Specify the rounding rule. |
| Barriers | REVISE | Symmetric parity and single-quality bounds survive. The saddle and local-head arguments need revision. |
| Controls-and-Scope | REVISE | Finite controls reproduce. The inference about general search and parts of the cost comparison lack support. |
| Verifier | ACCEPT WITH MINOR NOTES | Exact replay and mutation checks pass. Align the bridge comments and claims of independent coverage with the code. |

## Major findings and resolution tests

**M1 · README.md 88–103, 219–222.** For the stated guard $1/(4N)$, the least $k$ satisfies $(u_1-1)^k\ge 2N\Delta(2A)^{N-1}$. Since $u_k=\varepsilon_1^k+\varepsilon_1^{-k}$, the actual length is

~~~math
\ell(Au_k)=N\log_2(2A)\frac{\log\varepsilon_1}{\log(u_1-1)}+O_x(\log N).
~~~

The ratio exceeds one. At $N=1000$ the specified rule gives $(k,\ell)=(437,1112)$ for √2 and $(1013,1407)$ for φ. Thus some allowed $c_x$ fail eventually. To retain the claimed slope, put $T=2N\Delta(2A)^{N-1}$ and stop at the first $u_k\ge T+1$. Then $\varepsilon_1^k>u_k-1\ge T$ and $u_k<u_1(T+1)$. With fixed data, linear recurrence iteration on increasing bit lengths costs $O_x(N^2)$ before the GF-696 §6 simulation factor $O(\log N)$. Recheck the cap for every fixed slope strictly above $\log_2(2A)$ and distinguish the capped solver in §2.3.

**M2 · README.md 7, 133–145.** Line 137 has the right minus sign. The signed leading term on line 140 needs $(-1)^{s+1}$. Reading from $r=s$ down, successive absolute terms shrink by a binomial ratio times $\beta^{-2}<1$, which proves the two sign bullets for the error. The fractional-part assertions require a small error. For example $\beta=\varphi^3$, $b=4$, $i=1$ gives $\{4\varphi\}\approx0.472136$. Even when both odd clusters shrink, their contributions give lower bounds only. The even observations can also affect both suprema. Specify a growth regime, prove the corresponding lower bounds and remove unconditional convergence language unless the even distribution is controlled. Preserve the certified $L_{23}$ example below.

**M3 · README.md 7, 153–159.** The symmetric integral is valid. For genuinely antisymmetric real-coefficient $g$, the circle values are purely imaginary, so the even constant term has sign $(-1)^s$ and is nonzero. The different symmetry $g(-z^{-1})=g(z)$ permits mixed real and imaginary parts. For example $g=z-z^{-1}+z^4+z^{-4}$ has that symmetry and constant terms zero in powers 1, 2 and 3. In power 2 the two opposite pairs cancel, and no three exponents sum to zero. This finite example does not decide asymptotic density. The cosine observation gives no asymptotic expansion, dominance, control of cancellation among saddles or implication from an exact zero to a cosine zero. Prove the density statement or restrict it to the proved symmetries. Also require odd collapse for the proposed mixture. For $f=1+z+z^{-1}$ even the odd constant terms are positive. A surviving coefficient rules out formal cancellation alone, with no uniform lower bound on distance to an integer.

**M4 · README.md 9, 199–201 and verify.py 603–611.** At $n=7$, $i=2$, $10!\le(7!)^2<11!$. The entire specified intermediate head is $630+70+7=707$. Bertrand's prime need not occur by the cutoff. Even a prime that occurs can cancel in the sum. At $n=11$, $i=2$, the head through $17!$ is $61231500/17$ despite terms with denominator divisible by 13. Moreover the first omitted term $(n!)^i/(M_i+1)!$ is only bounded by one from the stated maximal cutoff. In fact a uniform $O(1/M_2)$ tail would force $R_n=(n!)^2/M_2!$ to stay bounded above and at least one. Since $n\le M_2<2n$, the ratio $R_{n+1}/R_n$ could then stay bounded above and away from zero only if $M_2$ increased by exactly two at each sufficiently large step. That would give $M_2=2n-O(1)$, impossible since $\binom{2n}{n}\ge4^n/(2n+1)$. Including the first omitted term yields an elementary $O(1/M_i)$ tail bound but changes the head. The verifier checks the full fractional part for the eleven inputs from 2 through 12, which cannot establish the rational-head claim. Withdraw the universal assertion or specify a new cutoff, prove the tail and check noncancellation in the complete sum.

**M5 · README.md 9, 202.** For $3^m$, $m=i=2$, the scaled odd head through 4 is $2\cdot3^3+2\cdot3/3=56$. For a single series at large $im$, use a prime in $(im/2,im]$ exceeding the fixed radix and coefficient factors. It then occurs only once. A prime merely above $m$ need not have this property. For Machin, scaling by $239^{im}$ leaves the $5$-series multiplied by that same factor. Truncating both series at $im$ gives no small tail for that component. Give separate cutoffs, account for both coefficients and denominators together and recheck after any lcm scaling. State precisely which termwise divisibility test fails. A nonintegral head alone implies no lower bound on discrepancy or on distance from zero.

**M6 · README.md 11–13, 246, 285–286, 295.** The tested lists give zero surrogate acceptances at one horizon. They do not show that those families eventually die out or that general constructive search requires exponential enumeration. Likewise one failed frozen table tests that table only. Replace the reduction claim with the stopping point of this investigation. Use the prefix-game result only for rules fixed before sampling with its list and information budgets. The explicit arithmetic generators have source information outside that model. Keep general efficient search for the three transcendental controls **Open**.

## Minor findings and resolution tests

**m1 · README.md 3, 35, 74, 88.** State $A\in\mathbb Z_{\ge1}$ explicitly. Literally $A=5/4,B=0,C=-1$ gives $\Delta=5,u_1=3$ and $Au_1=15/4$. Also say the index-dependent bound is largest at the last odd index. It is strict for $i>1$, and the $N-1$ envelope has further slack for odd $N$. Exact computation of the guard cutoff needs an effective guard such as the rational one actually used.

**m2 · README.md 165.** Both $Q_m^i\sqrt2$ and $F_m^i\varphi$ are algebraic integers. Denominators introduced by expanding a quotient of conjugates do not prove nonintegrality. State the exact obstruction for individual paired summands or remove that sentence. The absolute-error obstruction and finite misses stand separately.

**m3 · README.md 181–195.** For $q=1$ the least $n$ is 2 because $4<6\le32$. Apply the same minimality argument to $q=1$, or prove the stronger $1/14$ directly from the factorial series. At $b=2,N=15$ the last comparison $2^{-12}b^{N-4}\ge1/2$ is equality. The preceding strict inequality suffices.

**m4 · README.md 19, 219–223 and verify.py 306–315.** Count blind rejections to the first surrogate hit, which may differ from the first true failure $F$. GF-698 lines 90–96 and 161 give $O(1+H/j+H/q)$ lifts in general, with the shorter estimate justified for the two quadratics. The exponential scan variable there is block index $h$, without a proved worst case $\exp(\Theta(N))$ here. Give $N+1$ bits for the inclusive $2^N$ cap in general, for example $x=\sqrt{15},u_1=8,N=3$. The replay uses linear iteration in $k$. Distinguish the implementations and use the actual base size for any uncapped precision check.

**m5 · README.md 128–129, verify.py 541–562 and expected.txt 46–47.** Line 546 describes flooring on the $p+1$ grid. For √2 the code doubles a $p$-bit floor, whereas for φ it computes the $p+1$ floor. Specify one convention or label the two. The sufficient $7/16$ test cannot detect failure of all-oracle acceptance below its cutoff. Label 44 and 14 sufficient bounds, without a minimality claim. See the independent finite check below.

**m6 · README.md 210–215, 290–293 and verify.py 77–87, 412, 531–562, 585–594, 761–767, 845–864.** The bridge uses integer roots alone. The exhaustive length-eight direct check uses 128-bit references and the selected rows use 2,320 bits. The closed-form Padé check ends at 20, while the Wronskian runs through the recurrence. The mod-four comparisons use midpoints. Narrow the coverage description and check endpoints for the sign windows. The implemented ternary tail denominator uses $3^{2n+1}$, two powers higher than the looser printed bound. Align the displayed stopping estimate with the code.

## Proof checks that survive

**Paper proof · QuadraticTrace, README.md 35–103.** For integral $A$, $Ax$ satisfies $X^2+BX+AC=0$ and $\varepsilon_1$ satisfies $X^2-u_1X+1=0$. More explicitly write $Ax=(-B+\sigma\sqrt\Delta)/2$ and $\varepsilon_1^j=(U_j+V_j\sqrt\Delta)/2$. Both coefficient sequences are integral by the Lucas recurrence starting from $(2,0),(u_1,v_1)$. Then

~~~math
\mathrm{Tr}(\varepsilon_1^j Ax)=\frac{-BU_j+\sigma\Delta V_j}{2}.
~~~

Modulo two, $U_j^2-\Delta V_j^2=4$ gives $U_j\equiv\Delta V_j$ and $\Delta\equiv B^2$. Thus the numerator is even for either parity of $B$, including odd unit coefficients and nonfundamental discriminants. Multiplying this integer by $A^{i-1}\binom ir$ and summing at $j=k(i-2r)$ gives exactly the claimed $M_i$. The remaining terms all have sign $\sigma$ and total binomial weight $2^{i-1}$ at odd $i$. This proves the bound through $i=N-1$ or $N-2$ as appropriate. With $m=\lfloor N/2\rfloor$, the positive case puts at least $m$ samples in $[0,\eta)$. The negative case leaves at most $N-m$ in $[0,1-\eta)$, a deficit of at least $m/N-\eta$. Time zero is unrestricted.

GF-697 §4 lines 85–109 applies to one request per horizon, with empty early lists allowed. Active slots have $s<2t$ for $t=b-1$. The free-rank maps are inverse by counting, and the windows $4j$ and $2t$ need horizons only through the squared bit length of the window. Each target appears by $2t$, each request by its slot, even for repeated bases. Hence $1\le J\le2N2^{\lceil\sqrt N\rceil}$ eventually for each fixed $\epsilon<1/2$ with $\epsilon>0$. Instantaneous star failure implies all four failures with the same base, so $\ln J/N\to0$. A fixed program suffices under a polynomial clock and a sufficiently large linear cap even before M1's repair.

**Paper proof · TwoGapSolver, README.md 107–129.** The next integer trace exceeds $2^N$ by at least one. Subtracting its reciprocal-unit term gives $\varepsilon_1^{k+1}>2^N$. The truncated odd count is at least $(N-r_0)/2$. The explicit tests reduce to $4/N<15/512$ and $7/(2N)<5/128$, valid from 137 and 90. Circular movement at most $1/32$ costs at most $1/16$ by enlarging arcs in each direction. The sorted maxima take the correct endpoints of ties. Thus true $>1/2$ implies acceptance and acceptance implies true $>5/16$. Powers, reduction, sorting and comparisons use polynomial work in unary $N$ for the stated dyadic input. The construction solves the surrogate without claiming true discrepancy above one half.

**Paper proof · Barriers, README.md 153–195.** For symmetric $f$, the even constant term is also the sum of squares of the integer coefficients of $f^s$, at least one. For $h=s(1-s)$, $(h')^2=1-4h$ and $h''=-2$ give line 171. Two integrations by parts yield $I_{n+1}=I_{n-1}-(4n+2)I_n$. The initial determinant is $-2$ at zero and each step reverses sign. Alternating signs of $A_n$ give increasing magnitudes from index one and $|A_n|\le4^n n!$ by induction. For the nearest $p$ one of the two determinants against $(q,p)$ is nonzero, with $qI_r<1/2$. Therefore $\|qe\|>1/(2|A_{n+1}|)$. Minimality gives $4^{n-1}(n-1)!<6q$, whence $n-1\le\ell(q)$ since $4^{\ell(q)+1}>6q$. This proves the stated 192 bound for every $q$, including 1. The product $(\ell+2)(\ell+3)\le16q$ follows at the first bit length and grows by less than two per doubling. Thus $192\cdot16<4096$ suffices. GF-698 line 96 and GF-693 lines 195–212 supply the other bounds. At base two the lower comparison values at horizons 5, 15 and 69 are respectively 1, $1/2$ and 2. All three strict explosion conclusions hold for the absolute-error test.

## Independent finite checks and replay

**Finite certificate.** These checks cover only the tested inputs. I used exact rational coefficient pairs for both roots of $(A,B,C)=(3,1,-1),(2,1,-4),(3,3,-3),(2,2,-2),(5,5,-1)$, $1\le k\le7$ and odd $1\le i\le15$. All 560 expansions agreed, including discriminant 45 and odd half-unit coefficients.

For every $4\le N<137$ on √2 and $4\le N<90$ on φ, I independently generated the last allowed trace and computed discrepancy as the range of $j/N-y_j$ plus $1/N$ on sorted points. Flooring at either $p$ or $p+1$ bits gives exactly the exception lists in expected.txt 46–47. At $p+32$ bits, enclosing the true value with radius $2^{-36}$ gives last true $D_N\le7/16$ at 43 and 13. This confirms the stated sufficient bridges. A stronger finite check uses $z=\lfloor2^{p+32}x\rfloor/2^{p+32}$ and tests

~~~math
D_N(z;b)-2b^{N-1}(2^{-p}+2^{-p-32})>3/8.
~~~

The triangle inequality covers every valid oracle. This passes throughout 18–136 and 13–89 respectively, so the same analytic tails give sufficient all-oracle onsets 18 and 13. At $N=16,b=64079$ a separate 400-bit φ floor with endpoint error below $2^{-160}$ per coordinate puts the two odd classes above 0.940 and below 0.225 respectively. Extreme discrepancy lies between 0.406447 and 0.406448, star between 0.219852 and 0.219853.

Using the source brackets, I checked both continued-fraction endpoints through the first denominator above $2^{48}$ and recomputed the grid statistics by the range formula. The small scan counts and first hits, length-16 control hits, all 316 length-48 control misses and all 10,235 blind misses agree with expected.txt 3–33. The source-specific trace hits, wrong-source rejections, tie, wrap, precision and schedule controls reproduce in the replay. None of these counts is a numerical first-failure theorem.

**Replay and hygiene.** The pinned change contains only the four package files. All matched their Git blobs byte for byte with zero CR bytes and no private, host or local paths. The verifier AST has zero floating or complex literals or constructors, true divisions or assertions. In fresh isolated scratch directories on CPython 3.13.13 I ran `python -I -B notes/phase97/NativeSearch/verify.py` with and without `-O`, each with and without `--check notes/phase97/NativeSearch/expected.txt`. All four exited zero with empty stderr and identical 4,160-byte LF stdout, SHA-256 `b01d80c0816181ad5d7c40a9c46f6c4e13bdda4fbd6ce260fc1ae4dd802b2c77`. In scratch copies only, changing a transcript byte, reducing precision by one, accepting equality, halving the forward window and swapping the trace multipliers each raised the expected ValueError in both modes, ten failures out of ten.

**Scope.** Zero fixed-base verdicts and zero benchmark changes. The paused tracks remain paused. No kernel verification or independent human peer review is claimed.
