# R2-Ex-E review of W2-Ex-E (Euler ternary runs) — Grok

**Reviewer:** R2-Ex-E-Grok (xAI Grok 4.7), cross-provider adversarial review of the OpenAI Astra exchange.
**Audited:** [w2-ex-e-exchange-astra.md](w2-ex-e-exchange-astra.md) and [scripts/phase55_w2_ex_e_astra.py](../../scripts/phase55_w2_ex_e_astra.py).
**Branch:** `research/phase-55-classical-recurrence-and-discrepancy` at `9407400e45ae9e3b33778b608d69cd4a0f5775ef`. The two audited files are untracked. That commit is the base receipt named in the note.
**Provenance disclaimer:** This is a cross-provider AI review. It is not independent human peer review, and it does not change any evidence label or benchmark status.

## Verdict

**Accept.**

The two-sided sieve, the elimination of its three integral roots, the middle closure at anchor 3, and the dyadic floor transfer all recompute. The discrepancy coefficient \(1/6\) and the \(2/9\) frequency constant are the ones proved. No Critical, Major, or Minor defect.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nits

**N1.** In the Wave III signature, the left index interval is \(n-9\le j<n\). With `wordAt` zero-based, that is fractional positions \(n-8\) through \(n\). The proved small-cut window is positions \(n-8\) through \(n-1\). Position \(n\) is the predecessor \(v\), so it cannot satisfy the third-symbol condition. The existence statement is therefore the same statement. The right interval \(2n-2\le j<2n+2\) is positions \(2n-1\) through \(2n+2\), which matches the note.

## Replay

Local replay on Windows, CPython 3.13.13, from the repository root:

```text
python -I -B scripts/phase55_w2_ex_e_astra.py
python -I -B -O scripts/phase55_w2_ex_e_astra.py
```

Both processes exited 0. Stderr was empty. Stdout was 420 bytes, LF-only ASCII, and byte-identical across the two modes. The source is 14,516 bytes and LF-only.

- Script SHA-256 `9c8df05e6dda9f162509fb02844c9c8b3eee5c7260a2e549b2a45c2b23df2339`
- Stdout SHA-256 `e56d5a772e1bb29d64bcc3561478b32ecf843bce0c33380ec5d3aed0c1199ce4`
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

These are the digests printed in the note. An independent AST walk of the same source found no `assert`, no true division, no power operator, no float or complex literal, and no two-argument `pow`. The four `pow` calls are modular. The single f-string interpolates integers.

The same row counts, the same three depth-36 leaves, the same fixed-column survivors, and the same Jacobi sign were recomputed by a separate recurrence, a separate truncated denominator sum, and a separate prime-image sieve.

## Two-sided sieve

Cut after \(n-d\) digits of a run of symbol \(u\), with predecessor \(v\). The normalized target is \(F(k)=c\,3^n\) with \(c\in\{1,2,4\}\), and the signed limit is the integer \(P=\sigma ab\). Endpoint rows keep \(P\equiv1\pmod4\) or \(8\mid P\). Middle rows keep \(P\equiv3\pmod8\). Every such limit has tail residue \(j/S\) with \(S=2\) or \(S=8\), so the finite list of alphabet-legal tails is the full compact constraint.

For \(d=12\) the six alphabets \((u,v)\), in the order \((0,1),(0,2),(1,0),(1,2),(2,0),(2,1)\), contribute

\[
19350+18312+0+21512+18312+19052=96538
\]

rows. For \(d=2\) the same order contributes \(6+4+0+12+4+8=34\) rows. The pair \((1,0)\) is empty at both depths: the middle condition forces the tail \(7/8=0.\overline{21}_3\), whose digit \(2\) lies outside \(\{0,1\}\).

A direct numerator-and-denominator scan of all \(2\cdot3^9\) indices reproduces the depth-9 lift on every one of the 34 rows, including the empty root sets. At depth 36 exactly three classes remain, each with \(g=1\) and coefficient \(2\):

| Alphabet | \(P\) | Row \((a,b)\), parity | Integral root | Class |
| --- | --- | --- | --- | --- |
| \((0,1)\) | \(+1\) | \((1,-1)\), even | \(r=1\), \(F=D_k-D_{k-1}\) | \(k\equiv1\pmod{3^{36}}\) |
| \((0,1)\) | \(+1\) | \((1,1)\), odd | \(r=0\), \(F=D_k+D_{k-1}\) | \(k\equiv0\pmod{3^{36}}\) |
| \((2,1)\) | \(-7\) | \((1,-7)\), odd | \(r=2\), \(F=D_k-7D_{k-1}\) | \(k\equiv2\pmod{3^{36}}\) |

