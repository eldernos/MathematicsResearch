# Phase 89 review of the signed binary Champernowne profile

Reviewed commit: `00a9c73e39c53ef5140bc5e3c7f2de2a494bccdf`. Reviewed file: `notes/phase89/Persistence/Profile.md` (SHA-256 `b464a7728c07ef90c7b9e1f36ddcb423470af10ecc4c766bb4239045cd4779b4`), with its [checker](../../notes/phase89/Persistence/profile.py) and frozen output. Brief: packages C and J of the [dispatch](../../docs/phase89-dispatch.md), after the [C and G review](CG.md). This is a cross-model review, not independent human peer review.

## Verdict

**The theorem is correct, including the sharp limsup 2/3 for both discrepancies. The note needs two corrections before integration.**

1. **A step in the proof is false (major, repaired below).** The note claims $B(t,y)\le0$. In fact $B(1/2,3/4)=1/8$. The sign $F\le0$ rests on that claim, and the constant 2/3, bound (3) and the equality of the two discrepancies all use $F\le0$. The sign is true, and a replacement proof is given here.
2. **The profile is already in the library (major, attribution).** $F(t,z)$ is exactly $\Phi_{2,1+t}(z)$ from [GF-564](../../docs/results.md#gf-564), proved in [Phase 65](../../notes/phase65/w1-x-wildcard-opus.md) for every base. The note cites neither. It must not be registered as a new profile.

What remains new relative to GF-564 is the sign $F\le0$ in base 2, the resulting exact binary limsup, and estimate (2) for an arbitrary supplied prefix.

## Finding 1: the sign of F

For $y\ge1/2$ the note's own identity $B(t,y)=-t(1-y)+K(t,2y-1)$ has a nonnegative last term, which can win. Another example is $B(4/5,9/10)=2/25$. The lower bound $B\ge-t\|y\|$ is correct. The checker tests the sign of $F$ on small grids, never the sign of $B$, so it could not reveal the error.

**Lemma.** $F(t,z)\le0$ for all $0\le t,z\le1$.

*Proof.* At $t=1$ we have $F=-2T$, and at $z=1$ we have $F=0$. Let $t,z<1$, $t_j=\{2^jt\}$, $p=\{2z\}$. It suffices to prove

```math
F(t,z)\le\tfrac12F(t,p),
```

since $F$ is bounded and the inequality can be iterated along the doubling orbit of $z$.

*First half, $z=p/2$.* The first terms of the $T$ and $B$ series give $-(1+t)p/2$. Also $K(x,p/2)-\frac12K(x,p)=\frac12\min(x,p-x)_+\le p/4$. Summing with weights $2^{-j}$,

```math
F(t,z)-\tfrac12F(t,p)\le-\tfrac{(1+t)p}{2}+\tfrac p2\le0.
```

*Second half, $z=(1+p)/2$.* Put $c=1-p$, $s=1-t>0$ and $E(x)=\min(x-p,1-x)_+$, so $0\le E\le c/2$. Now $K(x,z)-\frac12K(x,p)=\frac12E(x)$, and

```math
F(t,z)-\tfrac12F(t,p)=-\tfrac{(1+t)c}{2}+K(t,p)+\tfrac12\sum_{j\ge0}2^{-j}E(t_j).
```

Let $J\ge1$ be least with $2^Js\ge1$. For $j<J$ we have $t_j=1-2^js$. The terms with $j\ge J$ sum to at most $2^{-J}c\le sc$.

- If $t\le p$, then $K(t,p)=tc$ and $E(t_0)=0$. We need $\sum_{j\ge1}2^{-j}E(t_j)\le sc$. For $1\le j<J$ the term vanishes, because $s\ge c$ gives $t_j\le p$. The remaining terms are at most $sc$.
- If $t\ge p$, then $K(t,p)=ps$ and $s\le c$. We need $\frac12\sum_{j\ge0}2^{-j}E(t_j)\le c-s+sc/2$. For $j<J$ we have $E(t_j)\le(c-2^js)_+\le c-s$, contributing at most $c-s$. The remaining terms contribute at most $sc/2$. ∎

**Required change.** Replace "$-t\|y\|\le B(t,y)\le0$" by the lower bound alone and insert the lemma. Everything after it then stands as written.

## Finding 2: overlap with GF-564

With $b=2$ and $y=1+t$, the Phase 65 functions satisfy $g=-\|\cdot\|$, $G_y(s)=B(t,s)$ and $\Psi_y(z)=\sum_j2^{-j}K(\{2^jt\},z)$. Hence $\Phi_{2,1+t}=F(t,\cdot)$ term by term.

| Statement in the note | Status in GF-564 |
| --- | --- |
| Signed profile for partial widths | Already proved for every base |
| Limit set is the image of a continuous function | Corollary B, for every base |
| Constant 2/3 and Takagi function at completed widths | Theorem C |
| Star discrepancy version | Recorded as a remark |
| $F\le0$, so extreme and star share one profile in base 2 | **New** |
| Binary limsup equals 2/3, attained only at $t=0,1$ | **New.** GF-564 gives $\max F_2\ge2/3$ and no upper bound |
| Estimate (2) with an arbitrary first $N_0$ digits | **New** |

GF-564 also has a better error for the true number: below $r^2+3r$ at every threshold, with no grid. Combined with the lemma it gives

```math
D_N\le\frac{2}{3(r-2)}+\frac{2r^2+6r}{(r-2)2^{r-1}}
\qquad(r\ge3).
```

This has no mesh term, is stronger than (3) at $u=64$, $k=16$, and implies $D_N<1/94$ from the same cutoff with no histogram. So 1/94 is not evidence of a benefit from initialization, which agrees with finding 1 of the C and G review. The value of (3) lies in the foreign-prefix class.

**Required change.** Cite GF-564 in the opening paragraph, present the note as its binary sharpening plus an initialized version, and use `improves` or `related` in any registry entry.

## Reconstruction

**Complete widths.** The count $2^{s-k}(\#1(w)+(s-k)/2)$ has total $s2^{s-1}$. The integral of bit $i+1$ minus $1/2$ over $[0,z)$ is $-2^{-i-1}\|2^iz\|$, so width $s$ contributes $-2^{s-1}T(z)$. Summing $s=u+1,\ldots,r-1$ gives $-(2^{r-1}-2^u)T(z)$ and hence $H_{T_{r-1}}=\Delta-LT$ exactly. The condition $u\ge k-1$ ensures $s\ge k$.

**Partial width.** All three column types check.

| Digits left | Exact count | Error against $LF$ |
| --- | --- | --- |
| $d=r$ | $\min(A,(2Lz-L)_+)$ | 0, since $Q$ divides $2L$ |
| $k\le d<r$ | remainder term $qK(\{A/q\},z)$ | 0. Here $q=2^{-j}L$ with $j=r-1-d$ |
| $1\le d<k$ | residue below $a$, or equal to $a$ with $n+1<2Ly$ | at most $q/4+2$ |

The omitted tail of the last series is in fact at most $Q/4$. The note's $Q/2$ is safe. The total is at most $Q/2+2k+r$, inside the stated $Q+3r+2$.

**Endpoints.**

- $A<L$ makes the last successor at most $2L-1$, so it still has width $r$. The next-width carry enters only through completed widths.
- The $f$ leftover starts cost at most $f\le r-1$. Including them needs no condition on $A$.
- $N=N_0$ corresponds to $r=u+1$ and $A=f=0$. The largest $N$ in a width is $T_r-1$.
- The histogram at $N_0$ includes $k-1$ digits after the cut, so it already uses the post-cut rule. Earlier digits are otherwise free.
- $F$ is continuous across the wraps, because $B(t,\cdot)$ and $K(\cdot,z)$ vanish at 0 and 1. At $t=1$ and $t=0$ the profiles are $-2T$ and $-T$, and the factor $1+t$ makes $\Psi$ agree.

**Bound (3).** From $N=(r-2)L+1+rtL+f$ we get $N\ge(r-2)L(1+t)$. With the lemma the oscillation of $LF$ is at most $\frac23L(1+t)$. The grid loss is $2/Q$ for either sign, including intervals with no inner grid cell. At $r=65$, $Q=2^{16}$ the main terms are $2/189+2^{-15}\approx0.010613<1/94\approx0.010638$. The remaining term is about $10^{-9}$ even for $W=2^{40}$.

**Uniform limit.** With $k=\lfloor r/2\rfloor$ and $u=k-1$, the residual is $O(k2^k)$ and the grid error is $O(2^k+r)$, both $o(L)$. Between grid points the count is monotone and the extra error is $N/(LQ)=O(r2^{-r/2})$. $F$ is uniformly continuous on the closed square. Division by $N/L=r(1+t)-2+O(r/L)$ and $\log_2N=r+O(\log r)$ therefore give a limit uniform in the cut. No interchange of limits is hidden: $k$ depends only on $r$, and the prefix used here is the true one.

**Sharp constant.** Given $F\le0$ with zero endpoints, the oscillation and the largest absolute value are both $-\min F$, so extreme and star discrepancy have the same limit. The bound $F\ge-(1+t)T\ge-\frac23(1+t)$ gives $\Psi\le2/3$, with equality at $t=0$ and $t=1$ from $z=1/3$. For $0<t<1$ the term $K(t,z)>0$ makes it strict. At $z=1/2$ the value $-(1+t)/2+T(t)/2$ is right and gives $\Psi\ge1/6$. The scaled discrepancy therefore does not converge.

## Role of the prefix

- For the class with free initial digits, (3) needs $W$ to be small. The zero-prefix example is correct: at least $N_0-1$ starts begin with 00.
- For Champernowne's number no measured prefix is needed. The trivial bound $W\le T_{15}+\frac23 2^{15}$ passes the test, as the note says.
- The asymptotic constant does not depend on the first $N_0$ digits for fixed $N_0$. Replacing them changes counts by $O(N_0)$ and the scaled discrepancy by $O(N_0\log N/N)$.
- At fixed $k$, (3) tends to $2/Q$, not zero. It cannot by itself give the limsup.

## Literature

- **Schiffer (1986).** The full paper was read as page images from the [ICM scan](http://matwbn.icm.edu.pl/ksiazki/aa/aa47/aa4726.pdf), pages 175–186. Theorem 1 gives $O(1/\log N)$ for polynomial concatenations. Theorem 3 gives a lower bound $K/\log N$ for linear polynomials at **all** $N$. The setting is decimal, constants are unspecified, and there is no limsup value, profile or Takagi function. GF-564 lists this comparison as pending for lack of access, so its scope note can be updated.
- **Becher and Graus.** The [author-hosted version](https://www-2.dc.uba.ar/staff/becher/papers/champ.pdf) has two-sided order bounds for all large $N$ (Theorems 9–10), extended to every base in Remark 12. The only explicit constant is the decimal lower constant $1/(2\cdot10^3)$. No sharp constant or profile was found by text search. The note cites the arXiv preprint. Theorem locators should refer to the later version.
- **Coverage.** Four web searches in English found no sharp constant for this discrepancy. Block counts of Delange and Kirschenhofer type are natural technical precedents and were not read. This does not establish priority.

## Tests

All runs used private scratch directories on Hail (Python 3.14.4), since removed. The audit scripts are not committed.

- The committed checker returned 0 and matched its frozen output byte for byte, normally and under `-O`. Its SHA-256 is `f529ee2f96b36ceb3e4ef64da7bc705b08410661155a6d015aa154673f446c4a`.
- **Coverage gap in that checker (minor).** Its comparisons of (2) stop at whole integers ($f=0$) and use only the true prefix. A separate script covered every $f$ at sampled $A$, for $k\le6$, $u\le8$, $r\le10$, with true, zero and random prefixes. It made 4,071,420 grid comparisons with no failure. The largest error was 0.21 of the bound.
- On the full dyadic grids of depth 6, 9 and 12, exact integer arithmetic gave $F\le0$, strictly inside, and confirmed the halving inequality. $B$ reached 1/8. A second exact check confirmed both increment formulas in the lemma on a $2048\times2049$ grid.
- $F(t,z)=\Phi_{2,1+t}(z)$ held at 4,000 random dyadic pairs, with $\Phi$ coded from its Phase 65 definitions.
- Extreme and star discrepancy were computed from sorted orbit points at 54 cutoffs of widths 12, 15 and 18, half of them inside an integer. At the 9 whole-integer cuts of width 18, $ND_N/L$ and $ND_N^*/L$ were within 0.0007 of $-\min F$.
- A floating-point scan puts $\min\Psi$ near 0.33145, at $t\approx0.3226$. This is a numerical indication only. The exact liminf is open here.

Script hashes: main audit `c55d17d9e491c436b71525db29ab366596be981de3d2b2badebf89aea5b8d587`, lemma check `3661a3c4b4b1eadea72f96726dc8557ee1194eea9ce77baafb70db620f068d70`, scan `4e6fb67cb1dc578c6d96f8df9a112bf4c98a0581c184fa6fa66cf630a7b09325`.

## Disposition

| Item | Severity | Action |
| --- | --- | --- |
| False claim $B\le0$ | Major | Insert the lemma, delete the claim |
| GF-564 not cited | Major | Attribute the profile, restate what is new |
| 1/94 presented beside a certificate | Minor | Say that it holds seed-free, from GF-564 and the lemma |
| Checker omits $f\ne0$ and foreign prefixes | Minor | Add both cases |
| Tail constant $Q/2$ | Cosmetic | $Q/4$ suffices |

A recheck should cover the inserted lemma and the attribution. No Lean statement, registry entry or benchmark status was reviewed.
