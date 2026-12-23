# Phase 89 J1 · Prior art: Champernowne discrepancy and sparse backgrounds

Review date: 23 December 2026. Reviewed texts: [Champernowne.md](../../notes/phase89/Persistence/Champernowne.md) and [Backgrounds.md](../../notes/phase89/Sparse/Backgrounds.md). This is an AI literature review, not independent human peer review. No article is reproduced.

## Subsequent disposition

The original verdict below describes the reviewed pin. The [later proof](../../notes/phase89/Persistence/Profile.md) and [recheck](CH-final.md) settle the binary maximum. The 1975 primary scan and the earlier GF-564 partial profile are compared in that proof. See also [Yu and Olsen](../../notes/phase89/Sparse/Backgrounds.md#earlier-oscillation-results) for a closer oscillation comparison.

## Verdict

| Item | Assessment |
|---|---|
| Binary Champernowne normality and discrepancy order 1/log *N* | **Known.** No novelty. |
| Initialized contraction and cutoff-dependent bound (equations (1)–(3)) | Not located in the sources read. An explicit, weak-constant refinement; modest tentative novelty. |
| liminf along width ends (*w*−1)·*D*(*T<sub>w</sub>*) ≥ 2/3 | **Paper proof** sketched below, from counts already in the repository. Not located. |
| limsup *D<sub>N</sub>*·log<sub>2</sub> *N* = 2/3 | **Open** here. Supported by a heuristic formula and finite measurements. Not located in the literature searched. Do not claim it. |
| All invariant laws as limits of one computable orbit | The existence statement has close classical and computable precedents. No novelty on its own. |
| Those laws together with one uniform approximation exclusion | Not located. The only candidate-worthy part of Backgrounds.md; novelty remains tentative. |

A negative search does not establish priority.

## 1. Champernowne discrepancy: primary statements

- **J. Schiffer**, *Discrepancy of normal numbers*, Acta Arith. 47 (1986), 175–186, received 5 June 1985, [DOI](https://doi.org/10.4064/aa-47-2-175-186). Read from the journal scan. Theorem 1 gives *O*(1/log *N*) for concatenations of polynomial values, up to bounded corrections. Theorem 3 gives a lower bound *K*/log *N* for **all** *N* when the polynomial is linear. Both are stated in base 10. No value or limit of *D<sub>N</sub>*·log *N* is stated.
- **V. Becher and N. Graus**, *The discrepancy of the Champernowne constant*, [arXiv:2407.13114v1](https://arxiv.org/abs/2407.13114), 18 July 2024; [Amer. Math. Monthly 133 (2026), 152–170](https://doi.org/10.1080/00029890.2025.2583887), online 23 January 2026. In the [author copy](https://www-2.dc.uba.ar/staff/becher/papers/champ.pdf), Theorems 9 and 10 are two-sided bounds of order 1/log *N* for all large *N* in base 10 (with *K*<sub>2</sub> = 1/1032). Remark 12 asserts the adaptation to every base *b* ≥ 2 with base-dependent constants; the binary proof is not written out. The paper gives an elementary proof of an established order, not a sharp constant. The theorem numbers were checked in the author copy, not in the publisher's version.
- **Y. Nakai and I. Shiokawa**, [Acta Arith. 62 (1992), 271–284](https://doi.org/10.4064/aa-62-3-271-284): a related class of concatenations. Bibliographic record only; not read.
- **I. Shiokawa and S. Uchiyama**, *On some properties of the dyadic Champernowne numbers*, [Acta Math. Acad. Sci. Hungar. 26 (1975), 9–27](https://doi.org/10.1007/BF01895945). **Full text not obtained.** A [2020 J. Number Theory paper](https://dspace.library.uu.nl/bitstream/handle/1874/410402/1_s2.0_S0022314X19303890_main.pdf?isAllowed=y&sequence=1) uses it for a reordering extension of binary normality. This is the largest unresolved prior-art risk for any binary frequency asymptotic or periodic-function formula. Read it before any claim of an exact constant.
- **A. Belshaw and P. Borwein**, [*Champernowne's number, strong normality, and the X chromosome*](http://www.cecm.sfu.ca/~pborwein/PAPERS/P236.pdf) (author copy; publication date not checked): the binary excess of ones defeats a law-of-the-iterated-logarithm criterion. No discrepancy constant.

Consequence for Champernowne.md: its existing attribution is accurate. Schiffer (1986) should be cited beside Becher–Graus, since Schiffer's order theorems are earlier. The leading coefficient in its arithmetic budget is λ<sub>2</sub>/*r* = 3/*r*, well above the 2/3 scale discussed next, so no sharpness should be suggested.

## 2. The candidate constant 2/3

Let *T<sub>w</sub>* be the number of digits through all integers of binary width *w*, so *T<sub>w</sub>* = (*w*−1)2<sup>*w*</sup>+1. Let τ(*a*) be the Takagi function, the sum over *j* ≥ 0 of 2<sup>−*j*</sup> times the distance from 2<sup>*j*</sup>*a* to the nearest integer.

**Lower bound (Paper proof, short deduction, not separately reviewed).** For a word *v* of length *k* with *u* ones, Champernowne.md counts exactly 2<sup>*r*−*k*</sup>(*u*+(*r*−*k*)/2) starts in each stage *r* ≥ *k*. The expected number is 2<sup>*r*−*k*</sup>·*r*/2. Summing the difference over *r* ≤ *w* gives a centered count 2<sup>*w*+1−*k*</sup>(*u*−*k*/2)+*O<sub>k</sub>*(1). Hence (*w*−1) times the signed discrepancy of the cylinder of *v* tends to 2<sup>1−*k*</sup>(*u*−*k*/2). Take [0, *a*) with *a* the binary number 0.1010…10 of 2*m* digits. It splits into the cylinders (10)<sup>*j*</sup>0, *j* < *m*, contributing −4<sup>−*j*</sup>/2 each, for a total −(2/3)(1−4<sup>−*m*</sup>). Let *m* grow after *w*. Therefore

~~~math
 \liminf_{w\to\infty}\,(w-1)\,D_{T_w}\ge\frac23,
 \qquad
 \limsup_{N\to\infty} D_N\log_2 N\ge\frac23 .
~~~

At fixed dyadic *a* the same limit is −τ(*a*), and the maximum of τ is 2/3. This maximum is Kahane's 1959 theorem, restated as Theorem 3.1 in [Allaart–Kawamura's survey](https://arxiv.org/abs/1110.1691) (arXiv 2011; [Real Anal. Exchange 37](https://doi.org/10.14321/realanalexch.37.1.0001)).

**Not proved.** Equality at *N* = *T<sub>w</sub>* needs a bound uniform over all interval depths. The limsup over all *N* also needs the partial stages. A heuristic column-by-column formula for *N* = *T<sub>w</sub>*+⌊*x*2<sup>*w*</sup>⌋(*w*+1) was derived during this review and maximized numerically over a dyadic grid in *x* and the endpoint. Its maximum normalized oscillation was 0.66663 at the stage ends *x* = 0, 1, and smaller inside the stage. The derivation has no error bound.

**Finite measurements only.** Direct sorting of the actual orbit points (double precision, 50 lookahead bits) gave:

| *w* | (*w*−1)·*D*(*T<sub>w</sub>*) | *D*(*N*)·log<sub>2</sub> *N* at *N* = *T<sub>w</sub>* |
|---:|---:|---:|
| 12 | 0.672 | 0.945 |
| 16 | 0.667 | 0.886 |
| 19 | 0.667 | 0.858 |

The second normalization converges slowly because log<sub>2</sub> *N* = *w*+log<sub>2</sub>(*w*−1)+*o*(1). The scripts were session scratch files and are not committed, so these numbers are not a finite certificate. A liminf of *D<sub>N</sub>*·log *N* over all *N* was not determined.

**Smallest repair to reach a theorem:** a uniform upper estimate for every interval at width ends, then the partial-stage formula with an explicit error term.

### Neighbouring results that must not be conflated

- Binary digit sums have exact Takagi-function formulas: J. R. Trollope, [Math. Mag. 41 (1968), 21–25](https://doi.org/10.1080/0025570X.1968.11975826); H. Delange, Enseign. Math. (1975), known here through the survey's §8. The mechanism above is therefore classical in spirit.
- For the base-2 **van der Corput** sequence, Béjian–Faure (1977), as restated in Theorem A of [L. Spiegelhofer, arXiv:1710.01560](https://arxiv.org/abs/1710.01560) (4 October 2017), give limsup *N D<sub>N</sub>*/log<sub>2</sub> *N* = 1/3. Spiegelhofer's own exact formula concerns the summatory function of that sequence's discrepancy. None of this is about the Champernowne orbit.

## 3. Normality with approximation restrictions

- **Y. Bugeaud**, *Nombres de Liouville et nombres normaux*, [C. R. Acad. Sci. Paris 335 (2002), 117–120](https://doi.org/10.1016/S1631-073X(02)02456-1), in French: Theorem 1 gives Liouville numbers normal in no base; Theorem 2 gives normal Liouville numbers.
- **V. Becher, P. A. Heiber, T. A. Slaman**, [Math. Comp. 84 (2015), 2939–2952](https://doi.org/10.1090/mcom/2964): a computable absolutely normal Liouville number. Bibliographic record and secondary summaries only.
- **V. Becher, Y. Bugeaud, T. A. Slaman**, [arXiv:1410.1017](https://arxiv.org/abs/1410.1017) (4 October 2014; [Proc. AMS 144](https://doi.org/10.1090/proc/12841)): characterizes the irrationality exponents of computable numbers.
- **M. Amou**, [J. Number Theory 37 (1991), 231–241](https://doi.org/10.1016/S0022-314X(05)80039-3). Secondary sources give irrationality exponent *b* for the base-*b* Champernowne number, hence 2 in base 2. The primary theorem was not checked.

So normality coexisting with strong or weak rational approximation is well established. Backgrounds.md must not be presented as the first normal or non-normal example with an approximation restriction. Its exclusion is also **narrower than an irrationality-exponent bound**: it controls only denominators built from 2<sup>*v*</sup> and a multiplier *D* with *v* ≥ 1024*d*(1+log<sub>2</sub> *D*). What may distinguish it is one explicit constant and onset shared by every periodic-shell background, including a normal one and every matched sparse companion.

## 4. Empirical measures and maximal oscillation

- **K. Sigmund**, *On dynamical systems with the specification property*, [Trans. AMS 190 (1974), 285–299](https://doi.org/10.1090/S0002-9947-1974-0352411-X): generic points for invariant measures and for closed connected sets of limit measures. The full shift has specification, so a point whose limit set is every invariant law exists classically.
- **K. Gelfert and D. Kwietniak**, [arXiv:1404.0456](https://arxiv.org/abs/1404.0456) (2 April 2014), main theorem item (11): points of maximal oscillation are residual under the stated hypotheses. It records Sigmund's earlier work.
- **J. Avigad**, *Inverting the Furstenberg correspondence*, [arXiv:1101.0575](https://arxiv.org/abs/1101.0575) (3 January 2011; [DCDS 32 (2012), 3421–3431](https://doi.org/10.3934/dcds.2012.32.3421)): every computable shift-invariant measure, ergodic or not, has a computable generic point.
- **L. Olsen**, *Extremely non-normal numbers*, [Math. Proc. Cambridge Philos. Soc. 137 (2004), 43–53](https://doi.org/10.1017/S0305004104007601), and Pfister–Sullivan, [ETDS 27 (2007), 929–956](https://doi.org/10.1017/S0143385706000824): further context on large sets with prescribed or maximal oscillation. Bibliographic records only; not read.

A diagonal computable schedule of periodic words is a standard route to a point with every invariant law. The additions to state are polynomial query cost, the common normal prefixes, the discrepancy limit set [0,1] on the same orbit, and above all simultaneity with the approximation exclusion. The first three were not searched as independent theorems and should not headline a claim.

## Coverage and limits

Public web search, arXiv, Crossref, journal and author copies, mostly English, with Bugeaud's French note. No MathSciNet or zbMATH query and no German or Russian search. Items marked as bibliographic record or secondary summary do not authenticate theorem statements. Shiokawa–Uchiyama (1975) and Nakai–Shiokawa remain to be read.
