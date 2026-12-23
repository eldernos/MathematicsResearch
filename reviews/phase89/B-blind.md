# Phase 89 blind derivation

Base pin `44e76ecf6e7057de095171fda54229e70e298da3`. The supplied digit contract is the mathematical input. All logarithms below are base two. The bounds are paper proofs.

In block $(2^k,2^{k+1}]$ for $k\ge16$, set $r=\lfloor\log k\rfloor$, $h_k=2^{\max(0,\lfloor r/2\rfloor-\lceil\log r\rceil)}$, and $q_k=2^k/h_k$. The digit at $2^k+jq_k$ is one exactly when $1\le j\le h_k$ and the 2-adic valuation of $j$ is even. All other positions in the block have digit zero.

## Dyadic approximation

Write $b_n$ for the digit at position $n$ and $u_s=\{2^s x\}$ for the suffix starting with $b_{s+1}$. The contract gives infinitely many zeros, giving each suffix its usual binary expansion. Denote the grid parameters of block $k$ by $h_k,q_k$, and let $r=\lfloor\log k\rfloor$. For $k\ge16$,

```math
\frac{\sqrt{k}}{4\log k}\le h_k\le\frac{2\sqrt{k}}{\log k},
\qquad q_k\ge\frac{2^k}{\sqrt{k}}>2.
```

For the lower bound, use $\lfloor r/2\rfloor\ge r/2-1/2$, $\lceil\log r\rceil\le\log r+1$, and $2^{r/2}>\sqrt{k}/\sqrt{2}$. For the upper bounds, $1\le\sqrt{k}/r$ for $r\ge4$ and $r\ge(\log k)/2$, so both terms in the maximum defining $h_k$ are at most $\sqrt{k}/r$. The weaker bound $h_k\le\sqrt{k}$ gives the estimate on $q_k$.

Fix integers $d\ge2$, $D\ge1$, and $v\ge1024d(1+\log D)$. Put $T=v/d$ and $m=\lfloor\log v\rfloor$. Thus $T\ge1024$ and $\log D\le T/1024-1$. We first work under the sufficient conditions $m\ge16$ and $h_m,h_{m+1}\ge128d$.

The interval of positions $[v,v+\lfloor T/2\rfloor]$ meets interiors of at most two blocks, since its right endpoint is at most $5v/4<2^{m+2}$. Splitting at $2^{m+1}$ if necessary yields a closed subinterval $[L,R]$ of length at least $T/4-1/2$ inside $[B,2B]$, where $B=2^k$ for $k\in\{m,m+1\}$. Its digit positions strictly above $B$ through $2B$ belong to block $k$. Write $q=q_k$. Since $B\le2v$,

```math
q=B/h_k\le T/64.
```

Choose a power of two $p\ge1$ with $K=pq\in[T/128,T/64]$. Take $s$ to be the least integer at least $L$ congruent to $B+K$ modulo $4K$. Then $s<L+4K$ and $s+2K+1\le R$, using $6K+1\le T/4-1/2$ for $T\ge1024$. Both shifts $s$ and $s+K$ therefore lie between $v$ and $v+\lfloor T/2\rfloor$, and the first $K+1$ digits in each suffix are read in block $k$.

Write $s=B+(4n+1)K$. At offsets between $1$ and $K-1$, the two suffixes either both read off-grid zeros or read grid indices differing by $p$ and having the same nonzero residue modulo $p$. Such indices have equal 2-adic valuations. At offset $K$ the grid indices are $(4n+2)p$ and $(4n+3)p$, whose valuations differ by one. The digits there differ. At offset $K+1$ both digits are zero, since $q>2$. Consequently

```math
2^{-(K+1)}\le |u_s-u_{s+K}|\le 2^{1-K}.
```

Suppose $\|D2^v x\|\le2^{-T}$. Multiplying a witnessing integer approximation by $2^{a-v}$ and subtracting $D\lfloor2^a x\rfloor$ gives, for each $a=s,s+K$, an integer $z_a$ with

```math
|D u_a-z_a|\le 2^{-T+(a-v)}\le 2^{-T/2}.
```

The difference of the two integers is bounded in absolute value by $D2^{1-K}+2^{1-T/2}$. This is less than one because $D2^{1-K}\le 2^{-7T/1024}$ and $T\ge1024$. Therefore the integers are equal, giving $|u_s-u_{s+K}|\le 2^{1-T/2}/D<2^{-(K+1)}$, since $K+2<T/2$. This contradicts the mismatch bound.

For an explicit constant put $A=\log(2d)$ and $M_0=2^{26}d^2 A^2$. We have $\log M_0=24+2A+2\log A\le16A$, using $A\ge2$. Thus $\sqrt{M_0}/(4\log M_0)\ge128d$. The function $\sqrt{t}/\log t$ is increasing for $t\ge16$, so $m\ge M_0$ implies both required grid bounds. The approximation forces $m<M_0$, whence $\log v< M_0+1\le 2^{27}d^2\log^2(2d)$. The same constant $2^{27}$ works when both logarithms in the conclusion are natural, after conversion from the sharper bound $M_0+1$.

## Ones, changes, and interval visits

