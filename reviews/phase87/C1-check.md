# Phase 87 C1 · Independent review of reciprocal pool laws

**ACCEPT.** The all-cut interval estimates, oscillating-schedule dimensions, every-point local laws, fractional-part transfer, atomlessness criterion, antichain mass bound and six-digit application all hold as written. The Polymath locator is correct on the primary sources. No mathematical repair is required before registration. Cross-model review is not independent human peer review.

Review base `df25a19b9bf5495e5684eb766ed42c0abd13fd7c`. I read the committed blob of `notes/phase87/Reciprocal/README.md` at that pin (blob `dfc438f5c162ec3cafff694b5506e145a7627b2a`, 19,751 LF bytes, SHA-256 `90a1d5ac25fcbfd90730332f5eacd18f6bd21352757fb95b771e06f608201c11`) and compared [GF-600](../../notes/phase81/Primes/README.md), [GF-595](../../notes/phase80/Primes/README.md), the [C1 dispatch](../../docs/phase87-dispatch.md) and the public paper named below. This verdict applies to that note only. Construction notes and Lean modules were not in scope. **Paper proof**, with a separate **External input** for the six-digit corollary.

## Sources checked

The public record [Reciprocal-prime expansions and the dimension of restricted permutations](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations) is an unrefereed preprint dated 22 December 2026, 11 pages, PDF SHA-256 `ebf1dc118afb3f38bec5dbce35d75fc29e48e26ad41045c9d66e9e376f760252`. Theorem 1 assumes \(s_k/k\to\alpha\) and gives dimension \(1-\alpha\), every-point local dimension, almost-sure finite-state lower bound \(1-\alpha\), absolute normality at \(\alpha=0\) and transcendence for \(\alpha<1\). Theorem 2 gives the atom criterion for an arbitrary schedule and the fixed-suffix corollary for \(b^d>398130\). The note reconstructs those statements and then records the oscillating-schedule split and the one-point converse, which the preprint does not state. The preprint is a comparison, not an input.

