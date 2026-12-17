# Phase 63 Wave II review · R2-Ex-Ln2Pi-BD-Grok

**Verdict: Accept.**

Reviewer: Grok 4.7 (xAI), cross-provider skeptical audit of the Sol note and its standalone verifier. Cross-provider AI review is internal review, not independent human peer review.

Audited files, and no others:

- `notes/phase63/w2-ex-ln2-pi-bd-sol.md`
- `scripts/phase63_w2_ex_ln2_pi_bd_sol.py`

The replay below was repeated on this machine under Windows x64 CPython 3.13.13. The note's Hail Linux receipt was not re-executed in this review.

## Replay receipt

```
python -I -B scripts/phase63_w2_ex_ln2_pi_bd_sol.py
python -I -B -O scripts/phase63_w2_ex_ln2_pi_bd_sol.py
```

Both processes exited 0, wrote nothing to stderr, and produced byte-identical LF stdout. The stdout text reproduces the note's table: exception counts and moments for \(q=81\) and \(q=729\), the two \(\pi\) blocks, guarded rows 146, 202 and 250 on even indices, 385 denominators, 139 update slots, 311 unadjusted rejections, six odd even-row quotients and zero guarded hex-1 rows after row 80.

| Artifact | Bytes | CR bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase63/w2-ex-ln2-pi-bd-sol.md` | 24,660 | 0 | `ff413599e86731213c253b9bf8f438643ad4c714186aa90deaeedba94da7a293` |
| `scripts/phase63_w2_ex_ln2_pi_bd_sol.py` | 24,613 | 0 | `03bfbd51e69964b43b151fa5263e39099fc077aac5d92c4f94f6a724689d8c74` |
| Stdout, each mode | 886 | 0 | `33b9fd77fdc4df8421f8e94643e00e1bc28c56bd4882d331583bb791025d895e` |
| Stderr, each mode | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The verifier hash and the stdout hash agree with the note. An independent `ast` walk of the verifier source found no `ast.Div`, no `ast.Assert`, no float or complex constant, no `eval`, `exec` or `__import__`, and no power with a negative or non-constant exponent. The fourteen negative source fixtures are rejected by that same criterion, and the three active failures are the two runtime negative exponents together with a forced `require` failure.

## Absolute reconstruction and crossings

Formula (1) is the standard strict lattice recovery. If \(H=(\alpha+Lk)/E\) and \(0<T-H<\gamma\le L/E\), then

\[
k<(ET-\alpha)/L<k+1,
\]

so the displayed floor returns \(H\). The same identity is the affine lattice \(a+(L/E)\mathbb Z\). Two lattice points at least \(L/E\) apart cannot both lie in an interval of length \(\gamma\). Formula (2) is the triangle bound on \(b^nx'-b^nx\); a cofinal sequence with the right-hand side tending to zero forces \(x'=x\).

Half-up rounding was checked on a grid of heads and tails with \(0<\tau<1/2\): the absolute rounding and the head rounding differ by \(\chi\in\{0,1\}\), and \(\chi=1\) exactly when the scaled value meets or passes the head's next half-integer. A crossing is a fractional part \(1/2+v\) with \(0\le v<\beta_n\). For even \(b\) and \(b^j\beta_n\le1/2\), the later fractional part is \(b^jv<1/2\), so those rows are not crossings. With \(\beta_n\le C(n+1)^{-s}\), crossings in \([\sqrt N,N]\) are separated by \(\Theta(\log N)\) rows, and the initial segment contributes at most \(\lceil\sqrt N\rceil\) rows, so the count through \(N\) is \(O(N/\log N)\). The logarithm packet pair is the same estimate with length \(O(q)\).

The increment identity \(g_n=d_n+\chi_n-b\chi_{n-1}\) is immediate from \(m_n=r_n+\chi_n\). The second line of (3) is \(b(e_{n-1}-h/(b-1))=(g_n-h)+(e_n-h/(b-1))\). For \(|h|<(b-1)/2\) the last parenthesis lies in \((-1,1)\), so its sign agrees with \(g_n-h\) whenever \(g_n\ne h\), and both sides of the absolute-value identity are zero when \(g_n=h\). On a \(1/1000\) grid of realizable rounding errors in bases 4 and 16, every mode inside that range kept the sign. Realizable base-4 increments lie in \(\{-2,-1,0,1,2\}\), so for \(h\in\{-1,0,1\}\) one has \(1\le|g-h|\le3\) on exceptions and therefore \(C_q\le\min_h\sum|g-h|\le3C_q\). The correction on an edge set is at most \(X_++bX_-\) in absolute value, and the number of decisions it can change is at most \(X_++X_-\). Because \(b\) is even, the parity of \(g_n\) differs from the parity of \(d_n\) only through \(\chi_n\). Formula (4) is the even-row case of that parity change: each \(\chi_n=1\) contributes \(-2(-1)^{r_n}\).

The guard \(Fa\le(C-J)\bmod pF\le Fc\) is the residue of \(FH_n\). If \(0<G_n<\gamma_n<p-c\), a negative \(C-J\) wraps to a representative strictly above \(Fc\), so the unwrapped comparison gives the same Boolean value. The companion-only test \(a+\gamma_n\le C/F\le c\) is sufficient for the closed guard. Both tests are what `mixed_guard` checks.

Setting the gap equal to the lattice step \(L/E\) produces the next index, so the strict inequality in (1) is required. The verifier's `recover` uses that strict clearance, and the logarithm and \(\pi\) caps sit strictly below the corresponding steps: \(2^{\mathrm{bitlength}(E)}>E\) gives the logarithm cap, and \(P_n\le8n+5\) gives \(16/P_n>\beta_n\).

For \(\ln2\), the Taylor tail after \(M\) terms lies in \((0,2^{-M}/(M+1))\), and for odd \(J\ge M\ge1\) the atanh tail is smaller than the Taylor lower bound, so \(0<A_J-T_M^{\rm Tay}<2^{-M}/(M+1)\). The displayed companion therefore satisfies \(T^*-Y=2^i(A_J-T_M)\). The note's threshold \(M\ge i+\mathrm{bitlength}(E_i)+4\) makes this gap strictly smaller than \(1/[16(M+1)E_i]\). The verifier uses one further bit. The odd affine reduction is multiplication by the modular inverse of the odd part modulo \(2^u\), which is the power \(2^{u-1}-1\) used in the code. Integer Taylor and atanh grids with the stated floor budgets enclosed the series on every tested cutoff, including powers of two through \(2^{47}\).

## Degree-16 minorant

When \(q\) is odd, the integer points of \(B_q=[(q+1)/2,(3q-1)/2]\) are exactly \(q\) consecutive base-4 indices, which is the packet shape used by the verifier. For \(q\ge27\), every tail in the packet is \(<1/(q+2)\le1/29<3/64\). Thus \(\theta\in[25/64,29/64]\) forces the absolute fractional part into \((25/64,1/2)\), the next base-4 digit is 1, the outgoing half-up increment equals 2, and the next row stays off the crossing window because its fractional part lies in \((9/16,1)\) while \(\beta<1/16\). The value 2 lies outside \(\{0,1,-1\}\). Replacing the slack \(3/64\) by equality puts the absolute value on \(1/2\) and yields digit 2, so the strict tail bound is the correct endpoint.

The product (5) has the sign of \(110\cos u-108\). Off the open arc, \(|u|\ge\pi/16\). The degree-4 Taylor upper bound is decreasing on \([0,1]\), and \(157/50<\pi\) gives \(157/800<\pi/16\), so

\[
\cos(\pi/16)<1-\frac{t^2}{2}+\frac{t^4}{24}\Big|_{t=157/800}<\frac{54}{55}.
\]

An independent Machin enclosure confirms \(157/50<\pi<4\). The resulting margin \(54/55-f(157/800)\) is the positive fraction \(109584214789/108134400000000\). On \(|\theta-c|\le1/64\) one has \(|u|\le\pi/32<\pi/2\), every summand has positive real part, and \(1-(\pi/32)^2/2>127/128>54/55\), so the prefactor is positive there. The same comparison with threshold \(2497/2500\) gives the degree-64 sign pattern on the arc of length \(1/64\) centered at \(5/64\), which is the image of the guard \([9/8,11/8]\).

Expanding the product in the cosine basis reproduces \(b_k=55(R_{|k-1|}+R_{k+1})-108R_k\) coefficient by coefficient, and likewise the degree-64 weights with \(1250\) and \(2497\). Every coefficient is positive. The recorded sums are

\[
(4896,\ 663408,\ 5486784),\qquad(1629056,\ 3140151872,\ 100811302592),
\]

and the peaks are \(1331712\) and \(6281932800\). Positivity of the coefficients puts the maximum at the center, so \(M/K\le1\) on the arc and \(M\le0\) off the open arc. Direct evaluation gives a negative value at both endpoints and at a sample point outside each arc. The sixteen grid points \(25/64+j/16\) meet the arc only at its endpoints. A trigonometric polynomial of degree at most 15 has grid mean equal to its constant term, and a continuous minorant of the open arc is nonpositive at those endpoints, so a positive-mean minorant has degree at least 16. The same counting gives degree 64 for an open arc of length \(1/64\).

The integer cosine used by `value_bound`, compared with the Maclaurin series at unit \(2^{80}\) over a grid of angles through \(\pi\), has total error less than \(3.5\) units and term error less than \(1.72\) units. Both sit under the note's budgets of \(4096\) and \(32\). The remainder claim \(4^{130}/130!<2^{-224}\) holds. With the certificate's own Machin lower bound, accurate to less than one unit in \(2^{224}\), the returned score interval contained the independently computed trigonometric value at fifteen phases for each minorant, including the centers, both endpoints, and points outside the arcs. The printed score brackets are therefore enclosures. A negative total on rows 193–384 with two even guards is compatible with (6), because the polynomial also takes negative values off the arc; the verifier's inequality is the upper score against \(K\) times the hit count.

Formula (6) remains conditional, as labeled. Oriented coefficients can cancel, the passage from head phases to absolute or companion phases costs the stated derivative bound, and a positive lower bound for the directed sum is an extra hypothesis. The note does not treat that hypothesis as proved.

## Fixed comparison series for \(\pi\)

The closed form \(c_j=(120j^2+151j+47)/[(2j+1)(4j+3)(8j+1)(8j+5)]\) agrees with the four-term BBP coefficient for every tested index, including \(j=0\) and powers of ten through \(10^7\). The denominator is odd. The slack polynomial for

\[
\frac{15}{64j^2}-c_j-\frac{1}{32j^3}
\]

has positive second derivative and positive value at \(j=1\), hence is positive for every real \(j\ge1\). The same argument gives \(c_j>120/(2457j^2)\). The cubic gap tends to about \(5.56/(32j^3)\), so the constant \(1/32\) survives a several-fold enlargement. The first omitted term alone then yields \(1/[512(n+1)^2]<\tau_n<\beta_n-2\varepsilon_n\) for every \(n\ge0\), which is the tail room used to absorb the mesh error \(\varepsilon_n\).

Each prime in the given set is \(1\bmod8\), so \(2^{(p-1)/2}\equiv1\) and \(p-1\) divides \(p^k-1\). Thus \(16^{(w-1)/8}\equiv1\bmod p\). An independent accumulation of the prefix residues \(s_r16^{-(t-r)/8}/t\) produced 1,112 nonempty prefixes and no zero. For every row \(n\le120\) and every one of the ten primes with \(w_p(n)>1\), that prefix equals the full head scaled by \(w\) and reduced modulo \(p\). The excluded update residue \(-s\cdot16^{m-1}\cdot(G_m/w)\) is exactly the unique residue that makes the modified numerator vanish modulo \(p\). Inside a block shorter than the pole gap, the prefix changes at most once, so each prime excludes at most two classes. The union bound \(2\sum\lceil32/p\rceil=22\) leaves at least ten integers in every window of 32. For \(64\le m<4096\) every local power is at least 89 and the block length is at most 3, while \((89-7)/8>3\). From 4096 onward the scan through \(10^6\), the pure powers of 16, and the comparison \(w>(8m+1)/401\) found no block that reaches the next pole.

The raw numerator change is a multiple of \(16E_n/G_n\). Powers outside the ten primes are unchanged because \(G_n\) is supported on those primes, and the ten primes themselves remain units in the numerator whenever they divide \(E_n\). Reduced denominators and the raw residue modulo 16 are therefore preserved at every row. The omitted factor is at most \((8n+1)^{10}\).

The mesh error for an integer within 16 of the target is at most \(16^{n-m+2}/G_m\). On \(64\le m\le8000\), and at the later powers of 16 that were checked, the least ratio of \(\varepsilon_n\) to that error is

\[
\frac{434845748230749215711809}{15686354436358144}>2.7\times10^7,
\]

attained at \(m=613\). Enlarging the window radius by 1, or moving either endpoint of the 32-integer interval, stays inside this factor. The coefficient perturbation is then smaller than \(120/(2457n^2)<c_n\), so every modified coefficient stays positive. The model (10) satisfies \(0<\pi-x<2\cdot16^{-80}\), which is stronger than the row-63 requirement. For \(n>80\) the fractional part is a subsum of \(\sum_{j\ge1}16^{-j}=1/15\). Earlier square terms have been multiplied by a positive power of 16, hence are even, so the nearest-integer parity is odd exactly at \(n=k^2+1\). Those even positions through row 384 are 82, 122, 170, 226, 290 and 362, six values, and the same count is \(O(\sqrt N)\). The head lies strictly within \(1/8\) of that integer, so it misses \([9/8,11/8]\). Identity (9) tends to infinity for \(x<\pi\) and the unadjusted clearance \(0<T_n-H'_n<\beta_n\) fails for every row after 80; the verifier records 311 failures in all, 304 of them on rows 81 through 384.

The stronger modulus \(16E_n/P_n\) forces an eventually constant unscaled shift, with denominator supported on 2 and 3, once the tail bounds are imposed. That is a separation from a moving mesh with literal forward coefficients, and the note leaves the stronger shifts unresolved.

## Overlap, labels, and citations

If \(U+V\ge3q\), then \(\max(U/q,V/(3q))\ge\lceil9q/4\rceil/(3q)\). Equality is achieved by the three-packet 0-1 pattern in the note, and \(\lceil9q/4\rceil=(9q+3)//4\). The verifier checks the resulting numerator identity for \(q=27\) and \(q=81\). Any 0-1 coloring of the even hexadecimal places, with odd places equal to 0, has fractional part at most \(1/15<1/2\), so the half-up parity equals the prescribed digit. The count of shared vertices and the factor \(3q-1\) on the logarithm side are used as cited from B2; the arithmetic consequence above was rederived here.

The B2 denominator comparison preserves the B1 poles at \(2\) and \(3\) because the correction orders are at most \(M\) and \(J\), while the literal orders are \(M+b\) and \(J+c\) with \(b,c\ge1\). A correction supported away from a prime \(p\ge5\) does not change the residue of a positive-power peak test. The specific residue \(1/6\) is the cited B1 value.

The opening **Open** paragraph, and the two **Open** paragraphs in §4, keep the cofinal lower bounds for literal \(C_q(\ln2)\) and for \(\min(O(N),V(N))(\pi)\) unresolved. Section 3 shows that every implication using only the projected denominators, the mod-\(16E_n/G_n\) data, and the positive tail bounds is compatible with a zero limiting share and with eventually no guarded hex-1 rows. The directed test (6) is labeled **Conditional**. The BBP and Machin identities are labeled **External input**. The Taylor and atanh series are derived in the note by integrating the geometric series. Krisman does not occur in either audited file.

## Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit.** In `minorants`, the check that \((d-1)/(2d)<1/2\) is true for every integer \(d\ge1\), and the check that \(k\bmod d\ne0\) for \(1\le k<d\) is true for every integer \(d>1\). The arc sign, the positive Fourier coefficients, and the degree count are established independently of those two lines.

## Verdict

Accept. The lattice correction, the degree-16 minorant, the fixed \(\pi\) series, and the finite replay agree with an independent rederivation, including after the endpoint, rounding-boundary, and tail-bound perturbations above. The literal cofinal bounds stay open, and the external series are labeled as such.