Each surviving index has the opposite parity from its integral root. The 3-adic identities still close the classes. For \(k\equiv1\pmod3\),

\[
v_3(D_k-D_{k-1})=v_3(k^2-1)=v_3(k-1),
\]

because \(v_3(k+1)=0\). For every positive \(k\), \(v_3(D_k+D_{k-1})=v_3(k)\). Both are the kernel valuations. For the third row, \(R_2=7\) and the cross determinant at anchor \(2\) has \(v_3(X_2)=v_3(k-2)\) with unit cofactor, including odd steps \(k-2\). Thus \(v_3(F(k))=v_3(k-r)\) on each leaf. The target \(c\,3^n\) has \(c\in\{1,2,4\}\), so \(3^n\mid(k-r)\). The denominator lower bound \(D_k\ge2^{k-1}\) and \(D_k\le4q\) give \(k=O(n)\), hence \(0<k-r<3^n\) for every sufficiently late index. All three leaves die.

If a run of this length began at an earlier actual start \(m+1\le n+1\), its residual length is at most \(m-13-(n-m)\). Since \(m\le n\), that residual is at most \(n-13\). Irrationality kills every fixed initial run. The cap \(H\le n-13\) follows on every eventual two-symbol alphabet.

The same congruence, read at one late start, puts the third symbol in positions \(n-35,\ldots,n-1\) or \(2n-11,\ldots,2n+2\). The width-36 suffix is positions \(n-35\) through \(n\), and position \(n\) is already \(v\). The right word has length \(d+2=14\) and begins at position \(2n-d+1\). The distance identity \(|t-t_*|=|2Y-P|/(S\,3^d)\) turns \(|2Y-P|<1/9\) into a strict cylinder separation of \(1/(S\,3^{d+2})\), for both \(S=2\) and \(S=8\). The depth-9 cut is the same argument with windows \(n-8,\ldots,n-1\) and \(2n-1,\ldots,2n+2\).

On an infinite sequence of such runs the fixed symbol satisfies

\[
\max\bigl(|f_n-1/3|,|f_{n+h}-1/3|\bigr)\ge\frac{2h}{3(2n+h)}.
\]