D. H. J. Polymath, [arXiv:1407.4897v4](https://arxiv.org/pdf/1407.4897v4), page 2, Theorem 1.4(ii), states the unconditional bound \(H_2\le 398130\), with \(H_m=\liminf(p_{n+m}-p_n)\) defined on page 1. The same clause is [Research in the Mathematical Sciences 1 (2014), article 12, Theorem 4(ii)](https://doi.org/10.1186/s40687-014-0012-7), printed as \(H_2\le 398{,}130\). The [journal erratum](https://link.springer.com/content/pdf/10.1186/s40687-015-0033-x.pdf) only adds reference identifiers. The preprint cites the journal text as Theorem 1.4(ii); that is the arXiv number. The note’s split locator is the accurate one. I checked the published statements and their application, without re-proving the sieve theorem.

## All-cut estimates

The slot weight satisfies \(1/b<a_k(p)\le 1\), so the tail after slot \(j\) obeys \(0<U-V_j\le b^{-S_j}b/(b-1)\le 2b^{-S_j}\). A length-\(J\) history has \(H_J=\prod(m_P)_{t_P}\) equally likely completions, including one unfinished pool. The decimal pool \(\{11,13,17,19\}\) gives \(12\) histories after two draws.

For \(S_J\le n<S_{J+1}\) and a real interval \(I\) of length at most \(b^{-n}\), membership forces the next normalized reciprocal into an interval of length at most \(3b^{-k_j}\). Distinct length-\(k\) primes satisfy \(a_k(p)-a_k(q)>b^{-k-1}\), so at most \(3b+1\) children survive. Thus \(\mu(I)\le(3b+1)^J/H_J\). For the matching lower bound, one realizing order of a support point \(x\) and the next \(J+2\) slots produce diameter at most \(2b^{-S_{J+2}}\). Since \(S_{J+2}\ge n+2\), this diameter is at most \(b^{-n}\), and \(\mu(B(x,b^{-n}))\ge 1/H_{J+2}\). Other codings only increase the mass. The argument never decodes an order from digits.

The comparison \(\log_b H_J=A_n+O_b(n\log\log n/\log n)\) uses only full-class prime counts. Each draw has at most \(b^{k-s_k}\) options. The reverse estimate pads at most \(b^{s_k}\) pools, applies convexity of \(t\log t\), and bounds the loss at length \(k\) by \(r_k\log_b(eb^k/r_k)\). That function increases up to \(b^k\), so the unfinished class is included. Two extra slots cost at most \(2K+1\) in \(\log_b H\). Covering a ball of radius \(b^{-n}\) by two intervals therefore yields
\[
-\log_b\mu(B(x,b^{-n}))=A_n+O_b\Bigl(\frac{n\log\log n}{\log n}\Bigr)
\]
uniformly in the support point and the schedule. Brun–Titchmarsh is not used.

## Fractional parts, dimensions and finite-state bounds

For \(b\ge 4\) one has \(U<1\). For \(b=3\) the first prime is \(2\) and the total is at most \(1/2+1/3+1/18<1\). For \(b=2\) the orders \(2,3\) and \(3,2\) give heads \(7/6\) and \(11/12\), with remaining tail at most \(2^{-4}/(1-2^{-3})=1/14\). The two fractional images lie in \([1/6,1/6+1/14]\) and \([11/12,11/12+1/14]\) and stay separated. Piecewise translation preserves the covering arguments.

The free-digit average \(A_n/n\) has the same liminf \(D_-\) and limsup \(D_+\) as \(D_K\). The uniform mass law therefore gives lower and upper local dimensions \(D_-\) and \(D_+\) at every support point. A positive-mass subset has Hausdorff and lower box dimensions \(D_-\), and packing and upper box dimensions \(D_+\). The packing lower bound uses the countable-cover definition: every piece of a cover that carries positive mass already has upper box dimension \(D_+\).

If the local dimension exists at even one support point, then \(D_K\) converges. The weight \(w_K=Km_K/\sum_{k\le K}km_k\) stays bounded away from zero for large \(K\), and
\[
D_K-D_{K-1}=w_K(1-s_K/K-D_{K-1})
\]
forces \(s_k/k\) to converge. The alternating schedule on dyadic length blocks realises \(D_-=0\) and \(D_+=1\), so no local-dimension limit exists anywhere on that support. Every schedule remains Lebesgue null, including full dimension, because the history cover has total length at most \(2\prod(m_k/b^k)^{m_k}\).

The gambler argument is self-contained. For \(s<t<D_-\), at most \(g^{sl}\) prefixes of length \(l\) can have capital at least one, and each then has mass at most \(g^{-tl}\) eventually. Borel–Cantelli gives lower finite-state dimension at least \(D_-\) in every integer observation base. The same count along a subsequence with \(A_n/n\) near \(D_+\) gives strong finite-state dimension at least \(D_+\). When \(D_-=1\), the aligned-block Chernoff bound yields absolute normality. A lower bound strictly below one does not.

GF-600 already gives the floor schedule \(s_k=\lfloor\alpha k\rfloor\): dimension \(1-\alpha\), lower local dimension everywhere, matching upper local dimension almost everywhere, and almost-sure finite-state lower bounds \(1-\alpha\). The note’s every-point upper local law, general schedules, oscillating split and one-point converse are the genuine differences.

## Atoms, projection and fixed-width pools

Finitely many nonsingleton pools give a finite support. Conversely, \(m\) such pools, after recording the unordered first pair and the remaining data, leave \(m\) independent fair orientation bits. The swap gain
\[
d_i=b^{-S_{i-1}}(1-b^{-k})b^{k-1}(1/p-1/q)
\]
is positive, and later slot boundaries stay fixed. Level sets of the resulting subset sums are antichains, including when distinct subsets have equal sums. The random-chain argument bounds an antichain by \(\binom{m}{\lfloor m/2\rfloor}\), so every atom has mass at most \(2^{-m}\binom{m}{\lfloor m/2\rfloor}\). For \(m=2r\) this ratio equals \(\prod_{j=1}^r(1-1/(2j))\). The companion product \(\prod 2j/(2j+1)\) is larger term by term, and the two products multiply to \(1/(2r+1)\), so the even ratio is less than \((2r+1)^{-1/2}\le(r+1)^{-1/2}\). The odd case multiplies by \((2r+1)/(2r+2)\). The bound tends to zero. The real range is bounded, so a fractional atom would lift to a real atom. Countable algebraic values then have probability zero.

The liminf bound \(H_2\le 398130\) and integrality give arbitrarily late consecutive triples of span at most \(398130\). If \(B=b^d>398130\) and the first prime is \(x\ge B\), then \(u=\lfloor x/B\rfloor\) and the triple maximum is less than \((u+2)B\), so only the half-open windows of indices \(u\) and \(u+1\) occur. Two primes share a window. For primes at least \(B\), every length boundary is a multiple of \(B\), so those two primes share length and prefix. A pair alone can straddle a boundary, as \(19\) and \(23\) do for width ten. Width \(10^6\) is admissible and gives almost-sure transcendence on a support of box dimension zero. One free binary digit leaves only the pair \(2,3\). One free decimal digit remains equivalent to infinitely many aligned decades containing two primes from \(\{10u+1,10u+3,10u+7,10u+9\}\). Natural order remains unclassified.

## Exact repairs

None. The written arguments survive the checks above.

## Registration

Register only the differences from GF-595 and GF-600. Do not add a classical-constant entry, and do not change BC-48. Suggested records, identifiers to be assigned by the coordinator:

1. General prefix schedules: every-point local dimensions \(D_-\) and \(D_+\), the split of Hausdorff, packing and box dimensions, the one-point criterion that a local-dimension limit exists if and only if \(s_k/k\) converges, and the almost-sure finite-state bounds. This improves GF-600. Evidence: paper proof. Quantifiers: every prefix, limit law, almost every.
2. Atomlessness for an arbitrary schedule, if and only if infinitely many pools have at least two members, including the fractional-part transfer. Evidence: paper proof.
3. Fixed free suffix \(s_k=\max(0,k-d)\) with \(b^d>398130\): almost-sure transcendence on a support of box dimension zero, in particular six free decimal digits. Evidence: paper proof with the published Polymath input. Add that published source to the external-input register. The six-digit threshold is sufficient, not minimal.
4. Keep as open, or as a barrier if the phase records limitations: one free decimal digit, and the increasing-order sum. The binary one-free-digit collapse is a control, not a new normality theorem.

The preprint may be cited for comparison. It is unrefereed, so a result that used it as a premise would be provisional. The note’s proofs do not.

## Controls

Independent arithmetic checks, not a limiting argument:

- Decimal swap of \(2\) and \(3\) has gain \(0.15\), matching the slot formula.
- For \(1\le r\le 11\), \(2^{-2r}\binom{2r}{r}=\prod(1-1/(2j))\le(r+1)^{-1/2}\).
- Binary fractional windows end at \(5/21\) and \(83/84\), both below \(1\), and stay disjoint.
- Length-\(2\) decimal reciprocals of \(11\) and \(13\) differ by more than \(10^{-3}\).
- \(10^6>398130\).

The published decimal expansion of the increasing-order sum was not recomputed here. Finite digit displays remain finite measurements only.
