# D review · binary visits for unchanged constants

**Claim and verdict.** For a real $x$ with eventual strict error
$|x-P/Q|>Q^{-\nu}$ for all integer numerators and positive denominators,
$\nu>2$, D bounds every quiet interval at every binary level after a
single onset. **Proved as written** for this transfer, including its
two counts and moving deadline. I would clear the five separate
$\nu=8$ applications as **Paper proof** using published **External input**.
There is a direct published statement for each. Below I distinguish
the clauses I could check in full text from publisher abstracts. The
unrefereed improvements remain **Conditional**. The two files alone
leave the dispatch's resonant case and Lean request outstanding.

Independent adversarial review on 22 December 2026 at base
`01cc8df8de21d4720a3079207994dd3e83a45946`. I read the common instructions,
A1 and D in [the dispatch](../../docs/phase87-dispatch.md), the integrated
[A proof](../../notes/phase87/Visits/README.md) at
`3ee49e17f5baa278b6f06e9b11ccb0a32801e646`, and
`notes/phase87/Transfer/{README.md,Sources.md}` by `git show` at
`c26a1f50a193af510efe1d42bb4fe74058605077`. The A files agree with base,
and the D files agree with `61c1f961` by path-limited Git diffs.
This review is independent of the builder but was given the proposed
claims. Cross-model review is not independent human peer review.

## Internal argument

The dependencies are finite descent → rational centre for each run →
arithmetic lower bound → deadline → disjoint windows. The classical
spectrum and the finite program are checks only. No external input is
needed for the implication from the stated arithmetic hypothesis.

* **Passed, descent.** With $u=2^i$, $b=2^u$, the height identity has
  base $2a_b-1=d_b$ and step multiplier $d_b(b^2-1)=(b-1)^2$.
  Thus $h_2(r)=2c_r$. For $k>0$, $\ell=b(1-h_b(k))=a_b-d_bh_{b^2}(k-1)$.
  The strict return satisfies $\ell<w_0<1/2$, so its coordinate is
  strictly right. On $(\ell,a_b]$ the first image is at least $a_b$,
  and when the second exists it lies again in $(\ell,a_b]$.
  Substituting $b-b^2\min(w,1-w)$ gives the stated transformed map.
  Retaining the return itself makes every subsequent left charge zero.
  A midpoint cannot have a successor, and at $k=0$ every right sample
  is terminal. Allowing equality breaks the descent at the fixed
  height $a_b$, as $x=1/3$, $r=0$ illustrates.
* **Passed, chronological indices.** In a run of $m\ge1$ samples the
  displacement from its branch centre expands $m-1$ times. Undoing all
  affine changes contracts it. Restoring the sign, half and dyadic
  scale gives error at most $2^{-v-1-u(m-1)}$. A common denominator is
  $Q=2^{v+1}(2^{2u}-1)$, since the successive factors $2^{2^j}+1$
  telescope. Even if the centre reduces drastically, $Q\ge2^p$
  throughout, so $p_* = \lceil\log_2 Q_0\rceil$ works independently of
  $r$. Comparing logarithms gives $v+um<\nu v+(3\nu+1)u$ even using
  D's weaker error. For $m=0,1$ this follows directly. An exhausted
  string ends at most $u-1$ places before $t$, so $t+1\le v+um$.
  At descent $v+um$ is exactly the next start. This includes an empty
  initial run, left-only termination, an isolated return and an odd gap.
* **Passed, constants.** For $D=3\nu+1$, after the initial left charge
  and $j$ right charges the upper envelope is
  $v_j=\nu^{j+1}(p+C_\nu)-D2^j/(\nu-2)$, since
  $C_\nu=D/\nu+D/[\nu(\nu-2)]$. Thus $C_6=95/24$,
  $C_8=175/48$. Taking $j=r+1$ proves D. A's terminal singleton
  improves this to $t+1\le v_r+2^r<\nu^{r+1}(p+C_\nu)$ even at $r=0$.
  Use this in the headline or cross-link A. D's larger factor remains
  valid for every calculation below. Relative to [CC-76](../../notes/phase86/Logarithm/Moving.md)
  the elementary open upper endpoint doubles from $\log_{36}2$ to
  $\log_6 2$. The two counting orders are unchanged.
