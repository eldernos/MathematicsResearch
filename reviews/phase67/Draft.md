# Memory and equality in parity discrepancy

**Theorem.** In base $b=2m\ge4$ put $p=\Pr(\text{even digit})-\Pr(\text{odd digit})\ge0$ for a stationary digit process. Let $D$ be the interval discrepancy of its fractional value modulo one. The largest $p$ compatible with $D=p/b$ is $(m-1)/(2m-1)$. At this endpoint the least possible Markov memory is two for base four and one for every larger even base.

**Proof route.** Summing the even cell errors forces $D\ge p/b$. At equality all even and odd cell errors saturate with opposite signs. At the ambiguous endpoint, any mass on the constant last-digit path would increase greedy contrast and violate equality. Thus one may use half-open cells throughout. Each final segment of length $s/b$ inside an even cell has mass at least $s/b$. Invariance gives $M(s)\ge s/2+M(s/b)$ for the mass in the last $s$ units of the interval. Iterating at $s=1/b$ gives the asserted upper bound. Independent digits of positive contrast violate the even-cell tail test at one step.

In base four the earlier one-step obstruction gives $63p^2+85p\le32$, excluding the endpoint. A stationary pair law with integer weights
$$
\frac1{96}\begin{pmatrix}10&5&11&6\\5&4&7&0\\14&4&8&6\\3&3&6&4\end{pmatrix}
$$
uses the normalized rows after each nonzero digit. After zero use $(3,2,4,3)/12$ except after 20, where the row is $(11,4,10,3)/28$. Incoming weights 18 and 14 give exactly the displayed first row when mixed. Thus the pair distribution is stationary. The two distinct responses after zero explain how the chain bypasses the one-step obstruction. Affine enclosures bound every conditional cumulative distribution. The [Lean estimate](V/Memory.lean) uses contraction to propagate those bounds under the branch identities, giving discrepancy exactly $1/12$. [The complete proof](D/proof.md) constructs the law and verifies the identities. For larger even bases, the rows indexed by even, nonfinal odd and last digits in [the explicit construction](Reviews/even.md) already suffice at the endpoint. All-interval control follows from the endpoint margins on each affine branch.

The result concerns invariant laws. Passing to a canonical finite-memory approximation can destroy exact equality even when its error tends to zero. Section 4 of the base-four proof constructs a seven-state example.

**Two sentences for a future public description**

In base four, remembering the last two digits suffices to attain the largest parity bias compatible with minimal interval discrepancy, and remembering just one does not. In every larger even base, one digit of memory already suffices.

The argument builds on the [earlier one-step obstruction](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w2-ex-wlp-astra.md#L153-L193) and the separate Phase 66 one-step sharp result. The Phase 67 proof remains standalone for review. Historical priority and independent human refereeing are pending.
