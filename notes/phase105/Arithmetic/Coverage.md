# Four squares and the order of the quantifiers

**Paper proof.** Take any sequence of pairs $(U_j,V_j)$ for which every finite set of component coordinates has product length as its binary orbit law. Put $W_j=x-U_j-V_j$ with arbitrary real $x$. Use terminating expansions and $N$ starts $0\le n<N$. At a start count a hit if all three fractional parts are in $J=[1/32,7/32]$ or all three are in its reflection. Let $Q_{K,N}$ be the number of hits divided by $KN$ for pairs 1 through $K$. Let $V_x(N)$ count changes wholly inside the first $N$ bits. All estimates below use the true remainder at the same start.

## Uniform lower estimate

A hit places the sum in $[3/32,21/32]$ or its reflection modulo one. Thus $(3/32)NQ_{K,N}\le V_x(N)+1$ by the run bound. In fact a hit reaches a transition within two further shifts, since the initial four bits cannot be identical. This gives $NQ_{K,N}\le3V_x(N)+3$, paying for the last three starts even when only one digit is known.

Conversely a change puts $t=\{2^nx\}$ in $[1/4,3/4)$. On $[1/4,3/8]$ take the closed square with both coordinates within $1/128$ of $3/32$. Then $t-u-v$ lies between $3/64$ and $13/64$, strictly inside $J$. On $[3/8,1/2]$ use center $5/32$ for the same bounds. Reflect both squares to cover $[1/2,3/4]$. This also handles the shared boundaries. Alternatively at any $1/4\le t\le1/2$ both coordinates within $1/48$ of $t/3$ give a third in $[1/24,5/24]$. The four fixed squares avoid any discretization of the total.

Each fixed square has area $p=1/4096$. For each fixed $K$ the frequency of starts where fewer than $Kp/2$ of the K pairs lie in a specified square tends to the corresponding binomial probability. This follows by partitioning into finitely many boxes with null boundaries. The binomial lower tail is at most $\exp(-Kp/8)$ by applying Markov to $2^{-X}$ for the count $X$, since $(1-p/2)^K2^{Kp/2}\le e^{-Kp/8}$. Outside the union of these four bad sets, **every** possible transition value has at least $Kp/2$ hits. Hence

~~~math
Q_{K,N}\ \ge\ \frac p2\left(\frac{V_x(N)}N-4e^{-Kp/8}-o_K(1)\right).
~~~

The finite error can be taken to be the sum over the four bad sets of the absolute differences of their observed and binomial probabilities. It is independent of x. For positive lower density $d$ take $K\ge(8/p)\log(8/d)$. Then the lower limit of the average is at least $pd/4$. Together these bounds prove equivalence with existence of **one fixed finite K** giving positive lower average. There is no forecast of a successful K for either classical sum. Nothing here requires a growing dimension or independence of $x$ from the rays.

## Why no fixed split can be selected in general

Here is an adverse construction even with the actual family of rays, recomputing the remainders for an artificial total. Place isolated ones at selected fractional positions $m=4l+4$ for integers $l\ge0$, and zeros elsewhere. At start $4l$ call a pair safe if $\{2^{4l}U_j\}<1/256$. For each fixed j the safe fraction tends to $1/256$ by base-16 normality. If position $4l+4$ is selected only when pair j is safe, then for starts $4l$ through $4l+3$ that pair cannot hit since its first coordinate stays below $1/32$. For any start the next one at distance at least four gives a sum at most $2^{-4}/(1-2^{-4})=1/15<3/32$. A next one at distance one to three can occur only within the group containing that one. Consequently a group assigned to j and selected exactly on safety has no j-hit throughout.

Choose successive groups of indices l in stages, targeting the sequence $1,1,2,1,2,3,\ldots$. In each stage select exactly on safety of the target. Choose the starting index of stage s large enough for the target's safe count in every prefix ending there or later to differ from length divided by 256 by at most length divided by s. Choose the next start at least $(s+1)$ times the previous one and beyond the next target's onset. These choices concern only the fixed sequences of components. Subtracting prefix estimates gives a stage error at most twice the current end index divided by s, also for unfinished stages. Summing gives $o(L)$ through any L groups by geometric growth of the endpoints, splitting off any fixed initial stages. Thus the transition density is $2/(4\cdot256)$, since the ones are isolated. Yet along ends of stages targeting any fixed j its hit frequency tends to zero. This proves that even **all** individual lower limits can vanish while a finite average has positive lower limit.

For a preassigned K one can instead require simultaneous safety for its first K pairs in every group. The safe density is $256^{-K}$ by finite joint base-16 uniformity, and these K pairs never hit. Thus there is no universal K for arbitrary totals. Both constructions concern recomputed remainders. They do not identify the constructed total with the sum of the unchanged components.