For \(h=n-12\) the right side tends to \(2/9\). The real witness \(f=1/9\), \(f'=5/9\) at \(h=n\) meets \(2/9\), so the constant is sharp for real prefix frequencies. Recurrence of all three digits, and existence of infinitely many such runs for \(e\), stay open. That split is correctly labeled.

## Middle floor and anchor 3

The inherited open middle products through magnitude 37 are \(-29,+35,-37\). The Phase 54 open leaves are exactly even \((1,-35)\), odd \((1,35)\), and odd \((5,7)\) at \(+35\), and odd \((37,-1)\) at \(-37\). At \(-29\) the only open leaf is even \((1,29)\).

The fixed columns at primes \(5\le p<2000\) with exponent period \(24480\) empty all four primitive rows of each of \(+29,+37,+61,+73\) and of middle \(+83\). At \(-29\) they empty \((1,-29)\), \((29,-1)\), and \((29,1)\), and leave even \((1,29)\) on \(n\equiv2,12242\pmod{24480}\). Both classes are even, and \(4\cdot3^n\equiv36\pmod{32}\) and \(\pmod{137}\).

For that row, \(F(2)=36\) and \(F(3)=274\). Every even solution of \(F(k)\equiv36\) has \(k\not\equiv0\pmod3\), \(k\equiv0\) or \(2\pmod8\), and \(k\equiv2\pmod{137}\). Thus \(w=k-3\) is positive, coprime to 6, congruent to \(5\) or \(7\pmod8\), and congruent to \(-1\pmod{137}\). Signed interpolation gives \(F(k)\equiv-274\pmod w\). Then

\[
\left(\frac{-274}{w}\right)=\left(\frac{-2}{w}\right)\left(\frac{w}{137}\right)=-1,
\]

while \(4\cdot3^n\) is a square coprime to \(w\). The supplementary character \((-2/w)\) is \(-1\) on both admissible classes modulo 8. Reciprocity contributes no sign because \(137\equiv1\pmod4\). Direct evaluation at the positive CRT points \(w=821\) and \(w=1095\) returns the symbol \(-1\). The seed \((k,n)=(2,2)\) lies outside \(k>3\). Quadratic reciprocity is correctly marked **External input**. After this closure the middle unsigned and rounding-down floors are \(35/2\), and the rounding-up floor is \(37/2\). The endpoint floors stay \(13/2\) and \(19/2\). The pair \((1,13)\) remains open, with the inherited count \(307{,}122\) of \(9{,}761{,}706\) classes, and the repaired exclusion \(n\equiv4\pmod{78093648}\) for \(n\ge6\).

## Dyadic floors

Admissible odd-numerator rows satisfy \(b\equiv a\pmod8\) on even indices and \(b\equiv-a\pmod{64}\) on odd indices, hence \(P\equiv-1\pmod8\). The ordered primitive counts at

\[
(-305,+311,-313,+319,-321,+327,+335,+343)
\]

are \((4,2,2,6,6,4,4,2)\). The odd-prime sieve below \(1200\), with exponent period \(110880\), empties every row except even \((3,107)\) at \(-321\), whose only surviving class is \(N\equiv7\pmod{110880}\). The seed \(F_{3,107}(2)=128=2^7\) lies in that class. Scanning every odd index covers both classes modulo 4.

From magnitude 289 onward the admissible values are the negatives \(289,297,305,313,321,329,\ldots\) and the positives \(295,303,311,319,327,335,343,351,\ldots\). The cover through 289 and the Wave I exclusions of \(+295,-297,+303\) remove everything below 305. This exchange removes \(305,311,313,319,327,335,343\), and removes \(-321\) off \(N\equiv7\). Therefore:

- the unrestricted rounding-up floor is \(321/2\), while the global unsigned and rounding-down floors remain \(287/2\) on the open branch \((7,-41)\);
- off \((7,-41)\), the unsigned floor is \(321/2\) and the rounding-down floor is \(351/2\);
- off that branch and off \(N\equiv7\), the next negative magnitude is at least 329.

The classes \(N\equiv12\) and \(N\equiv7\pmod{110880}\) are distinct, so excluding \((7,-41)\) does not exclude \(-321\). An even numerator scales the signed error by \(4^v\) with \(v\ge1\), which gives an unsigned floor of at least \(574\) and a rounding-up floor of at least \(642\). The square-lift count \(14{,}094{,}960\) of \(28{,}189{,}921\), the anchor-9 modulus \(188716089073105440\), and the \(968{,}735\) surviving classes in the two visited slices match the Hail receipt. Neither \((7,-41)\) nor \((3,107)\) is claimed to have an unbounded solution sequence.

## Discrepancy and the log-log count

The six mixed doubled cylinders meet the stated distances: leaving 1 costs at least \(1/9\), and leaving 0 or 2 costs at least \(2/9\). Runs of the symbol 1 are isolated, so the number of departures from 1 is at most \(\lceil T/2\rceil\). The resulting weight is exactly \((3T-1)/18\), and it is tight for odd \(T\). The Phase 54 cap \(H\le n\) makes successive actual-start indices at most double, so \(T\ge\log_2 N-O(1)\). Since \(3/18=1/6\),

\[
1-D_N(e;3)\ge\frac{\log_2 N}{6N}-O(1/N).
\]

The implied constant is ineffective, because the run cap is eventual. The note treats the bound as a rate that tends to zero and does not claim a positive limiting gap.

For the missing-0 shadow, \(1024\cdot3^{2d+L}\le k\) places the next \(L\) digits on \(2121\ldots\) inside the safe radius \(3^{-L}/16\), which is half the distance from \(7/8\) to the cylinder boundary. Along that neighborhood \(\|2x\|\ge1/8\). The displayed return inequality \(2(n-H)+B_n\ge\log_3(n/\log n)-O(1)\) follows from \(k\gg n/\log n\) when the pure deficit is smaller than \(\tfrac12\log_3 n\). A uniform pure-run deficit on the missing-0 alphabet remains open, as stated.

The count of actual starts with \(d\le(1-\eta)\log_3\log n\), natural inner logarithm, is \(O_\eta((\log X)^{1-\eta}(1+\log\log X))\). Each primitive row and residue class modulo 3 contributes at most one start above \(C\log X\), because the ratio isometry would otherwise force \(3^n\) to divide two indices of size \(O(X)\). Below that cutoff the long runs are geometrically spaced by \(3/2\), hence \(O(\log\log X)\) many. The total is \(o(\log X)\).

The cofactor identity \(Y'=h^2 Y\) and the two translate identities are exact before any limit, and the verifier checks them on a finite grid. They feed the inherited wildcard disjunction; they do not choose the translate \(e\) itself.

## Evidence labels

**Paper proof**, **Finite certificate**, **External input**, and **Open** are used at the statements they belong to. The fixed cut and the prime-image covers are finite certificates. The passage from those covers to run caps, floors, and the discrepancy rate is a paper proof, with ineffective thresholds. Reciprocity is the external input, and it is confined to the moving-anchor steps. The Wave III text is an open formalization target: 34 rows, depth 9, and the existing Padé estimates. The note states that these deductions are self-reviewed and that cross-model review is not independent human peer review. This review is the same kind of check.
