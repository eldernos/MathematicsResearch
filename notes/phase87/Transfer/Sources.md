# Arithmetic inputs for the binary waiting estimate

Checked 22 December 2026 against the [Phase 87 brief](../../../docs/phase87-dispatch.md)
at `fb8d7fbefbe091c517bdfbc01f02783171a3085d`.
The [transfer](README.md) passed [review](../../../reviews/phase87/D-check.md) for the published rows. The denominator refinements below retain their stated conditions.
The checks here concern the exact cited statements, their versions and their
implications. They do not independently establish the external proofs or
reproduce the optimization of the published constants. No source files
were retained. Cross-model review is not independent human peer review.

## Published bounds

Each row uses a journal result as **External input**. The last column is
the open upper endpoint for $\delta$ in the tolerance $2^{-N^\delta}$
using the displayed sufficient $\nu$. All five rows permit $\nu=8$. Each displayed row also permits a working exponent below eight, so its open range includes $\delta=1/3$.
No numerical or algorithmic denominator onset is taken from any of these
five statements. The controls below have computable onsets.

| Number | Published locator | Bound used for the irrationality exponent | Sufficient ν | Open endpoint |
| --- | --- | --- | --- | --- |
| ln 2 | [Marcovecchio, p. 147, Thm. 1.1 (1)](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1) | < 3.57455391 | 3.57455391 | 1 / log₂(3.57455391) |
| ln 3 | [Wu–Wang, p. 264, abstract](https://www.sciencedirect.com/science/article/pii/S0022314X14001218) | ≤ 5.1163051 | 5.116306 | 1 / log₂(5.116306) |
| π | [Zeilberger–Zudilin, pp. 407, 418](https://msp.org/cnt/2020/9-4/moscow-v9-n4-p06-s.pdf#page=13) | ≤ 7.1032053341370017… | 7.103205334138 | 1 / log₂(7.103205334138) |
| π² | [Zudilin, p. 101, abstract](https://link.springer.com/article/10.1007/s40316-014-0016-0) | ≤ 5.095412 for ζ(2) | 5.095413 | 1 / log₂(5.095413) |
| ζ(3) | [Rhin–Viola, pp. 269–270, (1.4)](https://www.impan.pl/shop/en/publication/transaction/download/product/82430#page=2) | < 5.513891 | 5.513891 | 1 / log₂(5.513891) |

### Conventions and slack

Write $\mu(x)$ for the supremum of exponents $a$ for which
$|x-P/Q|<Q^{-a}$ infinitely often in distinct rationals. The inputs
concern irrational real numbers and positive denominators.
If $\mu(x)<\nu$, choose $\mu(x)<a<\nu$. At all sufficiently large
reduced denominators $q$ the error is at least $q^{-a}$, hence greater
than $Q^{-\nu}$ for every multiple $Q$ of $q$ with $Q>1$. At bounded
reduced denominators the minimum distance to $x$ is positive, by
discreteness of each of finitely many grids. This covers arbitrarily
large unreduced multiples. The equivalent least-measure convention
uses a strict eventual bound with arbitrary positive exponent excess.
It does not incur an extra unit of exponent. A bound on $|Qx-P|$
instead of $|x-P/Q|$ would require adding one.

For $x=\pi^2$ choose $5.095412<a<\nu$. Apply the bound for
$\zeta(2)$ at denominator $6Q$, giving

~~~math
|\pi^2-P/Q|=6|\zeta(2)-P/(6Q)|>6^{1-a}Q^{-a}>Q^{-\nu}
~~~

once $6Q$ meets the source onset and $Q^{\nu-a}>6^{a-1}$.
This use of the Basel identity does not identify the two binary orbits.
More generally, for nonzero rational $m/d$ with $d>0$, apply the
estimate for $x$ to $dP/(mQ)$, normalizing the sign. The resulting
factor $|m|^{1-a}/d$ is absorbed in the same way.
For any published non-strict bound $M$ in the table one may first fix
$\delta<1/\log_2 M$, then take $M<\nu<2^{1/\delta}$. The tabulated
values avoid reliance on downward rounding. Merely knowing that $\mu$
is finite gives some power-law range without specifying it.

### Version and clause checks

* R. Marcovecchio, *The Rhin–Viola method for log 2*, Acta Arith.
  139 (2009), [Theorem 1.1 and preceding definition](https://doi.org/10.4064/aa139-2-5).
  The variables $u,v$ are arbitrary integers with $v$ sufficiently
  large for the chosen excess. The [final substitution on p. 181](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=35)
  gives the decimal beginning 3.57455390. The strict published bound
  permits the exact terminating decimal in the table. Theorem 1.2 is a
  different measure involving quadratic approximation. Since
  $3.57455391<4$, $\delta=1/2$ is strictly admissible, giving
  $\theta-2^{-\sqrt N}$ for $\ln 2$ without an unrefereed premise.
  The elementary $\nu=6$ alone falls short of this application.
* Q. Wu and L. Wang, *On the irrationality measure of log 3*,
  [J. Number Theory 142 (2014), 264–273](https://doi.org/10.1016/j.jnt.2014.03.007).
  The publisher's indexed abstract states the precise non-strict
  exponent in the table for the natural logarithm. The full article
  was inaccessible here, so the internal theorem number, proof and
  any finer onset clause remain unverified. There is also a direct
  all-integer statement in I. V. Bondareva, M. Yu. Luchin and
  V. Kh. Salikhov, [*Symmetrized polynomials in a problem of estimating
  of the irrationality measure of number ln 3*](https://www.mathnet.ru/eng/cheb619),
  Chebyshevskii Sb. 19 (2018), 15–25. The Russian PDF, p. 18,
  Theorem 1 and Corollary 1, gives $|h_1\ln2+h_2\ln3+h|>H^{-4.116201}$
  for sufficiently large $H=\max(|h_1|,|h_2|)$ and integral coefficients.
  Set $(h_1,h_2,h)=(0,Q,-P)$ and divide by $Q$. The stated corollary
  $\mu(\ln3)\le5.116201$ would allow $\nu=5.116202$.
  **Caution.** The extracted PDF text on p. 23 shows a positive power in the
  intermediate lower bound, incompatible with rounding the form to
  the nearest integer. A page image was unavailable to rule out a
  transcription error. Lemma 5 on p. 22 has the reciprocal power and
  requires a strict excess over $\lambda/\tau$. The displayed rounded
  values on p. 23 alone do not certify that strict excess at 4.116201.
  Also the change to $(L_1,L_2)=(3Q,2Q)$ costs a constant factor in
  the height. We use the more conservative Wu–Wang row independently
  and leave the finer numerical proof unchecked.
* D. Zeilberger and W. Zudilin, [*The irrationality measure of π is at
  most 7.103205334137…*](https://doi.org/10.2140/moscow.2020.9.407),
  Moscow J. Comb. Number Theory 9 (2020), 407–419.
  The journal PDF defines the least measure on p. 407 for all integers
  and gives the final ratio on p. 418. The introduction of
  [arXiv:1912.06345v2](https://arxiv.org/pdf/1912.06345v2) agrees.
  The [v1 Lemma 2](https://arxiv.org/pdf/1912.06345v1#page=6)
  asserted termwise divisibility of $T(m)$. The authors flag that
  assertion as false on [journal p. 414](https://msp.org/cnt/2020/9-4/moscow-v9-n4-p06-s.pdf#page=9).
  Version 2, p. 6 and journal p. 412 instead assert divisibility for
  the coefficient $A_j$ with $-4n+1\le j\le3n$ when the specified
  prime divides $j$. Only the published result is used.
  The printed title cuts off the decimal, so 7.103205334137 itself
  is unsafe as an upper bound.
* W. Zudilin, *Two hypergeometric tales and a new irrationality
  measure of ζ(2)*, Ann. Math. Québec 38 (2014), 101–117.
  The linked publisher abstract gives 5.095412. In
  [arXiv:1310.1526v3, Theorem 1 and definition, p. 1](https://arxiv.org/pdf/1310.1526v3#page=1)
  the bound begins 5.09541178 and the exponent is the supremum
  convention above. These clauses agree to the outward precision
  used. Journal theorem numbering beyond the accessible abstract
  was not verified. An independent full journal text suffices even
  without this improvement. G. Rhin and C. Viola, [*On a permutation
  group related to ζ(2)*](https://www.math.ru.nl/~zudilin/zw/Rhin-Viola_AA_1996.pdf#page=34),
  Acta Arith. 77 (1996), 23–56, apply Theorem 5.1 on p. 56 to obtain
  $\mu(\zeta(2))<5.441243$. Take $a=5.441243$ and $\nu=5.441244$
  in the scaling argument.
* G. Rhin and C. Viola, *The group structure for ζ(3)*, Acta Arith.
  97 (2001), 269–293. Page 269 quantifies over all integers for
  every positive excess. The [application of Theorem 5.1 on p. 293](https://www.impan.pl/shop/en/publication/transaction/download/product/82430#page=25)
  gives exactly the strict decimal of (1.4). The earlier (1.1)
  concerns $\zeta(2)$.

The checks of the journal records, linked versions and targeted searches
by title and numerical bound for corrections revealed no superseding
erratum to these five clauses. This is a bounded statement check.
Later improvements are distinct from corrections.

## Effective controls

**Paper proof.** For a quadratic irrational $x$ with irreducible
$AX^2+BX+C$ over the integers and conjugate $x'$, the absolute
polynomial value at $P/Q$ is at least $Q^{-2}$. If $|x-P/Q|\le1$,
factor and use $|x'-P/Q|\le1+|x-x'|$. Thus one may use

~~~math
c=\frac1{|A|(1+|x-x'|)},\qquad |x-P/Q|\ge cQ^{-2}.
~~~

Larger errors already suffice. For any rational $\nu>2$ take a
computable integer $Q_0>c^{-1/(\nu-2)}$. This avoids the singular
substitution $\nu=2$ in the geometric sum.

For $e$, put $U_n=n!/(2n+1)!$. The integral

~~~math
I_n=\frac1{n!}\int_0^1 e^t t^n(1-t)^n\,dt=A_n e+B_n
~~~

lies strictly between $U_n$ and $3U_n$ by the beta integral (or
$n$ integrations by parts without the exponential). The coefficients
are integers by integrating the exponential by parts until the
polynomial vanishes. At either endpoint the nonzero derivative
magnitudes are $\binom nj(n+j)!/n!$ for $0\le j\le n$.
Relative to the last magnitude the term $j=n-k$ is at most $1/k!$,
by cancelling $k$ factors. Hence $|A_n|<3(2n)!/n!$.

For $Q\ge1$ choose the least $n$ with $6QU_n<1$. Then
$1\le n\le\lceil\log_2(6Q)\rceil+1$ since $U_n/U_{n-1}=1/(4n+2)$,
and $U_n\ge1/(6Q(4n+2))$. Now $0<QI_n<1/2$, so its distance
from $A_nP+QB_n$ is at least $QI_n$. In particular $A_n\ne0$ and

~~~math
|e-P/Q|\ge I_n/|A_n|>\frac{(2n+1)U_n^2}{3}
\ge\frac1{432(2n+1)Q^2}.
~~~

For rational $\nu>2$ choose an integer $k\ge1$ with
$2^{k(\nu-2)}>432(2k+11)$ and $2^{\nu-2}>1+2/(2k+11)$.
Such $k$ can be found by exact comparisons after clearing the exponent
denominator. Both tests persist for larger $k$ by induction.
For $2^k\le Q<2^{k+1}$ the bound on $n$ gives $2n+1\le2k+11$.
Hence $2^k$ is a computable onset. Neither control requires an
ineffective irrationality theorem.

## Unrefereed inputs

**Conditional.** These rows stand separately. They are not premises of
the published table. We checked the following primary statements and
their ranges, with no appeal to a claimed formalization.

| Version and locator | Exact scope used | Consequence and onset |
| --- | --- | --- |
| J. Liu, K. Jiang and P. Zhang, [*Irrationality exponents of logarithms of positive rational numbers*, arXiv:2610.10192v3](https://arxiv.org/pdf/2610.10192v3#page=2), 5 Nov 2026, Theorem 1 | For every positive rational $r\ne1$ and real $\nu>2$, strictly greater error than $Q^{-\nu}$ for $\ln r$, every integer numerator and every sufficiently large denominator including unreduced representations | $\mu=2$ for $\ln2,\ln3$ separately. The authors explicitly give no effective $Q(r,\nu)$. |
| OpenAI, [*The irrationality exponent of π is 2*, 24 Sep 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf), Theorem 1.1, p. 1 | For every $a>2$, eventual error **at least** $Q^{-a}$ for $\pi$, including unreduced fractions | Take $2<a<\nu$ for strictness. Ineffective. |
| S. Krisman, [*The base-b irrationality exponent of the logarithm of a rational number is one*, Hexagon 2612.00426v1](https://hexagonmath.org/pdf/2612.00426v1#page=2), 4 Dec 2026, Theorem 1.2 | $x=u\ln r+v$ with $u,v$ rational, $u\ne0$, $r$ as above. Every fixed finite prime set $S$, every $\eta>0$, all large $S$-smooth $Q$, all $P$, error $>Q^{-1-\eta}$ | Fixed depths only by direct substitution. Ineffective, p. 2. |
| Y.-K. Yu, [*The base-b irrationality exponent of π is one*, arXiv:2612.06532v1](https://arxiv.org/pdf/2612.06532v1#page=2), Theorem 1.2 | Same smooth-denominator restriction for $\pi$ | Fixed depths by this clause. No computable onset used. |
| S. Krisman, [*Ridout's theorem for logarithms of rational numbers: the denominator form*, Hexagon 2612.00577v1](https://hexagonmath.org/pdf/2612.00577v1#page=2), 6 Dec 2026, Theorem 1.1 | Same $x$, finite prime set $D$, $\eta>0$, all $P$ and all large $Q$, error $>s_D(Q)Q^{-2-\eta}$ even unreduced | $D=\{2\}$ works at all depths. Ineffective, p. 3. |
| Y.-K. Yu, [*Ridout's theorem for π*, arXiv:2612.11441v1](https://arxiv.org/pdf/2612.11441v1#page=3), 7 Dec 2026, Theorem 1.1 | For $\pi$ the same denominator gain with the numerator prime set empty, $P\ne0$, unreduced allowed | $P=0$ is immediate since $\pi>1$. Ineffective, p. 3. |

Here $s_D(Q)$ is the largest divisor supported on $D$.
In either exponent-two row fix $0<\delta<1$ **first**, then choose
$2<\nu<2^{1/\delta}$. Neither $\delta=1$ nor a uniform badly
approximable constant follows. For fixed depth $r$ the smooth rows
can take the prime divisors of $2(2^{2s}-1)$, which cover all earlier
depths by divisibility. But $2^{2^j}+1$ are pairwise coprime since
the product of preceding factors differs from the next by two.
Thus no fixed finite $S$ contains all factors used as $r$ grows.
The last two rows genuinely admit an unrestricted odd cofactor.
The [separate deduction](README.md#what-the-prime-part-of-the-denominator-would-buy)
uses this distinction.

Other numerical preprints checked for comparison are Y. Bai,
[arXiv:2609.11276v2, Theorem 1.1](https://arxiv.org/pdf/2609.11276v2#page=2)
($\mu(\pi)<7.101862832357$), and D. Niedbala Giraudin,
[arXiv:2610.02912v1, Theorem 1 and Corollary 1](https://arxiv.org/pdf/2610.02912v1#page=1)
($\mu(\pi^2)<5.0193784$) and
[arXiv:2609.26980v1, Theorem 1](https://arxiv.org/pdf/2609.26980v1#page=1)
($\mu(\zeta(3))<5.5138800$). Each strict bound would permit its
displayed decimal as $\nu$ by the same convention conversion.
No effective onset is asserted here for those rows.

## The classical comparison

A. Dubickas, [*On the distance from a rational power to the nearest
integer*](https://www.sciencedirect.com/science/article/pii/S0022314X0500168X),
J. Number Theory 117 (2006), 222–239, is the historical source.
The exact integer-base attribution here is via S. Akiyama and H. Kaneko,
[*Multiplicative analogue of Markoff–Lagrange spectrum and Pisot numbers*](https://doi.org/10.1016/j.aim.2020.107547).
The original Dubickas theorem text was unavailable. In
[arXiv:1911.06170v6, p. 3, (1.1)](https://arxiv.org/pdf/1911.06170v6#page=3)
the authors give the limsup lower bound $a^{-1}E(a^{-1})$ for every
irrational multiplier at integer $a\ge2$, with equality attained.
At $a=2$ this is exactly $\theta$.
Their [p. 9, Theorem 3.1](https://arxiv.org/pdf/1911.06170v6#page=9)
lists the positive spectrum through this value. Substituting $X=1/2$
in $E^{(k)}(X)/2$ gives $c_k$ including $c_0=1/3$.
The [v6 revision notice](https://arxiv.org/abs/1911.06170v6) flags
Theorem 2.2, which is not used here. The locators are for v6.
A limsup gives infinitely many hits at any fixed lower level. It
supplies no deadline for an individual prefix with a moving threshold.
No historical priority claim or proof dependency on the spectrum
classification is intended.
