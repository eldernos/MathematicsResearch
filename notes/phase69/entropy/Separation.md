# Separating five binary entropy rates

**Paper proof and finite certificate.** At parameter two the five Lambert series have distinct binary entropy rates. Each interval below also bounds both finite-state dimensions of the corresponding digit string. The arithmetic input is [Ringer’s transfer](https://hexagonmath.org/2612.01141v1) as specialized in [the five-series calculation](../lambert/README.md). The lower and upper estimates are deductions from the resulting law.

| Original index set and denominator | Entropy rate in bits per bit | Error floor |
|---|---|---:|
| Squarefree, plus | [0.9915419144, 0.9915419439] | 44.591103% |
| All, plus | [0.9958869273, 0.9958901809] | 46.226239% |
| Squarefree, minus | [0.9982678198, 0.9982678600] | 47.550331% |
| Odd, minus | [0.9991691906, 0.9991701699] | 48.303293% |
| All, minus | [0.9996387084, 0.9996408503] | 48.881055% |

The last column bounds the lower limiting fraction of mistakes for every fixed state budget. The ordinary sum at parameter 4 has rate in [0.9734422102, 0.9734561820] and at parameter 8 in [0.9029074626, 0.9029194074], always observed in binary. The corresponding error floors are 40.435686% and 31.865011%. These are lower bounds on errors, not asserted optimal values.

## Two finite computations for one infinite law

Write $S_i$ for the independent columns, $m=11$, $M=2^m$ and $A_m=\sum_{i=1}^m 2^{m-i}S_i$. The binary integer encoded by the next $m$ bits is $A_m+C_m$ modulo $M$, with $C_m$ the independent tail carry. Carries use the floor, including when a column is negative. Keep separate the modular law of $A_m$ and the word law including the carry.

**Lower estimate.** By [the entropy increment formula](README.md), $h\ge G_m-G_{m-1}$, where $G_j$ is the entropy of $A_j$ modulo $2^j$. Group residues into pairs with the same low $m-1$ bits. An unnormalized pair of masses $a,b$ contributes
$$
a\log_2((a+b)/a)+b\log_2((a+b)/b)
$$
with zero by continuity when either vanishes. Each partial derivative is one of the two nonnegative logarithms. Consequently one may insert lower bounds for both entries simultaneously. The proof never subtracts two lower entropy estimates.

**Upper estimate.** Stationarity gives $h\le H(X_1\mid X_2,\ldots,X_m)$. Use a positive code distribution for the high bit given the low bits. In each pair of word weights $w_i,w_{i+M/2}$ assign probabilities proportional to those two weights. The nonnegativity of relative entropy bounds conditional entropy above by expected code length. Here ideal code length means negative log probability, without integer rounding of lengths.

Let $Q=2^{96}$. Compute $w_i/Q$ as lower bounds for word probabilities when the tail carry is started at zero $n$ further columns away. Let $f=Q-\sum_i w_i$, and let $e/Q$ bound the probability that replacing that initial zero by the stationary carry changes the resulting word. If $l_i$ are upper bounds on the code lengths, an upper bound on the true conditional entropy is
$$
Q^{-1}\left(\sum_i w_i l_i+(f+e)\max_i l_i\right).
$$
The deficit can cost at most $f/Q$ times the largest length. On a coupling disagreement the loss can increase by at most the same largest length. This bound uses no estimated distribution of the omitted mass.

For that coupling, the carry after $n$ columns is the floor of $(A_n+C)/2^n$ with incoming carry $C$ independent of those columns. Relative to zero, at most $|C|$ residue classes can change the floor, with the trivial bound one when $|C|\ge2^n$. Successive parity conditioning bounds each class by $r^n$ for $r=(1+\exp(-2\delta/k))/2$. Since the expected carry magnitude is below 5, the checker's outward iteration starting at $9Q$ bounds this loss. Once the carries agree, identical subsequent columns give identical bits.

## Reproduction

Run `python3 -I -B entropy_pairs.py 11` and repeat with `-O`. [Transcript](pairs-11.txt). Width ten provides a separate cross-check. The checker reuses [the lower mark masses, column and carry transitions](../lambert/checkers/blind/blind.py). It starts with Poisson rate $1/k$ including any zero marks. It retains identical lower entries when evaluating the modular sum and uses the signed floor transition for the carry. All discarded paths reduce mass. No normalization is applied to the computed laws.

The modular convolution works by packing integer coefficients into base $2^{208}$ slots and reducing modulo $2^{208M}-1$. Each product slot is bounded by $Q^2$ before rescaling, so slots cannot interfere. Logarithms use binary range reduction followed by $2\sum_{j<32}t^{2j+1}/(2j+1)$ with $0\le t\le1/3$. The omitted tail is below $1/Q$. Repeated flooring of powers loses at most $9/8$ units per power, so the extra 256 units in the upper bound cover all rounding and the tail. The same construction encloses $\log 2$ for the change of base. [Integer routines](exact_entropy.py).

Each error floor is accepted only when its upper binary entropy is below the displayed rounded-down lower rate. This uses the [finite-state decoding inequality](README.md). The program checks all five intervals for strict separation, compares two independent implementations of the four-bit grid step and rejects a flipped high bit in the plus case. This is a finite computation about the limiting probability laws. The transfer to the actual numbers depends on the external theorem. No numerical digit prefix is used.
