# R1-E-Grok review of Euler ternary runs

## Verdict

**Revise.** The boundary-run argument, the two-symbol run theorems, the explicit controls, and the rise of the rounding-up floor to \(305/2\) all hold. The two-anchor description of the ternary pair \((1,13)\) does not. At anchor \(-9\) the note keeps the supplementary factor \((2/w)\) that cancels, retains the empty classes \(k\equiv19\pmod{32}\) and \(k\equiv2,9,10\pmod{13}\), and leaves that exponent class **Open**. The corrected symbol excludes the class for every \(n\ge6\). The positive seeds \((k=2,N=3)\), \((k=4,N=12)\) and \((k=3,n=4)\) stay outside the excluded ranges.

I reviewed the [W1-E note](w1-e-euler-sol.md) and the [standalone verifier](../../scripts/phase55_w1_e_sol.py). W1-E is attributed to OpenAI GPT-6.2-Sol and this review to xAI Grok 4.7. Cross-provider AI review is **not independent human peer review**.

## Major findings

**M1. The anchor \(-9\) sign is the uncancelled factor \((2/w)\).** For \(F_{1,13}(k)=2\cdot3^n\) and \(k>-9\), write \(k+9=2^t\cdot3^v\cdot w\) with \(w\) coprime to \(6\), and set \(G=(-1)^{k+9}F_{1,13}(-9)\). The odd primes dividing \(w\) see \(G\equiv2\cdot3^n\). Direct evaluation gives \(G=-2\cdot3\cdot13\cdot17\cdot409\cdot255209\), with each exponent equal to 1, and the Phase 54 classes that meet \(k\equiv651\pmod{729}\) all have \(t=2\), \(v=1\) and \(w\equiv1\pmod{12}\). Thus \((-1/w)=(3/w)=1\), while \((2/w)\) occurs once on each side and cancels. The necessary condition on both classes modulo 32 is

\[
\chi_{13}(k+9)\,\chi_{17}(k+9)\,\chi_{409}(k+9)\,\chi_{255209}(k+9)=+1.
\]

The factor \(\prod\chi_p(12)\) over those four primes is \(+1\), so the same value is obtained from the characters of \(w\). The displayed \(\eta\) is instead \((2/w)\): it is \(+1\) for \(k\equiv3\pmod{32}\), where \(w\equiv1\pmod8\), and \(-1\) for \(k\equiv19\pmod{32}\), where \(w\equiv5\pmod8\). That is the sign left over when the factor \(2\) in \(G\) is omitted and the factor \(2\) in the target is kept. Anchor 4 is not affected. There \(G=-2^2\cdot13\cdot37\) and \(k-4\equiv7\pmod8\), so \((2/w)=+1\) and the condition \(\chi_{13}(k-4)\chi_{37}(k-4)=-1\) is correct.

The executable checks both values of \(\eta\) and does not decide which one the reciprocity law requires. Its output is right as a pair of conditional counts and wrong as a selection:

- product \(+1\), together with the anchor-4 condition, leaves no residue modulo 13;
- product \(-1\) leaves exactly \(k\equiv2,9,10\pmod{13}\).

Anchor \(-9\) alone, with the corrected product \(+1\), still leaves \(\{3,5,7\}\). Anchor 4 removes those three. The residues retained in the note are the ones that satisfy anchor 4 and fail the corrected anchor \(-9\). For \(n\equiv4\pmod{78093648}\) and \(n\ge6\), no index in the Phase 54 classes survives both anchors. Other exponent classes remain **Open**, because their prime targets were not part of this join.

The seed \(F_{1,13}(3)=162=2\cdot3^4\) is not in the excluded range: \(n=4<6\), and \(k=3\) is smaller than anchor 4, so the anchor-4 symbol is not claimed there. At that seed the stripped denominator is \(w=1\), where both the corrected product and the note's \(\eta\) equal \(+1\).

## What was re-derived