* **Passed, windows.** With $z=2^{-s}\le1/2$, $1/(1+z)-(1-z)=z^2/(1+z)>0$,
  and the remaining tail costs at most $z^2/(1-z^2)$. The prefactor
  $P_r/4\le1/4$ gives $0<\theta-c_r<2^{-2s}$. The least dyadic
  $s\ge1+\log_2(1/\epsilon)$ ensures loss below $\epsilon^2/4$.
  Freeze it for the prefix. If $R=\nu^{r+2}$, every full half-open
  window $[p,Lp)$ with $p\ge p_0$ and $L=\lceil2R\rceil$ has
  $Lp\ge R(p+C_\nu)$, contradicting strict avoidance. Taking the floor
  discards the partial window. This yields $\Omega(\log N)$ for fixed
  $r$, $\Omega_A(\log N/\log\log N)$ for $\epsilon=N^{-A}$, and at
  least one hit for $\epsilon=2^{-N^\delta}$ if
  $0<\delta<1/\log_2\nu$. For $y_n\in[1/3,1/2]$ the triple distance is
  exactly $3y_n-1$, including both endpoints. At $r=3$ this gives
  $106/257$ and $61/257$. Overshoots count. No matched starts between
  constants or truncated series are needed.

**Finite certificate only.** I ran the embedded JS with Node 24.5.0
and obtained 5636. An independent enumeration using the two distances
to the sides of the retained interval gives 4266, 1280, 90, **0** for
slopes 2, 4, 16, 256. The last slope requires $q\ge257$ since
$1/(b+1)\le\min(w,1-w)<1/b$. Add $(q,a)=(257,1),(257,256)$
there for both endpoints and $(513,2),(513,511)$ for interior points.
No effect on the proof. Replay in Node, counting representations.

~~~js
for (const b of [2,4,16,256]) {
  let count = 0
  for (let q=1; q<=160; q++) for (let a=0; a<=q; a++) {
    const h = Math.min(a,q-a)
    if ((b+1)*h < q || b*h >= q) continue
    const left = (b+1)*a-q, right = b*q-(b+1)*a
    if (b*q-(b+1)*(b*q-b*b*h) !== b*b*Math.min(left,right)) throw Error()
    if (2*a<q && right<=left) throw Error()
    count++
  }
  console.log(b,count)
}
~~~

## Published inputs and endpoints

I checked the primary statements and their application, without
reproducing the optimizations in the cited proofs. No source copies
were retained. Searches by title, author and numerical bound for
corrections and the version records disclosed the specific changes
below. I found no further correction to a used clause in those checks.

For irrational $x$, a strict upper bound $\mu(x)<M$ permits the
eventual strict test at $M$. Take an intermediate exponent and use
the definition on reduced fractions. For bounded reduced denominators
take the positive minimum distance to their finitely many grids.
For large ones $q\mid Q$ gives $q^{-a}\ge Q^{-a}$. The least-measure
convention with every positive excess is equivalent. Only a bound for
$|Qx-P|$ requires adding one. Scaling by $m/d\ne0$ gives the factor
$|m|^{1-a}/d$ at exponent $a$ by testing $dP/(mQ)$ with normalized sign.
It disappears with any fixed positive excess.

**Endpoint clarification.** D's “No equality case follows” applies to
a single supplied $\nu$. If $\mu(x)<M$ is known, choose
$\max(2,\mu(x))<\nu<M$. This proves **also**
$\delta=1/\log_2 M$. With only $\mu(x)\le M$, one gets every smaller
positive $\delta$ by choosing $M<\nu<2^{1/\delta}$. Thus all five
admit $\delta=1/3$, and even the common
$\delta=1/\log_2(7.103205334138)$. The individual sufficient decimals
in D all have strict slack too. Relabel the table column “cutoff for
this fixed ν” and separate the inclusive corollary. No effective
onset for those five rows is being extracted from the journal clauses.

