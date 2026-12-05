# Phase 48 R-D review of the log 2 window barrier and gauge lemma

**Verdict: Revise.** The window lemma under its displayed sufficient inequality and the gauge lemma are sound. The explicit length needs a lower cutoff, the replay reports lengths one step beyond the sufficient inequality, and §4 overstates the finite-window conclusion. The base-four digit-zero target remains **Open**. This cross-provider AI review is not independent human peer review.

## Window barrier — Paper proof

Write $D_k=\mathrm{lcm}(1,\ldots,k)$ and $t_k=\sum_{h\ge1}2^{-h}/(k+h)$. The weights have mean index 2, so strict Jensen gives $t_k>1/(k+2)$. With $g(u)=1/[u(u+1)]$, telescoping gives $1/(k+1)-t_k=\sum_{h\ge1}2^{-h}g(k+h)$. Subtract the tangent at $k+2$. Every remainder is nonnegative, and the term at $h=1$, with weight $1/2$, contributes at least $3/[2(k+3)^4]$, since $g''(u)=2/u^3-2/(u+1)^3\ge6/(u+1)^4$. This proves the claimed upper margin.

Flooring the initial head gives $0\le\varepsilon<1/D_n$ for every real $y$, including negative values. At $k=n+j$ the tail is $t_k+2^j\varepsilon$. For $0\le j\le L$ the perturbation is strictly below $2^L/D_n\le3/[2(n+L+3)^4]\le3/[2(k+3)^4]$. Thus both strict endpoints hold, including at $j=L$. Each step preserves the lattice because both $D_k$ and $k+1$ divide $D_{k+1}$. Composing two steps gives exactly the stated base-four recurrence whenever both even endpoints belong to the window. This covers the BA-219 witness as a choice of $y$. After its prefix, at even $k\ge12$, its phase is at least $1/3$ and its constructed tail is below $1/(k+1)<1/12$, so the head residue exceeds $1/4$. Disjoint windows may choose their initial heads independently.

**Repair the cutoff in §3.** Put $c=\lceil\log_2(2n+3)\rceil$. The proposed $L=n-4c$ is negative for $7\le n\le23$, zero at 24, and positive from 25 onward. State the corollary for $n\ge24$. Then $n+L+3\le2n+3\le2^c$, so $2^{L+1}(n+L+3)^4\le2^{n+1}\le 3D_n$. Nair’s **External input** $D_n\ge2^n$ does hold from 7. [Published bound and range](https://trustworthy.systems/publications/full_text/Chan_Norrish_19.pdf)

**Repair the scope in §§3–4.** Replace “any length-bounded chain is vacuous” with the displayed sufficient inequality, or state that each fixed length works for every sufficiently large starting index. At fixed $n$, choose $2^ny-t_n$ halfway between lattice points. Every initial head then has absolute tail error at least $1/(2D_n)$, which doubles each step and eventually exceeds the width of the tail window. Describe the long-length failures as finite observations for the tested construction. They establish no general sharpness claim.

## Gauge lemma — Paper proof

For $j=k-n\ge0$, the head difference $2^j\rho$ doubles at the next step and belongs to $D_k^{-1}\mathbb Z$. The change $2^k(y-\log 2)=2^j\rho$ cancels it exactly, preserving both windows at every index. Write the reduced denominator of $\rho$ as $2^a b$ with $b$ odd. The offset modulo one vanishes at index $k$ exactly when $b=1$ and $j\ge a$. For $b>1$ it is always nonzero and is periodic from $j=a$, with period the multiplicative order of 2 modulo $b$.

Conversely, on an infinite admissible chain the difference between its tail and $t_k$ doubles but stays bounded, hence is zero from the start. At fixed $n$ this gives precisely $y\in\log 2+(2^nD_n)^{-1}\mathbb Z$. The union over starting indices is $\log 2+\mathbb Q$. Qualify the proof-shape conclusion accordingly. A proof from those tail hypotheses alone must apply to all admissible translates. Finite membership flips do not establish that the infinitely-often predicate differs on this coset, or that an avoiding translate exists.

## Replay — Finite certificate

**Repair `sufficient_length`.** Its loop tests the current length and then increments it. At starts 16, 32, 48, 64 and 96 it returns 3, 25, 43, 63 and 100. The largest lengths satisfying the displayed inequality are **2, 24, 42, 62 and 99**. Test the candidate $L+1$ with `2**(L+2) * (n+L+4)**4 <= 3*d`, and handle failure at length zero explicitly. Recompute the reported counts after the change. The present code directly verifies the sampled windows even at the extra step. Its 798 location checks cover even indices with $k>n$ and $k/2\ge16$.

On Hail, CPython 3.14.4 exited 0 in ordinary and optimized mode with empty stderr. Direct comparison found identical 1,368-byte stdout, SHA-256 `85e00a47346c544996a6e5c0134140b22cabacf7fd0e930f02719f3129235e6a`. The AST contains zero float literals and zero assert statements. All seven true divisions have a Fraction operand, and the remaining numerical operations use integers or fractions. The 654 flips and 1,276 unchanged classifications reproduce.

**Minor correction in §2.** The telescoping increments increase the unwrapped quantity. Fractional parts can decrease across an integer. For example, at $n=2$ the first two scaled centers are $32/3$ and $144/13$, with residues $2/3$ and $1/13$. State the residue update modulo one.