Let $A(N)=\#\{1\le n\le N:b_n=1\}$, let $M=\lfloor\log N\rfloor$, and set $G(N)=(\log N)^{3/2}/\log\log N$. A complete block contains between $h_k/2$ and $h_k$ ones, since every odd grid index contributes. The upper bound follows by summing $h_k\le 2\sqrt{k}/\log k$ over $16\le k\le M$. The complete blocks $\lceil M/2\rceil\le k\le M-2$ alone contribute $\Omega(G(N))$ ones, by the lower bound on $h_k$. It follows that $A(N)=\Theta(G(N))$, including when $N$ lies just after a block boundary.

The ones are eventually isolated, both within a block and across block boundaries. The latter follows because the first position with a one in the next block is one full grid step after its left boundary. Thus the number of $0\leftrightarrow1$ changes among the first $N$ digits is $2A(N)+O(1)$. The gaps between ones tend to infinity because $q_k\ge2^k/\sqrt{k}$. In particular, eventually each one is followed by at least three zeros. For all sufficiently late shifts $s$, a leading one gives $u_s\in[1/2,9/16]$. With a leading zero, the first one occurs at some offset $j\ge2$, giving $u_s\le(9/8)2^{-j}\le9/32$. The interval $[106/257,151/257]$ contains $[1/2,9/16]$ and lies above $9/32$. Its visit count for shifts $0$ through $N-1$ is therefore $A(N)+O(1)$.

## Extreme interval discrepancy

Use $E_N=\sup_I|P_N(I)/N-|I||$, where $I$ is an interval in $[0,1)$, $|I|$ is its length, and $P_N(I)$ counts the shifts $0$ through $N-1$ in $I$. The argument applies to the half-open convention and to the supremum with arbitrary endpoint inclusion.

For $j=\lceil\log N\rceil$, use $I=[0,2^{-j})$. A suffix outside $I$ has a one among its first $j$ digits, so $N-P_N(I)\le j A(N+j)$. Hence $N(1-E_N)\le j A(N+j)+N2^{-j}=O(G(N)\log N)$.

For the lower bound set $j=\lfloor(\log N)/2\rfloor$. Use the ones in the complete blocks $\lceil M/2\rceil\le k\le M-2$, and write $S$ for their set of positions. For large $N$, these positions are pairwise more than $j$ apart. Each position $t\in S$ supplies $j$ distinct shifts $t-j,\ldots,t-1$ in $[0,N-1]$, with no overlap between the sets of shifts. Their suffix values lie in $[2^{-j},3/4]$. The one at $t$ occurs among the first $j$ digits, and a leading one in any of these suffixes is followed by a zero. This accounts for $H=j|S|=\Theta(G(N)\log N)$ shifts.

There are also at least $N-(j+1)A(N+j+1)$ shifts with $j+1$ initial zeros, giving suffix values below $2^{-(j+1)}$. For large $N$ this count exceeds $H$, and $H/N<2^{-(j+1)}$ and $H/N<1/4$.

For the excess $P_N(I)/N-|I|$, an interval of length at least $H/N$ gives $N(1-P_N(I)/N+|I|)\ge H$. A shorter interval cannot meet both sets of suffix values, since their separation exceeds its length. It then misses at least $H$ sample shifts, giving the same bound. For the deficit $|I|-P_N(I)/N$, the bound $N(1-|I|+P_N(I)/N)\ge H$ holds directly if $1-|I|\ge H/N$. Otherwise $I$ contains $[2^{-j},3/4]$ in its interior, since its missing length is less than each of $2^{-j}$ and $1/4$. It therefore includes the $H$ shifts constructed above. Taking the supremum of both deviations proves $N(1-E_N)=\Theta(G(N)\log N)$.

## Finite controls

The controls ran through Hail SSH with Python 3.14.4 in an isolated temporary directory, with exact integers and rational endpoints. All passed.

- The window control fixed the representative left block length at $2^{36}$ and retained the actual pair $(h_m,h_{m+1})$ in the two rescaled grids. It used $m=2^r-1,2^r,2^r+1$ for $20\le r\le42$ and $d\in\{2,3,5,17,64,511,1024\}$, subject to the grid-size bounds in the proof. It sampled the endpoints of the first block, its midpoint, and positions within two integers of both the crossing threshold and the tie between candidate subinterval lengths. It checked the placement of $s$, equality before the mismatch, the opposite digits at the mismatch, and the two following zeros in 2,490 windows. These included 518 windows using the second block and 42 using $p=1$.
- The digit control used the actual sparse positions for $M\in\{32,48,64,128,256,512,1024,2048,4096,8192\}$, sampling $N=2^M,3\cdot2^{M-1},2^{M+1}-1$. It counted the change edges and checked the visit classification with $R=2M+8$ prefix bits. The sampled gaps exceeded $R$, so the truncated suffix multiset had support among $0,2^{-1},\ldots,2^{-R}$. Integer cumulative counts on that support gave the exact discrepancy of the truncated sample. Each truncation moves a point by at most $2^{-R}$, so expanding or contracting a test interval by that amount at each endpoint bounds the error in $N(1-E_N)$ by $2N2^{-R}$. The 30 samples satisfied the proof's two discrepancy bounds with this allowance.

## Scope

The approximation statement and the four order estimates follow from the contract, with every requested implication accounted for. The cutoff constant is sufficient. Sharp constants and an asymptotic equivalent for the discrepancy complement are outside the order estimates. The finite controls have the scope of their stated samples. Independent human peer review would be a separate source of evidence.