| Number | Primary clause checked and decision |
| --- | --- |
| ln 2 | [Marcovecchio, Acta Arith. 139 (2009)](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1), p. 147, definition and Theorem 1.1(1), final estimate p. 181. All integers, arbitrary positive excess, $\mu<3.57455391$. This covers $\delta=1/2$. A's elementary alternative stays separate. |
| ln 3 | [Wu–Wang, JNT 142 (2014)](https://www.sciencedirect.com/science/article/pii/S0022314X14001218), indexed publisher abstract, $\mu\le5.1163051$. Full Elsevier text and internal convention unverified. Direct additional journal clause and proof check below. Use $5.116306$ for the Wu–Wang application. |
| π | [Zeilberger–Zudilin, Moscow J. Comb. Number Theory 9 (2020)](https://msp.org/cnt/2020/9-4/moscow-v9-n4-p06-s.pdf#page=13), pp. 407, 418. All integers with positive excess. The ratio starts $7.1032053341370017275\ldots$, strictly below $7.103205334138$. The printed title's truncation is too low. [v1](https://arxiv.org/pdf/1912.06345v1#page=6) Lemma 2 wrongly claimed termwise divisibility, explicitly disavowed on p. 414. [v2](https://arxiv.org/pdf/1912.06345v2#page=6) and p. 412 use $A_j$ for $-4n+1\le j\le3n$ when the designated prime divides $j$. |
| π² | [Rhin–Viola, Acta Arith. 77 (1996)](https://www.math.ru.nl/~zudilin/zw/Rhin-Viola_AA_1996.pdf#page=34), pp. 23, 25, 56, definition and numerical application of Theorem 5.1, $\mu(\zeta(2))<5.441243$. Test $P/(6Q)$ at $a=5.441243$ and multiply by six. The resulting $6^{1-a}Q^{-a}$ exceeds $Q^{-\nu}$ once $Q^{\nu-a}>6^{a-1}$, e.g. $\nu=5.441244$ or 8. For the sharper row [Zudilin, Ann. Math. Québec 38 (2014)](https://link.springer.com/article/10.1007/s40316-014-0016-0) gives $5.095412$ in the journal abstract. [v3](https://arxiv.org/pdf/1310.1526v3#page=1), Theorem 1 and definition, gives $5.09541178\ldots$ in the supremum convention. Use $5.095413$. Journal proof numbering unverified. |
| ζ(3) | [Rhin–Viola, Acta Arith. 97 (2001)](https://www.impan.pl/shop/en/publication/transaction/download/product/82430#page=25), pp. 269–270 and 293, definition, (1.4) and application of Theorem 5.1. All integers with arbitrary excess, $\mu<5.513891$. |

### Direct ln 3 check

[Bondareva–Luchin–Salikhov, Chebyshevskii Sb. 19:1 (2018), 15–25](https://www.mathnet.ru/eng/cheb619),
Russian text p. 18, Theorem 1 and Corollary 1, directly give the
linear-form bound with exponent $4.116201$ and $\mu(\ln3)\le5.116201$.
Substituting $(0,Q,-P)$ and dividing by $Q$ costs exactly one power.
The theorem statement alone more than suffices for 8. I agree with
D's caution about using the last decimals as proof-checked. The p. 23
text extraction shows $H^\mu$ where p. 22 Lemma 5 requires
$H^{-\mu}$. I could not resolve the glyph from an image. Even treating
the sign as a typo, the rounded rates do not certify the strict
comparison. In the original coordinates $(3Q,2Q)$ the reciprocal bound
would carry $3^{-\mu}$ as well. I would cite p. 18 explicitly and
avoid depending on that optimization.

**Optional implementation for a proof-level fallback.** This is a
separate reviewer suggestion, outside the audited candidate and due
for independent checking before incorporation. It uses only the
published integral and integer coefficients on pp. 20–22, equations
(7)–(12), Lemmas 3–4. It avoids the final sign, the comparison of two
nearly equal decay rates and the saddle estimate.

Take $n$ through multiples of $2\cdot10^6$ in (9). All eight powers
are even. With $C_n=70\cdot2^{0.490716n}\operatorname{lcm}(1,\ldots,n)$,
Lemma 4 gives
$E_n=C_n(3\omega_1+2\omega_2)=r_n\ln3-h_n>0$,
$r_n=C_na_1,h_n\in\mathbb Z$, since
$(4/3)^3(9/8)^2=3$. The valuation sums in Lemma 3 from (7) and (8)
for primes $7,5,3,2$ are respectively $2,2,1,3.509284$ before
subtracting denominator and derivative costs. The normalizing factor
has $C_n^{1/n}\to e\,2^{0.490716}<4$ by the prime number theorem.

Write $t=(x-35)^2$ and $G=\prod_{j=1}^8|P_j|^{\alpha_j}/|x(70-x)|$
with the paper's polynomials and weights. On $35\le x\le42$ the
first three factors before weighting are $|t-49|,|t-25|,t$.
After raising any below 1 to 1 their product is below 8100.
Indeed the original product is at most $49\cdot25^2/4$ on $[0,25]$
and $49\cdot24^2/4$ on $[25,49]$, and if one was raised the product is
at most $49^2$. Each weight is below $1/2$. The other five moduli
are below $2^{19}$ with weight sum $0.003444<1/256$.
By bounding above by the maximum and below on a neighborhood of
a maximizer in the positive integrals,
$E_n^{1/n}\to\kappa=e\,2^{0.490716}\max G$ on this interval, with
$0<\kappa<4\cdot90\cdot1.06/1176<1/3$.
On the complex circle $|x|=15$ the first three moduli are at most
2550 and the others below $2^{30}$ by substitution. The residue at
zero in (11) is $a_1$, so the circle estimate yields

~~~math
\limsup |r_n|^{1/n}\le 4\cdot2550^{3/2}\cdot1.09/825<700.
~~~

Here $2^{19/256}<1.06$ and $2^{30/256}<1.09$ by integer powers.
Take the first positive allowed $n$ with $QE_n<1/2$. It tends to
infinity and the preceding allowed index differs by a fixed step.
The two inequalities at these indices give
$\log Q/n\to\log(1/\kappa)$. The distance from $QE_n$ to
$r_nP-Qh_n$ is at least $QE_n$, forcing $r_n\ne0$ and
$|\ln3-P/Q|\ge E_n/|r_n|$. Thus the limiting upper exponent is
at most $1+\log(700)/\log(1/\kappa)<7$ since $700<3^6$.
This would suffice for the conservative row without the fine decimal.

## Controls and remaining dispatch items

**Passed, Paper proof.** The quadratic factorization works for any
irreducible integer quadratic with leading coefficient $A\ne0$,
also for unreduced inputs. Its $c=1/(|A|(1+|x-x'|))$ is effective.
For $e$, the beta integral gives $U_n<I_n<3U_n$. The ratio of the
$(n-k)$th derivative magnitude in D's indexing to the last one is
$\binom nk(2n-k)!/(2n)!\le1/k!$. The least $n$ with $6QU_n<1$
obeys $U_n\ge1/[6Q(4n+2)]$, including $Q=1$ where $n=2$.
Since $0<QI_n<1/2$, its distance to the integer $A_nP+QB_n$
is at least $QI_n$, so $A_n\ne0$. Dividing by $Q|A_n|$ gives
the stated strict bound with denominator $432(2n+1)Q^2$.
On $2^k\le Q<2^{k+1}$ one has $n\le k+5$.
The ratio test persists as the right side decreases. For example
$\nu=5/2$, $k=32$ works since $65536>432\cdot75$ and
$2>(77/75)^2$. Thus $Q_0=2^{32}$, $p_*=32$, $C_\nu=51/5$
are explicit choices. Both controls give every fixed $0<\delta<1$
by first choosing rational $2<\nu<2^{1/\delta}$. This proves no
uniform $c/Q^2$ for $e$.

**Not addressed in these two files.** Check for a companion contribution
before closing D. The requested resonant bound does not follow by
putting 2 in $C_\nu$. Suggested implementation, to audit separately:
for $0<c\le1$ and error at least $c/Q^2$, use
$B=7+\log_2(1/c)$, giving $v+um<2v+Bu$ by the same comparison.
From $v_0=2p+B$, $v_{i+1}=2v_i+B2^i$ get
$v_r=2^r(2p+B+rB/2)$. A's singleton adds at most $2^r$.
For $\sqrt2$ take $c=1/4$, $B=9$, $p=0$. For $N\ge4096$ the
least dyadic $s\ge1+N/(128\log_2N)$ satisfies $r\le\log_2N$ and
$s(10+4.5r)<N$ by $s<2(1+N/(128\log_2 N))$ and decreasing
$(\log_2N)/N$. This targets $2^{-N/(128\log_2 N)}$.
A natural Lean target is the division-free identity
$2v_r=2^r(4p+2B+rB)$ by induction. No **Kernel-verified** or
**Lean-supported paper proof** label follows from the reviewed files.
I ran no Lean build or project verification suite.

## Conditional inputs and faster counts

I checked each pinned primary statement. The arXiv histories, Hexagon
records and linked repository version provide no refereed replacement
in this check. Keep each application **Conditional**, with its own
external-source link and provisional status under the
[registry rules](../../docs/registry/SCHEMA.md#external-sources).
A cited formalization has not been replayed here.

* [Liu–Jiang–Zhang v3](https://arxiv.org/pdf/2610.10192v3#page=2),
  Theorem 1, every positive rational other than 1 and every exponent
  above 2, strict, all representations, ineffective. November 5 is
  the v3 submission date. The PDF title page still says October 7.
  [OpenAI, September 24, Theorem 1.1](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf)
  gives $\ge$ for π, unreduced allowed, ineffective. Take an intermediate
  exponent for strictness. These two inputs separately allow every
  fixed $\delta<1$ in the positive range. Neither yields the resonant
  hypothesis.
* [Krisman 2612.00426v1](https://hexagonmath.org/pdf/2612.00426v1#page=2)
  and [Yu 2612.06532v1](https://arxiv.org/pdf/2612.06532v1#page=2),
  both Theorem 1.2, give strict exponent $1+\eta$ for all large
  denominators supported on a fixed finite prime set, for rational
  affine logarithms as specified in D and for π respectively. For
  fixed $r$ the prime divisors of $2(2^{2s}-1)$ suffice. The pairwise
  coprime Fermat factors preclude a single such set for growing depth.
* [Krisman 2612.00577v1](https://hexagonmath.org/pdf/2612.00577v1#page=2),
  Theorem 1.1, and [Yu 2612.11441v1](https://arxiv.org/pdf/2612.11441v1#page=3),
  Theorem 1.1, allow arbitrary odd cofactors and unreduced fractions.
  Set the denominator prime set to $\{2\}$ and Yu's numerator set to
  the empty set. His $P\ne0$ exception is harmless for π. Both
  thresholds are ineffective. The stronger conclusions below use only
  the respective denominator theorem.
* The comparison decimals also agree with [Bai v2, Theorem 1.1](https://arxiv.org/pdf/2609.11276v2#page=2)
  for π and Niedbala Giraudin [v1, Theorem 1 and Corollary 1](https://arxiv.org/pdf/2610.02912v1#page=1)
  for π² and [v1, Theorem 1](https://arxiv.org/pdf/2609.26980v1#page=1)
  for ζ(3). Each bound is strict at D's terminating decimal. No
  comparison preprint is needed for a published row.

**Passed conditionally.** With $\lambda=1+\eta\in(1,2)$,
$\log_2 Q<v+1+2u$ and $v_2(Q)=v+1$ give next time below
$\lambda v+\lambda+(5+2\eta)u<\lambda v+9u$.
The initial charge contributes $9\lambda^{r+1}$ and the right charges
$9s\sum_{j=0}^r(\lambda/2)^j$. For $\eta=1/2$ the latter is below
$36s$. With $s<2(1+N/128)$ this is below $72+9N/16$ and the remaining
terms are $O_x(N^{\log_2(3/2)})=o(N)$ for fixed late $p$.
Thus $2^{-N/128}$ works. There is no assertion at $2^{-N}$.

For polynomial tolerance choose the **least** integer start above both
bounds in D. The additive charges are at most $\lambda^{r+2}p$ there,
so $L=\lceil2\lambda^{r+2}\rceil$ suffices. Since $s\asymp_A\log N$,
$\log p=O(\log\log N)$ and
$\log L=(\log_2\lambda)\log\log N+O(1)$. The floor costs at most one.
The same count of actual threshold hits has normalized liminf at least
$1/\log_2\lambda$ for every fixed $\eta$, hence diverges after taking
the liminf first. For fixed $r$, given any positive integer $K$,
choose $1<\lambda^{r+2}<2^{1/K}$. Split each late dyadic interval
at $\lfloor 2^{j+i/K}\rfloor$ for $0\le i\le K$. Strict slack absorbs
rounding and the constant charge. Each half-open piece contributes a
distinct start, giving superlogarithmic growth. This last use needs
only the smooth clause, consistent with [CC-77](../../notes/phase86/Logarithm/Literal.md).

## Scope and sharpness

[Akiyama–Kaneko v6](https://arxiv.org/pdf/1911.06170v6#page=3),
p. 3 (1.1) and p. 9 Theorem 3.1, give $E(1/2)/2=\theta$ and
$E^{(k)}(1/2)/2=c_k$, including $k=0$. I checked their attribution
to Dubickas, without obtaining his full text. The [v6 notice](https://arxiv.org/abs/1911.06170v6)
concerns Theorem 2.2. The limsup supplies no moving deadline.

For [GF-28](../../notes/phase22/classical-targets-and-recon.md),
[Shallit's author copy](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf#page=7),
Theorems 8–9, can safely be used at $u=4$ since the binary sum equals
$1/2+B(4,\infty)$ and a rational translation preserves bad
approximability by clearing denominators. D's independent truncation
proof also passes, with $4q\le Q<(4q)^2$ and residual at least
$1/(2qQ)>1/(32q^3)$. Each hit above or at $1/3$ needs a change
in the next two bits. At most twice the number of ones through
position $N+1$ can qualify. Thus finite exponent alone cannot yield
the conditional frequency gain. Unconditional superlogarithmic
counts at $106/257$ for the logarithms remain **Open** here. No
benchmark change, density, exact limiting-level visit or digit law
is authorized by this review.
