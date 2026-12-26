# Phase 90 A1 Wave 3 re-check

**REVISE** at `713f3135f9f0fb805bcd61ff26c2d573596ec084`. The strict enclosure for the common lower limit, duality gap, six-level descent, Level-4 peak refutation and Level-5 gain pass. One false set inclusion remains in the expanded proof of the optional sharper slope bound. The certificate does not use it.

I reviewed [dispatch A](../../docs/phase90-dispatch.md#user-content-a--finish-the-binary-champernowne-discrepancy-problem), the [prior report](A1-review.md), the [note](../../notes/phase90/Profile/README.md), the [checker](../../notes/phase90/Profile/certify_minimax.py) and its [frozen output](../../notes/phase90/Profile/certify_minimax_expected.txt). This is a fresh agent re-check with the prior findings disclosed. Cross-model review is not independent human peer review. The analytic arguments are **Paper proof** and the exact covers are **Finite certificate**.

## Remaining correction

**Minor 2, partially repaired.** [Section 3.3, line 314](../../notes/phase90/Profile/README.md#L314) claims $(0,t) \subset (0,(1+t)/2) \setminus U_t$. At $t=3/4$, the point $5/8$ belongs to both $(0,t)$ and $U_t=(1/2,7/8)$. The strict lower bound for the time iterates is now correct, and the endpoint estimate is appropriately labeled an upper bound.

Replace the inclusion by membership of the particular successor in $(0,t) \setminus U_t$. The upper bound follows from $y<(1+t)/2$ and exclusion from $U_t$ follows from maximality of the run. Away from breakpoints this puts the successor below $1/2$. Its recovery of at least 3 pays for the preceding deficit of at most 1 and leaves enough for a possible terminal deficit of at most 1. Extend the Lipschitz inequality by continuity, keeping derivative statements on affine interiors. This local correction suffices.

## Rechecked implications

The whole-sum sign and vanishing endpoints make the star and oscillation functionals coincide on the limiting profile. The residual error costs one and two uniform errors respectively. The integer cutoffs with $a=\min(\lfloor Lt\rfloor,L-1)$ include the limiting case $t=1$. With normalization $1+t$ this retains the common limit set $[M,2/3]$ for ordinary binary concatenation. The lower cover permits different endpoint witnesses on time cells. The upper cover fixes one time across all endpoint cells. Neither uses the disputed run estimate.

- **Blocker 1 passed.** I independently summed the rational orbits using $K(u,z)=\min(u(1-z),z(1-u))$ and $c_t(y)=(1+t)\|y\|-K(t,(2y-1)_+)$. The 41, 20 and 1 branch visits give slope sum $62t^{(4)}-20$. The sweep stays affine and prepending 449 periods to the 71 moving terms gives $D_{27909}=0.0001337980494041578\ldots>0$. Further intact periods give improvements arbitrarily close to the endpoint. The former peak is strictly below the maximum.
- **Major 1 passed.** The printed and executed witness is $575780/2^{20}$. The reversed cover fixes this endpoint for 85 time leaves and permits separate times for 50 endpoint leaves. The exact upper bound $5517349/16646016$ gives $l-h'>0.00000412340067$.
- **Major 2 passed.** The two thresholds protect the one-sided cost slopes and intact sweep cycles separately. The last $m_0P$ scaled terms repeat and the normalization contributes $\mp H(t_0,z_0)$. I recovered the breakpoint $131/384$ and constants $563/4608$ at $m=3$ and $-589/4608$ at $m=4$ through 8. Corollary 5.2 controls the neighborhood uniformly by the negative linear drift plus $p_0+m_0P+8/3$, then uses uniqueness on the compact exterior. The 29 visits yield $29-51z^{(4)}=-2573485501354569/4611686018427387903$. The corollary is correctly withheld at that endpoint.
- **Major 3 passed.** I checked all 30 transitions of the 15 lines. Substitution of $w=2z-q$ gives the stated transformed slope and intercept. Each successor is listed or dominates 8 on its third. The excess contracts by half, and the two exact point values give equality at Level 0. The note limits global precision to the common 15-digit prefix. The candidate comparison below $2^{-673}$ also follows from the shared 731 bits, the time slope bound at $n=731$, the two tails and the denominator change.
- **Minors 1, 3 and 4 passed.** CHECK 07 guards the width and both distinct sixteenth digits. CHECK 04 uses both ends of both intervals for 50 cutoffs with separate star and extreme budgets. The note discloses shared lower routines. The verifier checks rational fields, and corruption 9 replaces both bounds and reaches the upper leaf comparison. All ten corruptions and both type controls passed.

## Independent global gain check

I reconstructed Level 5 from the 673-bit prefix and the repeating 58-bit word. In memory, starting with the closed unit interval, I bisected every cell failing a strict upper test. At each new midpoint of reduced depth $d$ I summed the cost exactly and subtracted only the first $d+8$ sweep terms by integer accumulation. Omitting the remaining nonnegative sweep gives an upper bound that stays valid when reused at finer depths. On each depth-$k$ cell I took the larger normalized endpoint bound plus $2^{-k}$, using convexity of the retained cost minus the full sweep and $c_t\le(1+t)/2$. All 4,013 leaves passed by depth 745 without a sorted sweep or a priority queue. This independently confirms the checker's 2,678-split result

~~~math
\Psi(t^{(5)}) < H(t^{(4)},z^{(4)})-2^{-750}
< \Psi(t^{(4)})-2^{-750}.
~~~

## Replay

~~~text
python -I -B notes/phase90/Profile/certify_minimax.py
python -I -B -O notes/phase90/Profile/certify_minimax.py
~~~

On Windows with CPython 3.13.13 both exited 0 with empty stderr and 10/10 checks. Both raw stdout streams matched all 1,642 LF-only bytes. Independent AST traversal found zero ast.Div and zero ast.Assert nodes in 62,109 LF-only source bytes.

~~~text
source SHA-256  f3a08a8faa616855d5bf40950ca5a4c58614558d0b15956e6cf2db0e06dfa763
stdout SHA-256  b6b7a7781839779fdf7a8d0c3df8877fabeda7b0eebd52988b95ce7446be5f5e
~~~

**REVISE** only the run argument in §3.3.