**Boundary runs.** The identity \((1+r)(p'-1/3)-(p-1/3)=2r/3\) is exact for \(p'=(p+r)/(1+r)\). If both absolute errors are at most \(c\), then \(c\ge2r/(3(2+r))\). For \(r>0\) the bound is attained only at \(p-1/3=-c\) and \(p'-1/3=c\), hence only at \(p=(2-r)/(3(2+r))\), and only when that value lies in \([0,1]\), that is for \(r\le2\). For \(r>2\) the same lower bound still holds, and the minimum on \([0,1]\) is the endpoint value \(r/(1+r)-1/3\) at \(p=0\). An integer grid can miss the real equality; the inequality does not need it. I checked the identity, the equality case, and the \(r>2\) minimum on every prefix \(1\le n\le29\), \(0\le H\le79\).

An infinite set of boundary starts is unbounded. By the pigeonhole principle one of the run symbols \(0\) and \(1\) occurs for an unbounded set of \(n\). At each such start at least one of the prefixes of lengths \(n\) and \(n+H\) has absolute frequency error at least \(2(n-2)/(3(3n-2))\), which tends to \(2/9\). Those lengths tend to infinity, so that digit has limsup frequency error at least \(2/9\). This contradicts simple normality. The successor words in the Phase 54 list each contain a \(2\) at position at least \(2n-1\), so the same hypothesis forces \(2\) to recur. Both directions match the quantifiers in §1. Whether infinitely many boundary runs occur remains **Open**, as stated.

**Missing symbols.** For the alphabet \(\{0,1\}\) the signed rosters at deficits \(2\) and \(3\) have no Cantor point on either symbol. Thus zero runs eventually satisfy \(H\le n-4\). One runs have the same cylinder obstruction, and §3 gives the stronger logarithmic bound. The middle congruence is \(2Y=8v-4+8\mathbb Z\) with \(v=\{3^{2n}e\}\). A late \(\{0,1\}\) tail lies in \([0,1/2]\), whose distance to the forced class is at least \(1\), while the precision is smaller than \(1/9\). The denominator in that estimate is the middle denominator \(2\cdot3^n\).

For the alphabet \(\{0,2\}\), odd coordinates put \(2Y\) within \(1/9\) of an odd integer, hence \(v\) within \(1/18\) of \(1/2\). The Cantor set stays at least \(1/6\) away. Late even digits freeze \(A_n\bmod2\), so the even member of \(\{A_n,A_n+1\}\) is a fixed endpoint. With \(q=3^n\) odd, that even numerator is the odd-coordinate case. The other endpoint is not forced by this residue. The logarithmic step uses \(U=2\cdot3^d\) on both denominators. The threshold \(k>4608\cdot3^{2d}\) is the Phase 53 bound \(|Y-P/2|<64U^2/k\) written at that \(U\), since \(128U^2=512\cdot3^{2d}\) and \(512/4608=1/9\). It is eventual, as the note says, and the resulting deficit \(H\le n-\tfrac12\log_3(n/\log n)+O(1)\) has the stated sign. The alphabet \(\{1,2\}\) meets \(7/8=0.\overline{21}_3\), so the middle residue gives no analogous contradiction. The forced sides `2200`, `2020` and `0202` are the expansions that stay inside \(\{0,2\}\); the opposite expansions do not.

**Controls.** On each two-letter alphabet the power-of-two block word has runs of length at most \(2\), and doubling an eventual period would periodize its block indicator. The length-two overlap graph is one strongly connected component. The sparse words with \(n_j=3^j\) have odd alternating gaps, residual defect \(2j\) on the long run, and both scaled errors at least \(n^2/24\) for large \(n\).

**Dyadic floor.** Admissible doubled products are the primitive pairs with \(b\equiv a\pmod8\) on the even branch and \(a+b\equiv0\pmod{64}\) on each odd class modulo \(4\). After magnitude \(289\), the next admissible values are \(+295\), \(-297\), \(+303\), \(-305\) and \(+311\). There are eight branches at \(+295\) (six parity-rows, the two odd rows each splitting into \(k\equiv1,3\pmod4\)), four even branches at \(-297\), and four even branches at \(+303\). Fixed prime columns empty every row that the note closes without a moving anchor, including all four rows of \(+303\) and all four rows of ternary \(+83\). Direct Jacobi evaluation of \((G/w)_J=(2/w)_J^N\), on a positive CRT representative for each root, excludes the five moving rows. The roots are \(9744\); \(6640\); \(389\) and \(1267\); \(2829\) and \(3707\); and \(4508\). The signed anchors are \(-24,-54,-64,768,-64,-104\), as stated, and every tested exponent is even, so the right side is \(+1\). No branch remains. The rounding-up floor is therefore \(305/2\). Off the surviving product-\(287\) classes the unsigned floor is \(305/2\) and the rounding-down floor is \(311/2\). Cancelling \(2^v\) from an even numerator multiplies the error by \(4^v\), so the even-numerator floor is at least \(4\cdot(287/2)=574\).

**Square lift and anchor 9.** The constant term of the square polynomial was recomputed from the reversed factorial sums for the two Padé columns: \(F_{7,-41}(76822)\equiv530305636584944\pmod{p^2}\), and \((F-4096)/p\equiv18811888\pmod p\). The slope \((2^M-1)4096/p\equiv10050265\pmod p\) with \(M=591988320\), and the published linear coefficient \(24852796\) is nonzero. For that linear form the character is \(-1,-1,+1\) at \(i\equiv0,1,2\pmod p\). A nonconstant linear character excludes exactly \((p-1)/2=14094960\) of the \(p=28189921\) lifts. The anchor-9 empty classes modulo \(43\) are exactly the 18 values listed in the note, and only \(k\equiv4\pmod{173}\) meets the seed target, with \(\chi_{173}(4-9)=-1\). The three-sample fit itself was accepted by the replayed verifier. The exclusions apply to the late root \(k\equiv76822\pmod{2p}\), not to the seed \(k=4\).

## Nit

The count “six at \(+295\)” is a count of parity-rows. The odd rows \((5,59)\) and \((59,5)\) each have one root in each class modulo \(4\). All eight branches fail the direct symbol test, so the floor does not depend on reading the six as a branch count.

## Evidence labels

The new run, cylinder, and floor arguments are **Paper proof** or **Paper proof** with a **Finite certificate**, and the moving-symbol steps that quote reciprocity are **External input**. The inherited Padé sign and determinant are correctly marked as kernel input rather than as new kernel proofs. No benchmark status is changed. The run and floor bounds are explicitly eventual. The occurrence of infinitely many boundary runs, a two-symbol tail for \(e\), and an unbounded solution of the surviving product-\(287\) equation remain **Open**. Nothing here has been given an independent human referee's endorsement.

## Verification Replay Receipt

**Finite certificate.** Both reviewed files were read from the working tree. Script SHA-256 **e562dfa2c2476dde6c81ec1f8a5df4c9cd5543a021f6a2cfd20cebef108ca99c**, matching the note. An independent walk of 7,165 AST nodes found no float or complex literal or constructor, no true division, and no assertion.

On Windows 11 AMD64, CPython 3.13.13, from the repository root:

~~~text
python -I -B scripts/phase55_w1_e_sol.py       exit 0   stderr 0 bytes
python -I -B -O scripts/phase55_w1_e_sol.py    exit 0   stderr 0 bytes
~~~

The two stdout buffers were byte-identical. The Windows text pipe wrote CRLF, so the raw buffer had 477 bytes. Replacing each CRLF by LF recovered the published 470-byte payload, SHA-256 **4eb8b2d9f8061f459894dd86b3b5856e2e059b3944f485d4099f0351397fb2e5**. Empty stderr has SHA-256 **e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855**.

The separate audit recomputed the frequency grid, the four-digit cylinders and two-symbol filters, the three-branch roster through magnitude 311, the fixed-column empties, the moving symbols by direct Jacobi symbols, the ternary root modulo 729, both anchor joins, the anchor-9 classes, and the square-lift constant term and slope. It used its own recurrence, factorial sums, and Jacobi routine.
