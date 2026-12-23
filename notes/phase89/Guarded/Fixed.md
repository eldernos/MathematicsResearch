# Logarithmic escape for the unchanged LS-44 stream

**Paper proof with an open exceptional case.** Let $W_0$ be class zero of the original [LS-44 selector](../../phase85/Efficient/README.md), with its original minimum-score choices. The new guards do not choose any of its labels. For each integer height $H\ge1$ the actual labels through $O(\log(2H))$ identify at most one reduced fraction that could prevent logarithmic ternary escape at any denominator $q\le H$. The statement includes denominators coprime to three. The exceptional fraction, when present, is an actual candidate derived from the disclosed numerator. Excluding it within the same slot budget for all $H$ remains open here.

## One exact candidate at a height

Take $t$ the least positive odd integer with $3^t\ge128H^2$, and set $\tau=1/(128H^2)$. Compute the reduced sum $S_t=A_t/D_t$ on the actual history through $t$. Positivity and the geometric tail certify the closed enclosure $[S_t,S_t+U_{t+2}]$, where $U_m=9a_m/8$. In the closed enlarged interval

$$
J_H=[S_t-\tau,S_t+U_{t+2}+\tau]
$$

we have $U_{t+2}=(9/4)/((t+2)3^{t+2})<3^{-t}\le\tau$. Its width is less than $3\tau<1/H^2$. At most one reduced fraction of denominator at most $H$ belongs to $J_H$. Compute the minimum-denominator fraction by closed interval inversion as in the [guard proof](README.md#guard-with-a-certified-derivative), and retain it only if its denominator is at most $H$.

Equivalently, an individual $p/q$ with $q\le H$ survives this test exactly when

$$
-qD_t\tau\le pD_t-qA_t\le qD_t(U_{t+2}+\tau).
$$

This is a signed test on the exact numerator. Excluded fractions have $|W_0-p/q|>\tau$. If the candidate exists and its reduced denominator is $d_H$, only multiples of $d_H$ among $1,\ldots,H$ can fail to have all of their numerators excluded. Thus there are at most $\lfloor H/d_H\rfloor$ potentially exceptional denominators. Whenever a candidate exists along heights tending to infinity its denominator tends to infinity. Indeed, $J_H$ shrinks to the irrational $W_0$, and only finitely many bounded-denominator fractions lie in the fixed bounded region visited by the enclosures. This gives an exceptional set of size $o(H)$ in each dyadic band $H/2<q\le H$, with the bound computed from the labels. It also gives a computable onset for any fixed exceptional proportion by using an enclosure that rules out all denominators up to a fixed height and all later nested enclosures. Exceptional reduced fractions can still occur at unbounded heights.

For the escape test, let $\|y\|$ denote distance to the nearest integer. If $\|3^n qW_0\|<1/8$ at every $0\le n\le L$, the nearest-integer signed error triples at each step: its previous magnitude is less than $1/8$, so after tripling it lies in $(-3/8,3/8)$ and no wrap is possible. Hence $\|qW_0\|<3^{-L}/8$. The converse follows by multiplying an initial signed error less than $3^{-L}/8$ by powers of three. If all $p/q$ are excluded above, $\|qW_0\|>q\tau\ge\tau\ge3^{-t}$. Some $n\le t$ then satisfies $\|3^n qW_0\|\ge1/8$. In the band $H/2<q\le H$ this is an $O(\log q)$ shifted-place bound. Restricting to $3\nmid q$ does not alter any of the inequalities or establish the result for the exceptional primitive fraction. The same equivalence shows why a uniform logarithmic escape deadline would imply an ordinary finite irrationality exponent along the coprime denominators.

## What the actual stream has yet to supply

The [Phase 88 audit](../../phase88/Measures/Fixed.md) proves effective all-height separation at much smaller margins, and near-first-power separation in its specified three-adic range. Its small-frequency admission argument requires a shell index much larger than $O(\log\log q)$ at prime $q$ off the radix. The numerator calculation above avoids admitting $q$ as a Fourier frequency, but a surviving primitive fraction is still possible. A sufficient next implication would force that fraction out, using the actual signed residual on a bounded number of further ternary places proportional to $\log q$, with a positive margin of size $q^{-C}$ for fixed $C$. Computing each enclosure and eventually excluding each fixed $q$ has no such uniform deadline. Replacing the actual permutation to force exclusion would change the number.

The finite checker uses the original all-zero run through the width-one shells. At cut 5, the upper-tail box contains $70/101$. At cut 7 it excludes all reduced fractions with denominator at most 101. For the batch formula $H=101$, cut $t=13$ with the stated positive enlargement also excludes those fractions. The surviving coarse candidate illustrates why small width alone supplies uniqueness and not absence. These checks use the true initial labels and verify only the stated finite grids. [Finite replay](Replay.md)
